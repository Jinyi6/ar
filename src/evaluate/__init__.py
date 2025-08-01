from src.evaluate.llm import allm_score, allm_evaluate
from src.evaluate.zebra_evaluate import evaluate_zebra_grid, evaluate_zebra_mc
from src.evaluate.theoremqa import evaluate_theoremqa
from src.evaluate.aime import evaluate_aime
from src.evaluate.bbh import evaluate_bbh
from src.evaluate.math import evaluate_math

"""
the definition for evaluator must be:

async def xxx_evaluate(question: str, response: str, golden_answers: list[str], meta_data: any):
    xx
    
    return [acc, xxx] # acc必须是列表/元组的第一位，后续内容自选。这个list会输出到log，第一位的acc会记录到log目录下的csv

"""
