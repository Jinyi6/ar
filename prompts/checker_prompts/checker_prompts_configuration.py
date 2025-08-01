def read_prompt(prompt_path):
    with open(prompt_path, 'r', encoding="utf-8") as file:
        prompt = file.read()
        return prompt

premises_low_checker_prompt = read_prompt("./prompts/checker_prompts/Premises_Low_Checker.md")
premises_advanced_checker_prompt = read_prompt("./prompts/checker_prompts/Premises_Advanced_Checker.md")

hypotheses_generation_low_checker_prompt = read_prompt("./prompts/checker_prompts/Hypotheses_Generation_Low_Checker.md")
hypotheses_generation_advanced_checker_prompt = read_prompt("./prompts/checker_prompts/Hypotheses_Generation_Advanced_Checker.md")

hypotheses_verification_low_checker_prompt = read_prompt("./prompts/checker_prompts/Hypotheses_Verification_Low_Checker.md")
hypotheses_verification_advanced_checker_prompt = read_prompt("./prompts/checker_prompts/Hypotheses_Verification_Advanced_Checker.md")

bbh_logical_deduction_checker_prompt = read_prompt("./prompts/checker_prompts/bbh_Logical_Deduction_Checker.md")
bbh_word_sorting_checker_prompt = read_prompt("./prompts/checker_prompts/bbh_Word_Sorting_Checker.md")
bbh_causal_judgement_checker_prompt = read_prompt("./prompts/checker_prompts/bbh_Causal_Judgement_Checker.md")