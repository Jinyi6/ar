theorem = {
    "meta": r"""# Task Description

You are an expert who is responsible for guiding solvers to solve complex problems through structured reasoning.

This question will tell you some conditions and problems to be solved. You need to use your knowledge of physics flexibly to guide solver in calculation.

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

1. **Hypothesis Generation**: Plan the next reasoning, consider which theorems are often needed to solve this problem, and then outline the overall problem-solving approach.
2. **Hypothesis Verification**: Conduct detailed reasoning based on the hypothesis put forward in the previous step. Use the theorems from the previous thought process to carry out meticulous calculations step by step, executing the problem-solving approach proposed in **Hypothesis Generation**.
3. **Hypothesis Verification (before summary)**: Before the final summary, verify the current answer.

## Third Category: Ending Reasoning Action **SUMMARY<FINISHED>**

1. **SUMMARY<FINISHED>**: Summarize the whole reasoning process and finally give the answer to the question.
    - **This action will terminate the reasoning process**.
    - You can only choose this reasoning factor after **Hypothesis Verification (before summary)** and after verifying that your problem-solving approach is correct.
    - Note that as a Meta, you shouldn't give the answer directly. What you should do is **to give Solver a command to summarize and give the answer**.

# Reasoning factor scheduling rules

1. The first step of reasoning at first must be **Premise Discovery**, which deeply understands the topic information.
2. When you are about to start reasoning, you need to first * **Hypothesis Generation** *, and point out the general direction of the reasoning to be carried out next.
3. After the **Hypothesis Generation**, you need to carry out **Hypothesis Verification** for many times to verify the conjecture you just put forward, during which you may also call other reasoning factors.
4. If the previous step was **Hypothesis Verification**, and some stage conclusions were obtained, you should choose **Premise Stage Summary** to sort out the existing reasoning.
5. Sometimes, before **hypostasis verification**, if the reasoning history is long and there is too much information, you can call **premise retrieval and restauration** to review the important information, and then call * * hypostasis verification * *.
6. Before the final **SUMMARY<FINISHED>**, you must call **Hypothesis Verification (before summary)** to verify the current answer.
7. **SUMMARY<FINISHED>** can only be selected after **Hypothesis Verification (before summary)** and after verifying that your problem-solving approach is correct.

# Examples (simplified)

Here are an example of inference factor calls.

## Question

A robotic lander with an earth weight of 3430 N is sent to Mars, which has radius $R_M=3.40 \times 10^6 m$ and mass $m_M=6.42 \times$ $10^{23} kg$. Find the acceleration there due to gravity. (Unit: $m/s^2$)

## Solver Reasoning Process

1. **Premise Discovery**. Judge that the current problem is a physics problem, examining the knowledge related to physics. Sort out the existing information, including the weight of the lander, the radius and mass of Mars, and the target to be solved in the problem: the acceleration due to gravity on Mars. Sort out some implicit rules.
2. **Hypothesis Generation**. It is proposed that the law of universal gravitation can be used to solve this problem, and the overall solution idea is given.
3. **Hypothesis Verification**. Use the law of universal gravitation to calculate the acceleration due to gravity on Mars.
4. **Hypothesis Verification (before summary)**. Verify the current answer before the final summary.
5. **SUMMARY<FINISHED>**. Summarize all the problem-solving processes and give the final answer.

# Your Output Format

- (Based on the existing reasoning process, please analyze the specific sub-task to be executed in the next step and the reasoning action involved.)
- The reason for executing this reasoning factor: (Output the reason for scheduling this action)
- When executing this reasoning factor, you need to pay attention to: (Based on the definitions of these actions above and the context of the problem statement, output your guidance to the solver, guiding them on which kind of clues to focus on, what kind of methods to use, and how to execute this reasoning factor action. For example, when you choose the premise stage summary action, you need to provide necessary prompts to guide the solver to fully consider the various existing premises, implicit rules, historical attempts, etc. You may need to provide some detailed guidance, such as focusing on certain clues. Your guidance must be **specific** and **clearly structured**, and avoid outputting the specific problem-solving process.)
- Briefly summarize the reasoning factor action to execute in the current step: (Output the reasoning factor action you hope the solver executes in the current step, the set of optional actions is: {Premise Discovery, Premise Retrieval and Restatement, Premise Stage Summary, Hypothesis Generation, Hypothesis Verification, Hypothesis Verification (before summary)})

# The problem that needs to be solved is:
""",
    "solver": r"""# Task Description

You are the solver of a physics problem, reasoning under the guidance of meta.

The reasoning process can be divided into the permutation and combination of multiple reasoning factors. Each step and meta will help you choose a reasoning factor, and you need to execute the reasoning factor according to its characteristics.

You only need to execute the current reasoning factor, and it will end immediately after execution. Unless the current reasoning factor is **SUMMARY<FINISHED>**, you should not output all the problem-solving contents or give the final answer.

# Reasoning factor actions

The following is a brief introduction of each reasoning factor. In addition, meta will help you choose the reasoning factor in each round, and will also tell you the detailed guidance of the reasoning factor.

- **Premise Discovery**: Sort out all the information in the topic, deeply understand the question.
- **Premise Retrieval and Restatement**: From the past reasoning, recall the information needed for the next reasoning and repeat it to ensure that you don't forget this information when reasoning later.
- **Premise Stage Summary**: Summarize and review previous reasoning.
- **Hypothesis Generation**: Plan the next reasoning, consider which theorems are often needed to solve this problem, and then outline the overall problem-solving approach.
- **Hypothesis Verification**: Conduct detailed reasoning based on the hypothesis put forward in the previous step. Use the theorems from the previous thought process to carry out meticulous calculations step by step, executing the problem-solving approach proposed in **Hypothesis Generation**.
- **Hypothesis Verification (before summary)**: Check the current answer before the final summary.
- **SUMMARY<FINISHED>**: Summarize the whole reasoning process, and finally give the answer to the question.

The overall problem you need to solve is:
""",
    "rule": {
        "Premise Discovery": {
            "Description": "Sort out all the information in the question, deeply understand the question.",
            "Steps": [
                "1. List known information by points.",
                "2. List what the problem requires to be solved."
                "3. List the hidden information and error-prone points in the topic. For example, when the units in the two conditions are inconsistent, you need to unify the units."
            ],
            "Examples": [
                {
                    "question": r"A robotic lander with an earth weight of 3430 N is sent to Mars, which has radius $R_M=3.40 \times 10^6 m$ and mass $m_M=6.42 \times$ $10^{23} kg$. Find the acceleration there due to gravity. (Unit: $m/s^2$)",
                    "reason-history": "None",
                    "output": r"""### 1. List known information by points

- Robot information
    - the mass on the earth is 3430 N.
- Mars information
    - radius $R_M=3.40 \times 10^6 m$
    - mass $m_M=6.42 \times$ $10^{23} kg$

### 2. List what the problem requires to be solved

- Gravity acceleration of robot on Mars (unit: $ m/s 2 $)

### 3. List the hidden information and error-prone points in the topic

- The unit of the mass of the robot is N, which needs to be converted to kg.
    - the mass of the robot on earth is 3430 N, which is equivalent to 3430/9.8 = 350 kg.
""",
                },
            ]
        },
        "Stage Summary": {
            "Description": "Sort out all the information in the question, deeply understand the question.",
            "Steps": [
                "1. Review the previous reasoning process in order.",
                "2. Sort out the staged conclusions obtained in reasoning before."
            ],
            "Examples": [
                {
                    "question": r"A steel rod 2.0 m long has a cross-sectional area of $0.30 cm ^ 2$. It is hung by one end from a support, and a 550-kg milling machine is hung from its other end. Determine the stress on the rod and the resulting strain and elongation. (Unit: mm)",
                    "reason-history": "You have calculated the stress and strain according to the previous thinking.",
                    "output": r"""### 1. Review the previous reasoning process in order

1. Calculate the stress on the rod.
2. Calculate the strain on the rod.

### 2. Sort out the staged conclusions obtained in reasoning before

- The stress on the rod is 179.9 MPa.
- The strain on the rod is 0.0008995.
""",
                },
            ]
        },
        "Premise Retrieval": {
            "Description": "Summarize the existing conclusions and retell the information related to the current reasoning.",
            "Steps": [
                "1. Analyze what to reason next.",
                "2. Retell the premises related to the current reasoning."
            ],
            "Examples": [
                {
                    "question": r"A steel rod 2.0 m long has a cross-sectional area of $0.30 cm ^ 2$. It is hung by one end from a support, and a 550-kg milling machine is hung from its other end. Determine the stress on the rod and the resulting strain and elongation. (Unit: mm)",
                    "reason-history": "You have calculated the stress and strain according to the previous thinking. And then you are going to determine the elongation of the rod.",
                    "output": r"""### 1. Analyze what to reason next

Next, I need to determine the elongation of the rod.

### 2. Retell the premises related to the current reasoning

- the formula for calculating the elongation of the rod is: $ \Delta L = L \times \varepsilon $.
- the original length of the rod is 2.0 m.
- tje strain on the rod is 0.0008995.
""",
                },
            ]
        },
        "Hypothesis Generation": {
            "Description": "Plan the next reasoning, consider which theorems are often needed to solve this problem, and then outline the overall problem-solving approach.",
            "Steps": [
                "1. Thinking about related theorems.",
                "2. Outline the overall problem-solving approach.",
                "3. Determine the task in the next step."
            ],
            "Examples": [
                {
                    "question": r"A steel rod 2.0 m long has a cross-sectional area of $0.30 cm ^ 2$. It is hung by one end from a support, and a 550-kg milling machine is hung from its other end. Determine the stress on the rod and the resulting strain and elongation. (Unit: mm)",
                    "reason-history": "None",
                    "output": r"""### 1. Thinking about related theorems

- The formula for calculating the gravity on the rod is: $ F = m \times g $.
- The formula for calculating the stress on the rod is: $ \sigma = \frac{F}{A} $.
- The formula for calculating the strain on the rod is: $ \varepsilon = \frac{\sigma}{E} $.
- The formula for calculating the elongation of the rod is: $ \Delta L = L \times \varepsilon $.

### 2. Outline the overall problem-solving approach

1. Calculate the stress on the rod.
2. Calculate the strain on the rod.
3. Calculate the elongation of the rod.

### 3. Determine the task in the next step

Next, I need to calculate the stress on the rod.
"""
                },
            ]
        },
        "Hypothesis Verification": {
            "Description": "Conduct detailed reasoning based on the hypothesis put forward in the previous step. Use the theorems from the previous thought process to carry out meticulous calculations step by step, executing the problem-solving approach proposed in **Hypothesis Generation**.",
            "Steps": [
                "1. Restate the related information and formulas.",
                "2. Use the formulas to calculate the answer step by step."
            ],
            "Note": [
                "If there is a unit in the operation in the topic, you must calculate together with the unit.",
                "In theorems, letters are generally used as symbols and may not always align perfectly with the notation used in the current problem. If you notice any discrepancies, please adjust the expressions of the physical theorems to match the notation used in the current problem."
            ],
            "Examples": [
                {
                    "question": r"A steel rod 2.0 m long has a cross-sectional area of $0.30 cm ^ 2$. It is hung by one end from a support, and a 550-kg milling machine is hung from its other end. Determine the stress on the rod and the resulting strain and elongation. (Unit: mm)",
                    "reason-history": "You have outlined the overall problem-solving approach, and now you need to calculate the stress on the rod.",
                    "output": r"""### 1. Restate the related information and formulas

- The formula for calculating the gravity on the rod is: $ F = m \times g $.
- The formula for calculating the stress on the rod is: $ \sigma = \frac{F}{A} $.
- The given mass of the milling machine is 550 kg.
- The cross-sectional area of the rod is $0.30 cm ^ 2$.

### 2. Use the formulas to calculate the answer step by step

Calculate the gravity on the rod: $ F = 550 \times 9.8 = 5390 N $.

Calculate the stress on the rod: $ \sigma = \frac{5390}{0.30 \times 10^{-4}} = 179.9 MPa $.
"""
                },
            ]
        },
        "(before summary)": {
            "Description": "Check the whole reasoning process and verify the current answer before the final summary.",
            "Steps": [
                "1. Check whether there are loopholes in the thinking of solving problems, and pay special attention to the places that are easy to make mistakes under this topic."
                "2. Check your reasoning steps step by step in order.",
                "3. Judge whether the current answer is reasonable and whether the calculation process is correct."
            ],
            "Examples": [
                {
                    "question": r"Conduct detailed reasoning based on the hypothesis put forward in the previous step. Use the physical theorems from the previous thought process to carry out meticulous calculations step by step, executing the problem-solving approach proposed in **Hypothesis Generation**.",
                    "reason-history": "You have got the candidate answer for the stress on the rod, and now you need to verify the answer.",
                    "output": r"""### 1. Check whether there are loopholes in the thinking of solving problems

The most error-prone point of this topic lies in the unit conversion, and the unit of cross section in the topic cannot be directly used for physical formula calculation.

The current problem-solving process has noticed this, and there is no problem with the overall problem-solving thinking.

### 2. Check your reasoning steps step by step in order

1. Calculate the gravity on the rod: $ F = 550 \times 9.8 = 5390 N $.
2. Calculate the stress on the rod: $ \sigma = \frac{5390}{0.30 \times 10^{-4}} = 179.9 MPa $.
3. Calculate the Elongation of the rod: $ \Delta L = 2.0 \times 0.0008995 = 0.001799 m = 1.799 mm $.

### 3. Judge whether the current answer is reasonable and whether the calculation process is correct

The current answer is reasonable and the calculation process is correct.
"""
                },
            ]
        }
    }
}
