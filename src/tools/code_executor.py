import nbformat
from nbconvert import PythonExporter
import nbconvert.preprocessors
from io import StringIO
import sys

from dotenv import load_dotenv
import os

load_dotenv()

base_code = """
import numpy as np
# Updated function to include specific mismatches and matching words in the output

def ppppp(a):
    print(a)

def analyze_crossword_detailed(across_words, down_words):
    # Ensure there are exactly 6 across words and 6 down words
    if len(across_words) != 6 or len(down_words) != 6:
        response = "Error: Both across and down word lists must have exactly 6 words."
        return response

    # Ensure all words are of valid length
    for i, word in enumerate(across_words):
        if len(word) != 6:
            response = f"Error: Across word {i+1} has an incorrect length of {len(word)}."
            return response
    for i, word in enumerate(down_words):
        if len(word) != 6:
            response = f"Error: Down word {i+1} has an incorrect length of {len(word)}."
            return response

    matches_output = []
    match_matrix = np.zeros((6, 6))  # To store how many letters match between across and down words

    # Loop through each across word and check against corresponding down word
    for i in range(6):
        across_word = across_words[i]
        word_matches = []
        for j in range(6):
            down_word = down_words[j]
            if across_word[j] == down_word[i]:
                word_matches.append(f"Matches with Down {j+1} at letter '{across_word[j]}'")
                match_matrix[i][j] = 1
            else:
                word_matches.append(f"Does not match with Down {j+1} at letter '{across_word[j]}'")
        matches_output.append(f"Across {i+1}: " + ", ".join(word_matches))

    # Now calculate matching percentage for each word across and down
    across_matches_percentage = np.sum(match_matrix, axis=1) / 6 * 100
    down_matches_percentage = np.sum(match_matrix, axis=0) / 6 * 100

    # Find the word with the highest match percentage
    highest_across_match = np.max(across_matches_percentage)
    highest_across_word = np.argmax(across_matches_percentage) + 1
    highest_down_match = np.max(down_matches_percentage)
    highest_down_word = np.argmax(down_matches_percentage) + 1

    # Prepare the matching percentage output with matching word indices
    percentage_output = []
    for i in range(6):
        matched_down = [f"Down {j+1}" for j in range(6) if match_matrix[i][j] == 1]
        percentage_output.append(f"Across {i+1} matches {across_matches_percentage[i]:.2f}% of the down words. ({', '.join(matched_down)})")
    for j in range(6):
        matched_across = [f"Across {i+1}" for i in range(6) if match_matrix[i][j] == 1]
        percentage_output.append(f"Down {j+1} matches {down_matches_percentage[j]:.2f}% of the across words. ({', '.join(matched_across)})")

    summary = [
        f"Highest matching across word: Across {highest_across_word} with {highest_across_match:.2f}% match.",
        f"Highest matching down word: Down {highest_down_word} with {highest_down_match:.2f}% match."
    ]

    response = matches_output + percentage_output + summary
    print(*response)

    return response

"""

def run_notebook_code(code):
    code = base_code + code
    # 创建一个空的 notebook
    nb = nbformat.v4.new_notebook()

    # 添加单元格到 notebook
    nb.cells.append(nbformat.v4.new_code_cell(code))

    # 使用 nbconvert 的 PythonExporter
    exporter = PythonExporter()

    # 定义一个内存中的输出流，用来捕获输出
    output_stream = StringIO()

    # 处理 notebook 的执行
    kernel_name = os.getenv("KERNEL_NAME")
    try:
        # 使用 ExecutePreprocessor 来执行 notebook
        ep = nbconvert.preprocessors.ExecutePreprocessor(timeout=600, kernel_name=kernel_name)
        
        # 每次执行前清理执行的输出状态，确保不重复输出
        for cell in nb.cells:
            cell.outputs = []
        
        # 执行 notebook，存储输出
        ep.preprocess(nb, {'metadata': {'path': './'}})
        
        # 捕获执行后的输出并转换为 Python 代码
        for cell in nb.cells:
            if 'outputs' in cell:
                for output in cell.outputs:
                    if output.output_type == 'stream':
                        output_stream.write(output.text)
                    elif output.output_type == 'error':
                        output_stream.write(f"Error: {output.ename} - {output.evalue}\n")

    except Exception as e:
        # 捕获所有异常并打印出来
        output_stream.write(f"An error occurred: {str(e)}\n")

    output = output_stream.getvalue()
    # 获取并打印输出内容
    # print(output)
    return output