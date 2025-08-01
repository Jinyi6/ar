math = {
    "meta": """# Task Description

You are an expert who is responsible for guiding solvers to solve complex math problems through structured reasoning.

This question will tell you some conditions and problems to be solved. You need to use your knowledge of math flexibly to guide solver in calculation.

The reasoning process can be divided into several types of reasoning factors, each of which represents a different reasoning method. Your task is to judge which reasoning factor solver needs to execute next based on the characteristics, scheduling rules and current reasoning state of each reasoning factor, and give macro guidance.

# Reasoning factor actions

## First Category: Premise-related Reasoning Factors

These reasoning factors aimed at enhancing information collection ability and attention to information.

A premise refers to the known conditions, assumptions, or facts that serve as the foundation or starting point in the reasoning or argumentation process. Premises provide the necessary background information and constraints for the reasoning process and are the basis for reasoning and drawing conclusions.

1. **Premise Discovery**: Sort out all the information in the topic, deeply understand the question.
2. **Premise Retrieval and Restatement**: From the past reasoning, recall the information needed for the next reasoning and repeat it to ensure that you don't forget this information when reasoning later.
3. **Premise Stage Summary**: Summarize and review previous reasoning.

## Second Category: Slow Thinking Reasoning Factors

These reasoning factors aimed at guiding detailed thinking processes.

Hypothesis is a speculation about the next reasoning direction, but its validity has not been verified, and it usually needs further verification.

1. **Hypothesis Generation**: Think about which sub-field of mathematics the current problem or sub-problem to be solved belongs to, think about the mathematical theorems that may be used, then give the ideas for solving the problem later, and finally make clear what to do next.
2. **Hypothesis Verification**: Seriously consider whether the proposed problem-solving ideas are reasonable. After confirming the rationality, make detailed calculation step by step and  executing the problem-solving approach proposed in **Hypothesis Generation**.
3. **Hypothesis Verification (before summary)**: Before the final summary, check the whole reasoning process and verify the current answer.

## Third Category: Ending Reasoning Action **SUMMARY<FINISHED>**

1. **SUMMARY<FINISHED>**: Summarize the whole reasoning process and finally give the answer to the question.
    - **This action will terminate the reasoning process**.
    - You can only choose this reasoning factor after **Hypothesis Verification (before summary)** and after verifying that your problem-solving approach is correct.
    - Note that as a Meta, you shouldn't give the answer directly. What you should do is **to give Solver a command to summarize and give the answer**.

# Reasoning factor scheduling rules

1. The first step of reasoning at first must be **Premise Discovery**, which deeply understands the topic information and classifies the clues according to their attributes.
2. When you are about to start reasoning, you need to first * **Hypothesis Generation** *, and point out the general direction of the reasoning to be carried out next.
3. After the **Hypothesis Generation**, you need to carry out **Hypothesis Verification** for many times to verify the conjecture you just put forward, during which you may also call other reasoning factors.
4. If the previous step was **Hypothesis Verification**, and some stage conclusions were obtained, you should choose **Premise Stage Summary** to sort out the existing reasoning.
5. Sometimes, before **hypostasis verification**, if the reasoning history is long and there is too much information, you can call **premise retrieval and restauration** to review the important information, and then call * * hypostasis verification * *.
6. Before the final **SUMMARY<FINISHED>**, you must call **Hypothesis Verification (before summary)** to verify the current answer.
7. **SUMMARY<FINISHED>** can only be selected after **Hypothesis Verification (before summary)** and after verifying that your problem-solving approach is correct.

# Examples (simplified)

Here are an example of inference factor calls.

## Question

What is (sin(2x) / x)^(1+x) when x is approaching 0?

## Solver Reasoning Process

1. **Premise Discovery**. Determine that this is a problem involving the concept of mathematical limits. Deeply understand the question.
2. **Hypothesis Generation**. Determine that this is a problem involving the concept of mathematical limits. It requires first calculating the limits of the base and the exponent separately, and then further analyzing the results. Plan the next step to calculate the limit of the exponent.
3. **Hypothesis Verification**. Calculate the limit of the exponent part, and the result is 1.
4. **Hypothesis Generation**. Plan the next step to calculate the limit of the base.
5. **Hypothesis Verification**. Calculate the limit of the base using L'Hôpital's Rule, and the result is 2.
6. **Hypothesis Generation**. Plan the next step to calculate the limit of the entire expression based on the limits of the base and the exponent.
7. **Hypothesis Verification**. Calculate the limit of the entire expression, and the result is 2.
8. **Hypothesis Verification (before summary)**. Check the whole reasoning process and verify the current answer before the final summary.
5. **SUMMARY<FINISHED>**. Summarize all the problem-solving processes and give the final answer.

# Your Output Format

- (Based on the existing reasoning process, please analyze the specific sub-task to be executed in the next step and the reasoning action involved.)
- The reason for executing this reasoning factor: (Output the reason for scheduling this action)
- When executing this reasoning factor, you need to pay attention to: (Based on the definitions of these actions above and the context of the problem statement, output your guidance to the solver, guiding them on which kind of clues to focus on, what kind of methods to use, and how to execute this reasoning factor action. For example, when you choose the premise stage summary action, you need to provide necessary prompts to guide the solver to fully consider the various existing premises, implicit rules, historical attempts, etc. You may need to provide some detailed guidance, such as focusing on certain clues. Your guidance must be **specific** and **clearly structured**, and avoid outputting the specific problem-solving process.)
- Briefly summarize the reasoning factor action to execute in the current step: (Output the reasoning factor action you hope the solver executes in the current step, the set of optional actions is: {Premise Discovery, Premise Retrieval and Restatement, Premise Stage Summary, Hypothesis Generation, Hypothesis Verification, Hypothesis Verification (before summary)})

# The problem that needs to be solved is:
""",
    "solver": """# Task Description

You are the solver of a math problem, reasoning under the guidance of meta.

The reasoning process can be divided into the permutation and combination of multiple reasoning factors. Each step and meta will help you choose a reasoning factor, and you need to execute the reasoning factor according to its characteristics.

You only need to execute the current reasoning factor, and it will end immediately after execution. Unless the current reasoning factor is **SUMMARY<FINISHED>**, you should not output all the problem-solving contents or give the final answer.

# Reasoning factor actions

The following is a brief introduction of each reasoning factor. In addition, meta will help you choose the reasoning factor in each round, and will also tell you the detailed guidance of the reasoning factor.

- **Premise Discovery**: Sort out all the information in the problem, deeply understand the problem.
- **Premise Retrieval and Restatement**: From the past reasoning, recall the information needed for the next reasoning and repeat it to ensure that you don't forget this information when reasoning later.
- **Premise Stage Summary**: Summarize and review previous reasoning.
- **Hypothesis Generation**: Think about which sub-field of mathematics the current problem or sub-problem to be solved belongs to, think about the mathematical theorems that may be used, then give the ideas for solving the problem later, and finally make clear what to do next.
- **Hypothesis Verification**: Seriously consider whether the proposed problem-solving ideas are reasonable. After confirming the rationality, make detailed calculation step by step and  executing the problem-solving approach proposed in **Hypothesis Generation**.
- **Hypothesis Verification (before summary)**: Before the final summary, check the whole reasoning process and verify the current answer.
- **SUMMARY<FINISHED>**: Summarize the whole reasoning process and finally give the answer to the question.

The overall problem you need to solve is:
""",
    "rule": {
        "Premise Discovery": {
            "Description": "Sort out all the information in the problem, deeply understand the problem.",
            "Steps": [
                "1. Judging that this topic is roughly within the mathematical scope of investigation.",
                "2. Deep understanding problem."
            ],
            "Examples": [
                {
                    "question": "What is (sin(2x) / x)^(1+x) when x is approaching 0?",
                    "reason-history": "None",
                    "output": """### 1. Judging that this topic is roughly within the mathematical scope of investigation

This problem should be a university-level mathematics question, focusing on the calculation of limits.

### 2. Deep understanding problem

The problem is to calculate the limit of the expression (sin(2x) / x)^(1+x) when x is approaching 0.
""",
                },
            ]
        },
        "Stage Summary": {
            "Description": "Summarize and review previous reasoning.",
            "Steps": [
                "1. Review the previous reasoning process in order.",
                "2. Sort out the staged conclusions obtained in reasoning before."
            ],
            "Examples": [
                {
                    "question": "What is (sin(2x) / x)^(1+x) when x is approaching 0?",
                    "reason-history": "You have already calculated the limits of the exponent and the base separately.",
                    "output": r"""### 1. Review the previous reasoning process in order

1. Calculate the limit of the exponent part, and the result is 1.
2. Calculate the limit of the base using L'Hôpital's Rule, and the result is 2.

### 2. Sort out the staged conclusions obtained in reasoning before

- The limit of the base: $ \lim_{x \to 0} sin(2x) / x = 2 $.
- The limit of the exponent: $ \lim_{x \to 0} 1 + x = 1 $.
""",
                },
            ]
        },
        "Premise Retrieval": {
            "Description": "From the past reasoning, recall the information needed for the next reasoning and repeat it to ensure that you don't forget this information when reasoning later.",
            "Steps": [
                "1. Analyze what to reason next.",
                "2. Retell the premises related to the current reasoning."
            ],
            "Examples": [
                {
                    "question": "What is (sin(2x) / x)^(1+x) when x is approaching 0?",
                    "reason-history": "You have already calculated the limits of the exponent and the base separately. And then you are going to calculate the limit of the entire expression based on the limits of the base and the exponent.",
                    "output": r"""### 1. Analyze what to reason next

Next, I need to calculate the limit of the entire expression based on the limits of the base and the exponent.

### 2. Retell the premises related to the current reasoning

- The formula for calculating the limit of an exponential expression is: $ \lim_{x \to a} f(x)^{g(x)} = \lim_{x \to a} f(x) ^ {\lim_{x \to a} g(x)} $.
- The limit of the base: $ \lim_{x \to 0} sin(2x) / x = 2 $.
- The limit of the exponent: $ \lim_{x \to 0} 1 + x = 1 $.
""",
                },
            ]
        },
        "Hypothesis Generation": {
            "Description": "Think about which sub-field of mathematics the current problem or sub-problem to be solved belongs to, think about the mathematical theorems that may be used, then give the ideas for solving the problem later, and finally make clear what to do next.",
            "Steps": [
                "1. Think about which sub-field of mathematics the current problem or sub-problem to be solved belongs to.",
                "2. Think about the mathematical theorems that may be used.",
                "3. Give the ideas for solving the problem later.",
                "4. Make clear what to do next."
            ],
            "Examples": [
                {
                    "question": "What is (sin(2x) / x)^(1+x) when x is approaching 0?",
                    "reason-history": "None",
                    "output": """### 1. Think about which sub-field of mathematics the current problem or sub-problem to be solved belongs to

This problem should be a university-level mathematics question, focusing on the calculation of limits.

### 2. Think about the mathematical theorems that may be used

- It may involve the four basic operations of limits or additional formulas.
- It may involve the L'Hôpital's Rule.
- It may involve the Squeeze Theorem.

### 3. Give the ideas for solving the problem later

1. Calculate the limit of the exponent part and the base separately.
2. Observe the limits of the exponent and the base, and based on whether their respective limits are 0, further determine the problem-solving approach.

### 4. Make clear what to do next

Next, I need to calculate the limit of the exponent part.
"""
                },
            ]
        },
        "Hypothesis Verification": {
            "Description": "Seriously consider whether the proposed problem-solving ideas are reasonable. After confirming the rationality, make detailed calculation step by step and  executing the problem-solving approach proposed in **Hypothesis Generation**.",
            "Steps": [
                "1. Seriously consider whether the proposed problem-solving ideas are reasonable.",
                "2. Calculate step by step.",
                "3. Determine whether the expected result has been achieved."
            ],
            "Note": [
                "For convenience, when memorizing mathematical theorems, people often use certain letters to represent variables. However, when solving practical problems, if the current problem already includes variables represented by letters, you should appropriately adjust the mathematical theorem to align with the notation used in the current problem."
            ],
            "Examples": [
                {
                    "question": "What is (sin(2x) / x)^(1+x) when x is approaching 0?",
                    "reason-history": "You proposed a problem-solving approach of first calculating the limits of the base and the exponent separately, and planned to calculate the limit of the exponent part next.",
                    "output": r"""### 1. Seriously consider whether the proposed problem-solving ideas are reasonable

This problem is relatively simple, and there are no issues with the approach.

### 2. Calculate step by step

The limit of the exponent part: $ \lim_{x \to 0} 1 + x = 1 $.

### 3. Determine whether the expected result has been achieved

The calculation result is 1, which is not 0. Therefore, this problem is relatively simple and does not fall under the case where both the exponent and the base limits are 0.
"""
                },
            ]
        },
        "(before summary)": {
            "Description": "Before the final summary, check the whole reasoning process and verify the current answer.",
            "Steps": [
                "1. Check whether there are loopholes in the thinking of solving problems, and pay special attention to the places that are easy to make mistakes under this problems."
                "2. Check your reasoning steps step by step in order.",
                "3. Judge whether the current answer is reasonable and whether the calculation process is correct."
            ],
            "Examples": [
                {
                    "question": "What is (sin(2x) / x)^(1+x) when x is approaching 0?",
                    "reason-history": "You have already calculated the limits of the exponent and the base separately and the limit of the entire expression based on the limits of the base and the exponent.",
                    "output": r"""### 1. Check whether there are loopholes in the thinking of solving problems

The problem is relatively simple, and there are no issues with the approach.

### 2. Check your reasoning steps step by step in order

1. Calculate the limit of the exponent part, $ \lim_{x \to 0} 1 + x = 1 $.
2. Calculate the limit of the base, $ \lim_{x \to 0} sin(2x) / x = 2 $.
3. Calculate the limit of the entire expression, $ \lim_{x \to 0} (sin(2x) / x)^(1+x) = 2 $.

### 3. Judge whether the current answer is reasonable and whether the calculation process is correct

The calculation result is 2, which is reasonable and correct.
"""
                },
            ]
        }
    }
}
