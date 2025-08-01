import re
from typing import Union, List
def last_boxed_only_string(string):
    idx = string.rfind("\\boxed")
    if idx < 0:
        idx = string.rfind("\\fbox")
        if idx < 0:
            return None

    i = idx
    right_brace_idx = None
    num_left_braces_open = 0
    while i < len(string):
        if string[i] == "{":
            num_left_braces_open += 1
        if string[i] == "}":
            num_left_braces_open -= 1
            if num_left_braces_open == 0:
                right_brace_idx = i
                break
        i += 1

    if right_brace_idx is None:
        retval = None
    else:
        retval = string[idx:right_brace_idx + 1]

    return retval

def extract_braces_content(s):
    if s is None:
        return None
    # find the first '{' and the last '}'
    start = s.find('{')
    end = s.rfind('}')

    # if the start and end positions are found
    if start != -1 and end != -1 and start < end:
        return s[start + 1:end]

    # return empty string if not found
    return s

def extract_number(text: str) -> Union[float, None]:
    text = text.replace(',', '')
    pred = [s for s in re.findall(r'-?\d+\.?\d*', text)]
    if pred:
        pred_answer = float(pred[-1])
    else:
        pred_answer = None
    return pred_answer

def is_equal(generated_answer: str, gt_answer: list[str]) -> bool:
    generated_answer = extract_number(generated_answer)
    if "or" in gt_answer[0]:
        pattern = r'(\d+)\s+or\s+(\d+)'
        match = re.search(pattern, gt_answer[0])
        gt_answer1 = float(match.group(1))
        gt_answer2 = float(match.group(2))
        return generated_answer == gt_answer1 or generated_answer == gt_answer2
    if len(gt_answer) == 1:
        gt_answer = float(gt_answer[0])
    if generated_answer is None:
        return False
    if abs(generated_answer - gt_answer) < 1e-3:
        return True

async def evaluate_aime(question: str, response: str, correct_answer: list[str], meta_data: any) -> List[any]:
    """Evaluate the correctness of a math question response.

    Args:
        question (str): The question or problem statement.
        response (str): The model's output, which must contain a "\\boxed{}"-formated content.
        correct_answer (str): The correct answer to the question.

    Returns:
        List[any]: A list where the first element is a float represents the accurasy and the second element is a string.
    """
    answer_in_box = extract_braces_content(last_boxed_only_string(response))
    if answer_in_box is None:
        return [0.0, "None"]
    answer_in_box = answer_in_box.replace("$", "")
    if is_equal(answer_in_box, correct_answer):
        acc = 1.0
    else:
        acc = 0.0
    
    return [acc, answer_in_box]