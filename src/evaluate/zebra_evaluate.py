from typing import Literal

import json
import re

def extract_last_complete_json(s):
    # Stack to keep track of opening and closing braces
    stack = []
    last_json_start = None
    last_json_str = None
    
    for i, char in enumerate(s):
        if char == '{':
            stack.append(i)
            if last_json_start is None:
                last_json_start = i
        elif char == '}':
            if stack:
                start = stack.pop()
                if not stack:
                    # Complete JSON object found
                    last_json_str = s[last_json_start:i+1]
                    last_json_start = None
    
    # Load the last JSON object
    if last_json_str:
        try:
            return json.loads(last_json_str.replace("\n", ""))
        except json.JSONDecodeError:
            pass
    return None

def llama_extraction(model_name, prediction_str): 
    if "Llama-3.1" in model_name:
        if "boxed" in prediction_str[-30:]:
            # print(prediction_str)
            # extract "$\boxed{36}$" --> 36 
            # print(prediction_str)
            match = re.search(r'\\boxed{([\w\d]+)}', prediction_str)
            if match:
                return match.group(1)
    return None

def extract_first_complete_json(s):
    # Stack to keep track of opening and closing braces
    stack = []
    first_json_start = None
    
    for i, char in enumerate(s):
        if char == '{':
            stack.append(i)
            if first_json_start is None:
                first_json_start = i
        elif char == '}':
            if stack:
                start = stack.pop()
                if not stack:
                    # Complete JSON object found
                    first_json_str = s[first_json_start:i+1]
                    try:
                        return json.loads(first_json_str.replace("\n", ""))
                    except json.JSONDecodeError:
                        return None
                    finally:
                        first_json_start = None
    
    return None

def extract_values_from_json(json_string, keys = ["reasoning", "answer"], allow_no_quotes = False):
    extracted_values = {}
    for key in keys:
        # Create a regular expression pattern to find the value for the given key
        pattern = f'"{key}"\\s*:\\s*"([^"]*?)"'
        match = re.search(pattern, json_string)
        if match:
            extracted_values[key] = match.group(1)
        else:
            # Handle the case where the value might contain broken quotes
            pattern = f'"{key}"\\s*:\\s*"(.*?)"'
            match = re.search(pattern, json_string, re.DOTALL)
            if match:
                extracted_values[key] = match.group(1)
        if not match and allow_no_quotes:
            # to allow no quotes on the values
            pattern = f'"{key}"\\s*:\\s*([^,\\s]*)'
            match = re.search(pattern, json_string)
            if match:
                extracted_values[key] = match.group(1)
            else:
                # to allow no quotes on the keys
                pattern = f'{key}\\s*:\\s*([^,\\s]*)'
                match = re.search(pattern, json_string)
                if match:
                    extracted_values[key] = match.group(1)
    return extracted_values

async def evaluate_zebra_mc(question: str, response: str, correct_answer: str, meta_data: any):
    """Evaluate the correctness of a multiple-choice question response.

    Args:
        question (str): The question or problem statement.
        response (str): The model's output, which must contain a JSON-formatted content.
        correct_answer (str): The correct answer to the question.

    Returns:
        bool: True if the model's answer is correct, False otherwise.
    """
    choices = meta_data["choices"]
    if isinstance(correct_answer, list) and len(correct_answer) > 0 and isinstance(correct_answer[0], str):
        correct_answer = correct_answer[0]
    if isinstance(response, list) and len(response) > 0 and isinstance(response[0], str):
        response = response[0]
    prediction_str = response
    prediction_json = extract_first_complete_json(prediction_str)
    if prediction_json is None or "answer" not in prediction_json:
        prediction_json = extract_values_from_json(prediction_str, allow_no_quotes=True)
    if prediction_json is None or "answer" not in prediction_json or prediction_json["answer"] is None or prediction_json["answer"] == "": 
        try_extracted_answer = llama_extraction(prediction_str)
        if try_extracted_answer:
            # print(f"Extracted answer from model: {try_extracted_answer}")
            prediction_json["answer"] = try_extracted_answer
        else:
            return [None]
         
    reason = prediction_json.get("reasoning", "")
    model_answer = prediction_json["answer"]
    index_of_correct_answer = choices.index(correct_answer)
    label_of_correct_answer = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[index_of_correct_answer]
    if  model_answer == label_of_correct_answer or f"{label_of_correct_answer})" in model_answer:
        correct = 1.0
    else:
        correct = 0.0
    return [correct]


# evaluate for grid mode
async def evaluate_zebra_grid(question: str, response: str, solution: dict, meta_data: any):
    """Evaluate the correctness of a single run result.

    Args:
        question (str): The question or problem statement.
        response (str): The model's output, which must end with a JSON-formatted content.
        solution (dict): The correct solution structure, similar to the dataset structure.

    Raises:
        ValueError: If the output answer content format is incorrect.

    Returns:
        tuple: A tuple containing a textual description of the evaluation result, the number of correct cells, the total number of cells, and the accuracy percentage.
    """
    if isinstance(solution, list) and len(solution) > 0 and isinstance(solution[0], dict):
        solution = solution[0]
    if isinstance(response, list) and len(response) > 0 and isinstance(response[0], str):
        response = response[0]
    # Process the solution 
    solution_table = {}
    num_houses = len(solution["rows"])
    columns = solution["header"]
    assert columns[0] == "House"
    this_total_cells = 0 
    for i in range(num_houses):
        solution_table[f'House {i+1}'] = {columns[j]: solution["rows"][i][j] for j in range(1, len(columns))} 
        this_total_cells += len(columns) - 1

    # Read and Parse the prediction from model output
    prediction_str = response    
    prediction_json = extract_last_complete_json(prediction_str)
    if prediction_json is None or "solution" not in prediction_json or prediction_json["solution"] is None:
        # print("-"*100)
        # prediction_str = prediction_str.replace("\n", "")
        # print([prediction_str])
        # json.loads(prediction_str)
        # print(f'{item["id"]}\tNo answer')
        return (0, 0, this_total_cells)  # 改成了0
        
    reason = prediction_json.get("reasoning", "")
    prediction_table = prediction_json["solution"]
    
    reason_len = len(reason)

    this_correct_cells = 0 # number in the solution_table 
    for house in solution_table:
        for column in solution_table[house]: 
            # if prediction_table[house][column] not exist then pass 
            if house in prediction_table and column in prediction_table[house]:
                truth_cell = solution_table[house][column].lower().strip()
                if prediction_table[house][column] is None or len(prediction_table[house][column]) == 0:
                    continue
                if type(prediction_table[house][column]) == list:
                    predicted_cell = prediction_table[house][column][0].lower().strip()
                elif type(prediction_table[house][column]) == str:
                    predicted_cell = prediction_table[house][column].lower().strip()
                else:
                    raise ValueError(f"Unknown type: {type(prediction_table[house][column])}")
                if truth_cell.lower().strip() == predicted_cell.lower().strip():
                    this_correct_cells += 1  
    acc = (this_correct_cells/this_total_cells) * 100
    return (acc, this_correct_cells, this_total_cells)
   