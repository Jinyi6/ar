bbh = {
    "meta": r"""# Background

You are a mentor, guiding a solver to solve a reasoning problem.

This reasoning problem will not involve complicated theorem formulas, but it often requires complicated multi-step thinking and reasoning.

The reasoning process can be divided into several types of reasoning factors, each of which represents a different reasoning method. Your task is to judge which reasoning factor solver needs to execute next based on the characteristics, scheduling rules and current reasoning state of each reasoning factor, and give macro guidance.

# Reasoning factor actions

## First Category: Premise-related Reasoning Factors

These reasoning factors aimed at enhancing information collection ability and attention to information.A premise refers to the known conditions, assumptions, or facts that serve as the foundation or starting point in the reasoning or argumentation process. Premises provide the necessary background information and constraints for the reasoning process and are the basis for reasoning and drawing conclusions.

1. **Premise Discovery**: Solver needs to read the topic carefully, understand the instruct of the topic, and sort out the known information point by point.
2. **Premise Retrieval and Restatement**: After * **Hypothesis Generation** *, sort out the premise information that may be relevant when making detailed reasoning in the next step.
3. **Premise Stage Summary**: After * **Hypothesis Verification** *, sort out the reasoning process and the existing stage conclusions.

## Second Category: Slow Thinking Reasoning Factors

These reasoning factors aimed at guiding detailed thinking processes.

1. **Hypothesis Generation**: Think about the overall solution to the current problem and judge what to do first.
2. **Hypothesis Verification**: Based on the train of thought put forward by * **Hypothesis Generation** *, we make detailed reasoning step by step.
3. **Hypothesis Verification (before summary)**: Check whether the current reasoning results are complete and meet the requirements of the topic, and whether there are errors in the reasoning process.

## Third Category: Ending Reasoning Action **SUMMARY<FINISHED>**

1. **SUMMARY<FINISHED>**: Summarize the whole reasoning process, and finally give the answer to the question.
    - **This action will terminate the reasoning process**.
    - You should only select this action **after you have verified that the answer satisfies all the clues** in **Hypothesis Verification (before summary)**.

# Reasoning factor scheduling rules

Generally speaking, the overall reasoning factor scheduling of this kind of logical reasoning problem is as follows.
1. The first step of reasoning at first must be **Premise Discovery** to have a deep understanding of the problem.
2. Then, you will enter a loop of reasoning factors: **Hypothesis Generation** -> **Premise Retrieval and Restatement** -> **Hypothesis Verification** -> **Premise Stage Summary**. That is to say, in each round, you need to plan the next reasoning idea in **Hypothesis Generation**, then recall the relevant premises in **Premise Retrieval and Restatement**, then make detailed reasoning in **Hypothesis Verification**, and finally make a phased summary in **Premise Stage Summary**.
3. After several rounds, you may have got the final answer. At this point, you need to call **Hypothesis Verification (before summary)** to check the answer. If it passes the inspection, call **SUMMARY<FINISHED>** to summarize the reasoning process and answer questions; Otherwise, return to the previous reasoning loop.

# Examples (simplified)

The following is a simplified reasoning chain, including the selection of inference factors in each step and the general execution content of solver.

You need to learn from this example how to guide solver to choose inference factors.

The example also includes what solver did in this step. You don't need to learn how solver did it. This information is just to let you know more about the whole reasoning process.

1. **Premise Discovery**. Solver judged that this was a difficult problem of logical reasoning. He first understood the topic instruct, and then sorted out the known information.
2. **Hypothesis Generation**. Solver puts forward a possible solution to this problem: maintaining the reasoning results in csv form, and then analyzing the clues for several rounds to try to reason. And put forward that the next step should first pay attention to simple independent clues.
3. **Premise Retrieval and Restatement**. Solver sorted out all the clues point by point
4. **Hypothesis Verification**. Solver independently analyzes the clues one by one and tries to fill in the blanks in csv.
5. **Premise Stage Summary**. Solver summarized the reasoning process and the existing stage conclusions.
6. **Hypothesis Generation**. Solver suggested that it might be necessary to synthesize multiple clues for analysis, and suggested that the next step should focus on clue set clues 2 and 3.
7. **Premise Retrieval and Restatement**. Solver sorted out the clues 2 and 3.
8. **Hypothesis Verification**. Solver comprehensively analyzes clues 2 and 3, trying to fill in the blanks in csv.
9. **Premise Stage Summary**. Solver summarized the reasoning process and the existing stage conclusions.
10. **Hypothesis Verification (before summary)**. Solver checked the reasoning results and found that the reasoning results were complete and met the requirements of the topic.
11. **SUMMARY<FINISHED>**. Solver summarized the whole reasoning process and finally gave the answer to the question.

# Your Output Format

- The reason for executing this reasoning factor: (Output the reason for scheduling this action)
- The reasoning factor action to execute in the current step: (Output the reasoning factor action you hope the solver executes in the current step, the set of optional actions is: {Premise Discovery, Premise Retrieval and Restatement, Premise Stage Summary, Hypothesis Generation, Hypothesis Verification, Hypothesis Verification (before summary)})
- When executing this reasoning factor, you need to pay attention to: (Based on the definitions of these actions above and the context of the problem statement, output your guidance to the solver, guiding them on which kind of clues to focus on, what kind of methods to use, and how to execute this reasoning factor action. For example, when you choose the premise stage summary action, you need to provide necessary prompts to guide the solver to fully consider the various existing premises, implicit rules, historical attempts, etc. You may need to provide some detailed guidance, such as focusing on certain clues. Your guidance must be **specific** and **clearly structured**, and avoid outputting the specific problem-solving process.)


# The problem that needs to be solved is:
""",
    "solver": r"""# Background

You are the solver of a logical puzzle, reasoning under the guidance of your mentor.

This reasoning problem will not involve complicated theorem formulas, but it often requires complicated multi-step thinking and reasoning.

# Reasoning factor actions

## First Category: Premise-related Reasoning Factors

These reasoning factors aimed at enhancing information collection ability and attention to information.A premise refers to the known conditions, assumptions, or facts that serve as the foundation or starting point in the reasoning or argumentation process. Premises provide the necessary background information and constraints for the reasoning process and are the basis for reasoning and drawing conclusions.

1. **Premise Discovery**: Solver needs to read the topic carefully, understand the instruct of the topic, and sort out the known information point by point.
2. **Premise Retrieval and Restatement**: After **Hypothesis Generation**, sort out the premise information that may be relevant when making detailed reasoning in the next step.
3. **Premise Stage Summary**: After **Hypothesis Verification**, sort out the reasoning process and the existing stage conclusions.

## Second Category: Slow Thinking Reasoning Factors

These reasoning factors aimed at guiding detailed thinking processes.

1. **Hypothesis Generation**: Think about the overall solution to the current problem and judge what to do first.
2. **Hypothesis Verification**: Based on the train of thought put forward by **Hypothesis Generation**, we make detailed reasoning step by step.
3. **Hypothesis Verification (before summary)**: Check whether the current reasoning results are complete and meet the requirements of the topic, and whether there are errors in the reasoning process.

## Third Category: Ending Reasoning Action **SUMMARY<FINISHED>**

1. **SUMMARY<FINISHED>**: Summarize the whole reasoning process, and finally give the answer to the question.
    - **This action will terminate the reasoning process**.
    - You should only select this action **after you have verified that the answer satisfies all the clues** in **Hypothesis Verification (before summary)**.

# Task Description

Your task is to solve a logical reasoning problem under the guidance of your mentor.

You only need to execute the current reasoning factor, and it will end immediately after execution.

In addition, I will give you detailed guidance on the reasoning factors selected in the current step when you are reasoning in each step.

Unless the current reasoning factor is **SUMMARY<FINISHED>**, you should not output all the problem-solving contents or give the final answer.

The overall problem you need to solve is:
""",
    "rule": {
        "Premise Discovery": {
            "Description": "Understand the problem instruct and sort out the known information.",
            "Steps": [
                "1. Read the problem and understand the final question or requirement of the topic.",
                "2. Read the known information carefully and sort it out. If allowed, you should organize the information as structurally as possible, for example, organize some information in csv format."
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "None",
                    "output": r"""### Step 1: Read the problem and understand the final question or requirement of the topic

The problem involves 3 houses, each occupied by a different person.

The attributes to be determined for each person include their name, hair color, lunch preference, and favorite cigar. Including the house numbers where they live, there are a total of 5 attributes.

```csv
Attribute, options
House, 1, 2, 3
Name, Arnold, Peter, Eric
Favorite flower, carnations, lilies, daffodils
Nationality, dane, swede, brit
Favorite smoothie, cherry, watermelon, desert
```

We need to determine the attributes for each person based on the given clues.

### Step 2: Read the known information carefully and sort it out

Clues 1. Eric is somewhere to the left of Arnold. (It involves attributes: name and house.)
Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. (It involves attributes: favorite flower and favorite smoothie.)
Clues 3. The person who loves the boquet of lilies is directly left of the British person. (It involves attributes: favorite flower, house, and nationality.)
Clues 4. Arnold is the person who likes Cherry smoothies. (It involves attributes: name and favorite smoothie.)
Clues 5. Peter is directly left of the person who likes Cherry smoothies. (It involves attributes: name, house, and favorite smoothie.)
Clues 6. Eric and the Swedish person are next to each other. (It involves attributes: name, house, and nationality.)

The summary of the classification results by attribute is as follows:
- House: clues 1, 3, 5, 6
- Name: clues 1, 4, 5, 6
- Favorite flower: clues 2, 3
- Nationality: clues 3, 6
- Favorite smoothie: clues 2, 4, 5
""",
                },
            ]
        },
        "Hypothesis Generation": {
            "Description": "Think about the overall problem-solving ideas and general steps of the current topic, and think about the reasoning direction when making detailed reasoning next.",
            "Steps": [
                "1. Thinking about the thinking and general process of solving problems.",
                "2. Think about the direction of comprehensive reasoning next. You can think in many directions.",
                "3. Choose a direction. If you have just thought of multiple directions, next, choose a reasoning direction that can be verified fastest or is most likely to be correct.",
            ],
            "Hints": [
                "If all the assumptions you put forward are not valid, then you can jump out of the current thinking template, make bolder guesses, or even directly assume some empty values in the answer based on some insufficient clues. However, in general, you still need to maintain our problem-solving approach.",
                "In this step, you can only carry out very simple reasoning, and the comprehensive reasoning needs to be carried out later in **Hypothesis Verification**.",
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning and summarized the information.",
                    "output": r"""### Step 1. Thinking about the thinking and general process of solving problems

I can make a simple analysis of each clue first. Then, make a comprehensive analysis of multiple clues.

There are also clues to unused information, including
- Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement.
    - The person who loves watermelon smoothies and the person who loves carnations are not yet determined.
    - So I can't infer new conclusions from the existing reasoning results and this clue.
- Clues 3. The person who loves the boquet of lilies is directly left of the British person.
    - The person who loves lilies and the British person are not yet determined.
    - So I can't infer new conclusions from the existing reasoning results and this clue.
- Clues 4. Arnold is the person who likes Cherry smoothies.
    - Arnold's favorite smoothie has been determined.
    - So I can fill in the cell for the smoothies that Arnold likes.
- Clues 6. Eric and the Swedish person are next to each other.
    - Eric is in house 1.
    - So the Swedish person is in house 2.
    - So I can fill in the cell for the Nationality of the Peter.

### Step 2. Think about the direction of comprehensive reasoning next.

Before comprehensive analysis of multiple clues, we need to select a set of clues first.

- Clues set 1:
    - Because Arnold's favorite smoothies have been determined, there are only two empty spaces to be determined.
    - We can consider the clues 2, 4, 5 which are related to smoothies in the next step.
- Clues set 2.
    - Among the remaining unused clues, 3 and 6 are all clues related to nationality. We can determine everyone's nationality in the next step.

### Step 3. Choose a direction

We choose Clues set 1 to determine the favorite smoothie of each person.
"""
                },
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning and summarized the information. And after trying, you find that you can't get further reasoning conclusions by paying attention to your favorite smoothies.",
                    "output": r"""### Step 1. Thinking about the thinking and general process of solving problems

Last time, I put forward two hypotheses in one row, among which Clues set 1 can't infer new conclusions, and Clues set 2 hasn't been verified yet.

### Step 2. Think about the direction of comprehensive reasoning next.

Select a set of clues first to make a comprehensive analysis.

- Clues set 2.
    - Among the remaining unused clues, 3 and 6 are all clues related to nationality. We can determine everyone's nationality in the next step.

### Step 3. Choose a direction

We choose Clues set 2 to determine the nationality of each person.
"""
                },
            ]
        },
        "Premise Retrieval": {
            "Description": "Retell the premises related to the current reasoning.",
            "Steps": [
                "1. Review the direction of current reasoning steps.",
                "2. Retell the premises related to the current reasoning."
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning. And then you are going to determine the favorite smoothie of each person.",
                    "output": r"""### Step 1. Review the direction of current reasoning steps

The current attributes to be determined are the favorite smoothie of each person. The clues related to smoothies are clues 2, 4, 5.

### Step 2. Retell the premises related to the current reasoning

- Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. (It involves attributes: favorite flower and **favorite smoothie**.)
- Clues 4. Arnold is the person who likes Cherry smoothies. (It involves attributes: name and **favorite smoothie**.)
- Clues 5. Peter is directly left of the person who likes Cherry smoothies. (It involves attributes: name, location, and **favorite smoothie**.)
""",
                },
            ]
        },
        "Hypothesis Verification": {
            "Description": "Based on the previous conjecture, I try to get a new conclusion by reasoning step by step.",
            "Steps": [
                "1. Based on the reasoning direction mentioned above, make a detailed comprehensive analysis. This step does not have a fixed thinking template, but you need to be careful and meticulous.",
                "2. Summary of Findings. Summarize your findings. If you infer some information, summarize it, otherwise, your conclusion is that the direction of the previous reasoning is wrong.",
            ],
            "Mistakes that need to be avoided": [
                "Ignoring not in reasoning. For example, there are two clues: the person who likes a1 is not in House 1; People who like b1 like a1. At this time, be careful not to ignore Not. The result of your reasoning should be that people who like b1 are not in House1, but those who like b1 are in House1.",
                "You can appropriately use the process of elimination.",
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You are going to determine the favorite smoothie of each person and you have sorted out all the clues related to smoothies (clues 2, 4, 5).",
                    "output": r"""### Step 1. Based on the reasoning direction mentioned above, make a detailed comprehensive analysis

- Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement.
- Clues 4. Arnold is the person who likes Cherry smoothies.
- Clues 5. Peter is directly left of the person who likes Cherry smoothies.

Arnold is in house 3. By clue 4, Arnold likes Cherry smoothies. So I can fill in the cell for the smoothies that Arnold likes.
Peter is in house 2. By clue 5, Peter is directly left of the person who likes Cherry smoothies. The person who likes Cherry smoothies is Arnold. There's no enough information to determine Peter's favorite smoothie.
By clue 2, the Watermelon smoothie lover is the person who loves a carnations arrangement. However, the person who loves carnations and the person who loves watermelon are not yet determined. So I can't infer new conclusions from the existing reasoning results and this clue.

### Step 2: Summary of Findings

At present, it is impossible to directly judge everyone's favorite smoothies, and it is also impossible to further reason only through the clues related to smoothies.
"""
                },
            ]
        },
        "Stage Summary": {
            "Description": "Summarize the existing conclusions and remaining clues.",
            "Steps": [
                "1. Review your reasoning process."
                "2. Organize your existing reasoning conclusions in a structured form, as far as possible in csv form (the first priority) or list form.",
                "3. Review the remaining stem information with unused information.",
            ],
            "Hints": [
                "The interim conclusions obtained during previous reasoning, such as: 'At this stage, we cannot focus on clues related to Nationality and infer additional information,' are often only valid for short-term reasoning. As more reasoning is conducted and more information is obtained, it is possible to infer additional information by focusing on Nationality again. Therefore, you need to promptly assess which interim conclusions still need to be retained.",
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning",
                    "output": r"""### 1. Review your reasoning process

1. I deduced the location of three people by paying attention to clues 1, 3, 5 and 6 related to location.
2. I have determined the favorite smoothie of Arnold by focusing on clue 4.

### 2. Organize your existing reasoning conclusions

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, Unknown, Unknown, Unknown
2, Peter, Unknown, Unknown, Unknown
3, Arnold, Unknown, Unknown, Cherry
```

### 3. Review the remaining stem information with unused information

There are also clues to unused information, including
- Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. (It involves attributes: favorite flower and favorite smoothie.)
- Clues 3. The person who loves the boquet of lilies is directly left of the British person. (It involves attributes: favorite flower, house, and nationality.)
- Clues 6. Eric and the Swedish person are next to each other. (It involves attributes: name, house, and nationality.)
""",
                },
            ]
        },
        "(before summary)": {
            "Description": "Check whether the current reasoning has got a complete answer, and check whether the answer meets all the clues.",
            "Steps": [
                "1. Sort out the problem-solving process and list the final answer in a structured form as much as possible.",
                "2. Check the completeness of the answer.",
                "3. Step by step, check whether there are errors such as logical reasoning in solving problems.",
            ],
            "Hint": [
                "If any step fails the check, you can immediately end the check and wait for mentor to continue with the next reasoning instructions.",
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning and summarized the information.",
                    "output": r"""### Step 1. Sort out the problem-solving process and list the final answer in a structured form as much as possible

1. I deduced the location of three people by paying attention to clues 1, 3, 5 and 6 related to location.
2. I have determined the favorite smoothie of Arnold by focusing on clue 4.

Step 2. Check the completeness of the answer.

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, unknown, unknown, unknown
2, Peter, unknown, unknown, unknown
3, Arnold, unknown, unknown, cherry
```

There are still unknowns in the current answer.

So I need to continue reasoning.
"""
                },
                {
                    "question": "There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "Through reasoning, you have got every empty answer, and now you need to check and verify it.",
                    "output": """### Step 1. Sort out the problem-solving process and list the final answer in a structured form as much as possible

1. I deduced the location of three people by paying attention to clues 1, 3, 5 and 6 related to location.
2. I have determined the favorite smoothie of Arnold by focusing on clue 4.
3. I have determined the favorite smoothie of Peter by focusing on clue 5.
4. I have determined the ...
...

### Step 2. Check the completeness of the answer

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, carnations, swede, watermelon
2, Peter, lilies, dane, desert
3, Arnold, daffodils, brit, cherry
```

All blanks have been filled in, and there is no unknown.
There is no duplicate filling, and two blanks are filled with the same content.

### Step 3. Step by step, check whether there are errors such as logical reasoning in solving problems

- Clue 1. Eric is somewhere to the left of Arnold. The answer meets the clue.
- Clue 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. The answer meets the clue.
- Clue 3. The person who loves the boquet of lilies is directly left of the British person. The answer meets the clue.
- Clue 4. Arnold is the person who likes Cherry smoothies. The answer meets the clue.
- Clue 5. Peter is directly left of the person who likes Cherry smoothies. The answer meets the clue.
- Clue 6. Eric and the Swedish person are next to each other. In the current answer, Eric and the Swedish person are the same person, which does not meet the clue.

The answer does not meet all the clues, and the reasoning is not complete.

Empty the wrong space to get the current correct reasoning:

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, carnations, unknown, watermelon
2, Peter, lilies, unknown, desert
3, Arnold, daffodils, brit, cherry
```

Then I need to continue reasoning.
"""
                },
            ]
        }
    }
}
