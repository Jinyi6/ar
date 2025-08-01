import openai
from typing import Dict, Any, Optional
import json
import sys
import os
from src.benchmark import Item
from src.llm.llm import aask
from src.tools.utils import get_problem_type
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from prompts.checker_prompts.checker_prompts_configuration import *

def integrate_check_results(check_result_low, check_result_advanced) -> str:
    integrated_check_result = "Low Error Check Result:\n" + check_result_low
    integrated_check_result += "\n\n"
    integrated_check_result = integrated_check_result + "Advance Error Check Result:\n" + check_result_advanced
    return integrated_check_result

class Checker:
    def __init__(self, data: Item, model_name: str, temp: float):
        self.problem = data.question
        self.model_name = model_name
        self.temp = temp
        self.problem_type = get_problem_type(self.problem)

    async def check_premises(self, premises: str):
        info_abs_query = "Extract the relevant information from the following question, ensuring accuracy, completeness, and clarity in the extraction. Clearly list the extracted premise information, with a focus on the problem-solving goal. Do not provide any steps or actions for solving the problem:  \n```{Problem}```".replace("{Problem}", self.problem)
        mess = [{"role": "user", "content": info_abs_query}]
        res = await aask(mess, self.model_name, self.temp)
        check_query = premises_low_checker_prompt.replace("{Premise Information}", premises)
        mess.extend([{"role": "assistant", "content": res}, {"role": "user", "content": check_query}])
        check_result_low = await aask(mess, self.model_name, self.temp)

        checker_prompt = premises_advanced_checker_prompt.replace("{Premise Information}", premises)
        mess = [{"role": "user", "content":checker_prompt}]
        check_result_advanced = await aask(mess, self.model_name, self.temp)

        check_result = integrate_check_results(check_result_low, check_result_advanced)
        reflection_tag = False
        if "There is an error." in check_result:
            reflection_tag = True
        return reflection_tag, check_result

    async def check_hypotheses_generation(self, check_content: str, premises: str):
        low_checker_query = hypotheses_generation_low_checker_prompt.replace("{Reasoning Process}", check_content)
        mess = [{"role": "user", "content":low_checker_query}]
        check_result_low = await aask(mess, self.model_name, self.temp)

        advance_checker_query = hypotheses_generation_advanced_checker_prompt.replace("{Premises Information}", premises).replace("{Reasoning Process}", check_content)
        mess = [{"role": "user", "content":advance_checker_query}]
        check_result_advanced = await aask(mess, self.model_name, self.temp)

        check_result = integrate_check_results(check_result_low, check_result_advanced)
        reflection_tag = False
        if "There is an error." in check_result:
            reflection_tag = True
        return reflection_tag, check_result

    async def check_hypotheses_verification(self, check_content: str, premises: str):
        low_checker_query = hypotheses_verification_low_checker_prompt.replace("{Reasoning Process}", check_content)
        mess = [{"role": "user", "content":low_checker_query}]
        check_result_low = await aask(mess, self.model_name, self.temp)

        advance_checker_query = hypotheses_verification_advanced_checker_prompt.replace("{Premises Information}", premises).replace("{Reasoning Process}", check_content)
        mess = [{"role": "user", "content":advance_checker_query}]
        check_result_advanced = await aask(mess, self.model_name, self.temp)

        check_result = integrate_check_results(check_result_low, check_result_advanced)
        reflection_tag = False
        if "There is an error." in check_result:
            reflection_tag = True
        return reflection_tag, check_result
    
    async def check_atomic_response(self, current_atomic: str, response: str, premises: str = None) -> tuple[bool, str]:
        """Check response based on atomic reasoning step."""
        if self.problem_type:
            return False, ""
        if current_atomic == "Premise Discovery":
            return await self.check_premises(premises=response)
        elif current_atomic == "Hypothesis Generation":
            return await self.check_hypotheses_generation(response, premises)
        elif current_atomic == "Hypothesis Verification":
            return await self.check_hypotheses_verification(response, premises)
        return False, ""

    async def check_final_bbh(self, check_content: str, problem_type: str):
        type2prompt = {"LOGICAL DEDUCTION": bbh_logical_deduction_checker_prompt, 
                       "WORD SORTING": bbh_word_sorting_checker_prompt, 
                       "CAUSAL JUDGEMENT": bbh_causal_judgement_checker_prompt}
        checker_prompt = type2prompt[problem_type]
        assert checker_prompt

        checker_query = checker_prompt.replace("{Reasoning Process}", check_content)
        mess =  [{"role": "user", "content": checker_query}]
        check_result = await aask(mess, self.model_name, self.temp)

        reflection_tag = False
        if "There is an error." in check_result:
            reflection_tag = True
        return reflection_tag, check_result

    async def check_final_result(self, final_result: str):
        if self.problem_type:
            reflection_tag, check_result = await self.check_final_bbh(final_result, self.problem_type)
        else:
            reflection_tag, check_result = False, ""
        return reflection_tag, check_result
        

if __name__ == "__main__":
    error_type = "common_sense_errors"
    variable_name = f"{error_type}_prompt"
    check_prompt = globals()[variable_name]
    print(check_prompt)