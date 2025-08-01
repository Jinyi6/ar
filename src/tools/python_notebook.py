"""
File: pythonnotebok.py
Description: A multi-threaded Python notebook wrapper that supports API calls closer to the usage habits of Jupyter.

Author: Jinyi Liu
Date Created: Aug 1, 2024
Last Modified: Aug 1, 2024
"""

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor
import base64
import os
import queue
import time
from nbformat.v4 import new_notebook, new_markdown_cell
import traceback

class NBCellExcutionException(Exception):
    def __init__(self, message, errors=None, stack_trace=None):
        super().__init__(message)
        self.errors = errors
        self.stack_trace = stack_trace
        self.__traceback__ = stack_trace

    def __str__(self):
        return str(self.args[0]) 

    def get_errors(self):
        return self.errors

    def get_stack_trace(self):
        return self.stack_trace

class PythonNoteBook:
    def __init__(self, notebook_path, kernel_name = "cellana", timeout = 6000):
        """
        Initialize the PythonNoteBook class with the path to the notebook, kernel name, and timeout.

        Args:
            notebook_path (str): The file path to the Jupyter notebook.
            kernel_name (str, optional): The name of the kernel to use for executing cells. Defaults to "cellana".
            timeout (int, optional): The maximum time (in seconds) to wait for a cell to execute. Defaults to 6000.
        """
        self.notebook_path = notebook_path
        self.ep = ExecutePreprocessor(timeout=timeout, kernel_name=kernel_name)
        self.code_queue = queue.Queue()
        self._stop_listener = False
        self.exec_status = None
        self.closed = False
        
    def start_kernel(self):
        """
        Start the kernel and begin listening for new code to execute.
        This method reads the existing notebook, initializes the execution status, and starts the code listener.
        """
        with self.ep.setup_kernel():
            with open(self.notebook_path, 'r', encoding='utf-8') as f:
                self.ep.nb = nbformat.read(f, as_version=4)
                self.exec_status = {
                    "code_added": len(self.ep.nb.cells),
                    "code_executed": len(self.ep.nb.cells),
                    "error": None
                }
            self.listen_for_code()
    
    def listen_for_code(self):
        """
        Continuously listen for new code submissions to the queue.
        When new code is detected, it is added as a new cell to the notebook and executed.
        """
        while not self._stop_listener:
            try:
                code = self.code_queue.get(block=True, timeout=1)
                new_cell = nbformat.v4.new_code_cell(code)
                self.ep.nb.cells.append(new_cell)
                try:
                    self.ep.preprocess_cell(self.ep.nb.cells[-1], {'metadata': {'path': './'}}, index=len(self.ep.nb.cells)-1)
                    self.exec_status["error"] = None
                    self.exec_status["code_executed"] += 1
                except Exception as e:  
                    # traceback.print_exc()
                    # self.exec_status["error"] = str(e) + "\n" + traceback.format_exc()
                    self.exec_status["error"] = ["", e, e.__traceback__]
                    self.exec_status["code_executed"] += 1
            except queue.Empty:
                continue

    def execute_code_cell(self, code, save_cell = True):
        """
        Add new code to the queue for execution and wait until it is executed.

        Args:
            code (str): The code to be executed in a new notebook cell.
            save_cell (bool, optional): Whether to save the new cell in the notebook after execution. Defaults to True.

        Returns:
            tuple: A tuple containing the executed code, output texts, image tags, and output images.
        """
        print("----\t Waiting for executing the code.\t----\n", code)
        self.code_queue.put(code)
        self.exec_status["code_added"] += 1
        info_printed = False
        # print("----current self.exec_status----", self.exec_status)

        while True:
            # print("----2 current self.exec_status----", self.exec_status)
            if self.exec_status["code_executed"] == self.exec_status["code_added"] - 1:
                time.sleep(2)
            elif self.exec_status["code_executed"] == self.exec_status["code_added"]:
                if self.exec_status["error"]:
                    # print("---- Executed ERROR ----\n", self.exec_status["error"], "---- Executed ERROR ----\n")
                    self.ep.nb.cells.pop()
                    self.exec_status["code_added"] -= 1
                    self.exec_status["code_executed"] -= 1
                    with open(self.notebook_path, 'w', encoding='utf-8') as f:
                        nbformat.write(self.ep.nb, f)
                    raise NBCellExcutionException(*self.exec_status["error"])            
                    # raise Exception("An error occurred while executing the given code.\n {}".format(self.exec_status["error"]))            
                code, output_texts, img_tags, output_images, output_texts_display, output_texts_stream = self.get_ith_cell_output(self.exec_status["code_executed"]-1)
                # print("---- Executed", ''.join(output_texts), img_tags, output_images)
                if not save_cell:
                    self.ep.nb.cells.pop()
                    self.exec_status["code_added"] -= 1
                    self.exec_status["code_executed"] -= 1
                with open(self.notebook_path, 'w', encoding='utf-8') as f:
                    nbformat.write(self.ep.nb, f)
                return code, output_texts, img_tags, output_images, output_texts_display, output_texts_stream
            else:
                raise Exception("Error in adding code to notebook. Execution status: {}".format(self.exec_status))            

    def stop_listener(self):
        """
        Stop the code listener.
        This method sets the flag to stop listening for new code submissions.
        """
        self._stop_listener = True
    
    def get(self, a):
        """
        Execute a print statement for the given variable and return its output.

        Args:
            a (str): The name of the variable to print.

        Returns:
            output_texts: the text containing the printed output of the variable.
        """
        code, output_texts, _, _, _, _ = self.execute_code_cell(f"print({a})", save_cell=False)
        return ''.join(output_texts)
    
    def add_markdown_cell(self, *args):
        """
        Add a markdown cell to the notebook with the given content.

        Args:
            *args: Variable length argument list of strings to be added to the markdown cell.
        """
        markdown_content = "\n".join(args)
        print("markdown_content", str(markdown_content))
        if markdown_content == None or markdown_content == "":
            return
        self.exec_status["code_added"] += 1
        self.exec_status["code_executed"] += 1
        markdown_cell = new_markdown_cell(markdown_content)
        # Append the new markdown cell to the notebook's cells list
        self.ep.nb.cells.append(markdown_cell)
    
    def write(self, *args):
        self.add_markdown_cell(*args)
    
    def flush(self):
        pass
        
    def get_ith_cell_output(self, index):
        """
        Retrieve the output of the ith executed cell in the notebook.

        Args:
            index (int): The index of the cell whose output is to be retrieved.

        Returns:
            tuple: A tuple containing the cell's source code, output texts, image tags, and output images.
        """
        i_cell = self.ep.nb.cells[index]
        code = i_cell.source
        output_texts_all = []
        output_texts_display = []
        output_texts_stream = []
        output_images = []

        for output in i_cell.outputs:
            if output.output_type == "stream":
                output_texts_all.append(output.text)
                output_texts_stream.append(output.text)
            elif output.output_type == "display_data" or output.output_type == "execute_result":
                if 'text/plain' in output.data:
                    output_texts_all.append(output.data['text/plain'])
                    output_texts_display.append(output.data['text/plain'])
                if 'image/png' in output.data:
                    image_data = output.data['image/png']
                    output_images.append(image_data)
        
        img_tags = []
        for img_data in output_images:
            img_tag = f'<img src="data:image/png;base64,{img_data}" />'
            img_tags.append(img_tag)
        return code, output_texts_all, img_tags, output_images, output_texts_display, output_texts_stream
    
    def wait_until_initialized(self):
        """
        Wait until the listen_for_code method has been started.

        This function checks if the exec_status attribute is not None, which indicates that
        listen_for_code has begun execution. If exec_status is None, it waits and checks again
        in a loop until it is not None.
        """
        while self.exec_status is None:
            time.sleep(1)  # Wait for 1 second before checking again
        print("The listen_for_code method has been initialized and started.")