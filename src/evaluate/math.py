import re
from typing import Union, List
from src.evaluate.math_equivalence import is_equiv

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



async def evaluate_math(question: str, response: str, correct_answer: list[str], meta_data: any) -> List[any]:
    """Evaluate the correctness of a math question response.

    Args:
        question (str): The question or problem statement.
        response (str): The model's output, which must contain a "\\boxed{}"-formated content.
        correct_answer (str): The correct answer to the question.

    Returns:
        List[any]: A list where the first element is a float represents the accurasy and the second element is a string.
    """
    if isinstance(correct_answer, list) and len(correct_answer) > 0 and isinstance(correct_answer[0], str):
        correct_answer = correct_answer[0]
    if isinstance(response, list) and len(response) > 0 and isinstance(response[0], str):
        response = response[0]
    correct_answer = extract_braces_content(last_boxed_only_string(correct_answer))
    answer_in_box = extract_braces_content(last_boxed_only_string(response))
    if answer_in_box is None:
        return [0.0, "None"]
    answer_in_box = answer_in_box.replace("$", "")
    if is_equiv(answer_in_box, correct_answer):
        acc = 1.0
    else:
        acc = 0.0

    return [acc, answer_in_box]
