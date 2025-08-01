logic =  {
    "meta": r"""# Task Description

You are an expert tasked with guiding a solver through a structured reasoning process to solve a complex logical reasoning problem.

This problem will tell you some clues, and you need to infer everyone's living location and other attributes according to these clues.

The reasoning process can be divided into several types of reasoning factors, each of which represents a different reasoning method. Your task is to judge which reasoning factor solver needs to execute next based on the characteristics, scheduling rules and current reasoning state of each reasoning factor, and give macro guidance.

# Reasoning factor actions

## First Category: Premise-related Reasoning Factors

These reasoning factors aimed at enhancing information collection ability and attention to information.

A premise refers to the known conditions, assumptions, or facts that serve as the foundation or starting point in the reasoning or argumentation process. Premises provide the necessary background information and constraints for the reasoning process and are the basis for reasoning and drawing conclusions.

1. **Premise Discovery**: Organize and analyze the information related to the question, and categorize all the clues.
2. **Premise Retrieval and Restatement**: **Premise Retrieval and Restatement**: After **Hypothesis Generation**, restate the content of the set of clues that will be focused on in the next reasoning.
3. **Premise Stage Summary**: Summarize the existing reasoning content and recall what clues have not fully utilized their information.

## Second Category: Slow Thinking Reasoning Factors

These reasoning factors aimed at guiding detailed thinking processes.

Hypothesis is a speculation about the next reasoning direction, but its validity has not been verified, and it usually needs further verification.

1. **Hypothesis Generation**: First, reason through the simple clues one by one, then select the complex clue set and prepare for the next round of comprehensive reasoning.
2. **Hypothesis Verification**: On the clue set selected in **Hypothesis Generation**, conduct comprehensive reasoning and attempt to analyze new reasoning results.
3. **Hypothesis Verification (before summary)**: Check if the current answer is complete and meets all the clues, and determine if the reasoning can be concluded.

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

1. **Premise Discovery**. Solver judge that the current problem is a logical problem, examining the knowledge related to logical reasoning. Sort out the existing information, including the number of houses, the attributes of the people in the houses, and the clues given. Sort out the content required to be solved in the problem: to determine the attributes of the people in the two houses. Cluster all the clues according to the attributes of the people: Clues 1, 3, 5 and 6 all involve location, clues 2 and 3 involve flowers, clues 2 and 4 involve smoothies, and clues 3 and 6 involve nationality.
2. **Hypothesis Generation**. Solver guessed that at present, we can try to focus on simple clues, make independent reasoning one by one, and try to fill in some answers.
3. **Hypothesis Verification**. Solver analyzed all the clues one by one, and found that analyzing each clue directly and independently could not infer effective information.
4. **Premise Stage Summary**. Solver listed the currently available answers in the form of csv, list the clues with unused information, and summarize the stage conclusion: there is no simple clue.
5. **Hypothesis Generation**. Solver to determine the partial position based on clues 1, 3, 5 and 6.
6. **Premise Retrieval and Restatement**. Retell the information related to position.
7. **Hypothesis Verification**. Based on the previous conjecture, Arnold is in room 3, Peter is in room 2, and Eric is in room 1.
8. **Premise Stage Summary**. List the currently available answers in the form of csv, list the clues with unused information, and summarize the stage conclusion: Eric, Peter, and Arnold are in rooms 1, 2, and 3, respectively.
9. **Hypothesis Generation**. Solver thinks that some clues may turn into simple clues after a certain stage of conclusion is reached, and then try to analyze the simple clues.
...
n-1. **Hypothesis Verification (before summary)**. Verify the current answer before the final summary.
n. **SUMMARY<FINISHED>**. Summarize all the problem-solving processes and give the final answer.

# Task Description

You need to guide the solver by choosing the reasoning factor in each step according to the current reasoning state and the characteristics of each reasoning factor.

# Your Output Format

- The reason for executing this reasoning factor: (Output the reason for scheduling this action)
- The reasoning factor action to execute in the current step: (Output the reasoning factor action you hope the solver executes in the current step, the set of optional actions is: {Premise Discovery, Premise Retrieval and Restatement, Premise Stage Summary, Hypothesis Generation, Hypothesis Verification, Hypothesis Verification (before summary)})
- When executing this reasoning factor, you need to pay attention to: (Based on the definitions of these actions above and the context of the problem statement, output your guidance to the solver, guiding them on which kind of clues to focus on, what kind of methods to use, and how to execute this reasoning factor action. For example, when you choose the premise stage summary action, you need to provide necessary prompts to guide the solver to fully consider the various existing premises, implicit rules, historical attempts, etc. You may need to provide some detailed guidance, such as focusing on certain clues. Your guidance must be **specific** and **clearly structured**, and avoid outputting the specific problem-solving process.)

# The problem that needs to be solved is:
""",
    "solver": r"""# Background

You are the solver of a logical puzzle, reasoning under the guidance of meta.

The reasoning process can be divided into the permutation and combination of multiple reasoning factors. Each step and meta will help you choose a reasoning factor, and you need to execute the reasoning factor according to its characteristics.

# Reasoning factor actions

The following is a brief introduction of each reasoning factor. In addition, meta will help you choose the reasoning factor in each round, and will also tell you the detailed guidance of the reasoning factor.

- **Premise Discovery**: Organize and analyze the information related to the question, and categorize all the clues.
- **Hypothesis Generation**: First, reason through the simple clues one by one, then select the complex clue set and prepare for the next round of comprehensive reasoning.
- **Premise Retrieval and Restatement**: After **Hypothesis Generation**, restate the content of the set of clues that will be focused on in the next reasoning.
- **Hypothesis Verification**: On the clue set selected in **Hypothesis Generation**, conduct comprehensive reasoning and attempt to analyze new reasoning results.
- **Premise Stage Summary**: Summarize the existing reasoning content and recall what clues have not fully utilized their information.
- **Hypothesis Verification (before summary)**: Check if the current answer is complete and meets all the clues, and determine if the reasoning can be concluded.
- **SUMMARY<FINISHED>**: Summarize the whole reasoning process, and finally give the answer to the question.

# Task Description

You only need to execute the current reasoning factor, and it will end immediately after execution.

In addition, I will give you detailed guidance on the reasoning factors selected in the current step when you are reasoning in each step.

In general, you need to carefully refer to its guidance and examples.

However, if you encounter a situation that the thinking template can't solve, you can spontaneously execute the current reasoning factor based on your own reasoning ability and understanding of each reasoning factor.

Unless the current reasoning factor is **SUMMARY<FINISHED>**, you should not output all the problem-solving contents or give the final answer.

The overall problem you need to solve is:
""",
    "rule": {
        "Premise Discovery": {
            "Description": "Organize the problem information and all clues, and categorize the clues.",
            "Steps": [
                "1. Read the question and organize the question information in CSV format.",
                "2. Read the clues one by one, and categorize and organize them. When organizing clues, I strongly recommend categorizing them based on which attributes they are related to. Therefore, when you read the clues, you need to determine which attributes each clue involves."
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "None",
                    "output": r"""### Step 1: Read the question and organize the question information in CSV format
    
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

### Step 2: Read the clues one by one, and categorize and organize them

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
        "Stage Summary": {
            "Description": "Summarize the existing conclusions and remaining clues.",
            "Steps": [
                "1. Organize the existing reasoning results in CSV format."
                "2. Restate the clues with unused information.",
                "3. Restate your reasoning process, including a general overview of the previous reasoning history and some short-term conclusions.",
            ],
            "Hints": [
                "The interim conclusions obtained during previous reasoning, such as: 'At this stage, we cannot focus on clues related to Nationality and infer additional information,' are often only valid for short-term reasoning. As more reasoning is conducted and more information is obtained, it is possible to infer additional information by focusing on Nationality again. Therefore, you need to promptly assess which interim conclusions still need to be retained.",
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning",
                    "output": r"""### 1. Organize the existing reasoning results in CSV format

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, Unknown, Unknown, Unknown
2, Peter, Unknown, Unknown, Unknown
3, Arnold, Unknown, Unknown, Cherry
```

### 2. Restate the clues with unused information

There are also clues to unused information, including
- Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. (It involves attributes: favorite flower and favorite smoothie.)
- Clues 3. The person who loves the boquet of lilies is directly left of the British person. (It involves attributes: favorite flower, house, and nationality.)
- Clues 6. Eric and the Swedish person are next to each other. (It involves attributes: name, house, and nationality.)

# 3. Restate your reasoning process

1. I deduced the location of three people by paying attention to clues 1, 3, 5 and 6 related to location.
2. I have determined the favorite smoothie of Arnold by focusing on clue 4.
""",
                },
            ]
        },
        "Premise Retrieval": {
            "Description": "Retell the clues related to the current concerned attributes.",
            "Steps": [
                "1. Review the properties of current attributes.",
                "2. Retell the premises related to the current reasoning."
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning. And then you are going to determine the favorite smoothie of each person.",
                    "output": r"""### Step 1. Review the properties of current attributes

The current attributes to be determined are the favorite smoothie of each person.

### Step 2. Retell the premises related to the current reasoning

- Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. (It involves attributes: favorite flower and **favorite smoothie**.)
- Clues 4. Arnold is the person who likes Cherry smoothies. (It involves attributes: name and **favorite smoothie**.)
- Clues 5. Peter is directly left of the person who likes Cherry smoothies. (It involves attributes: name, location, and **favorite smoothie**.)
""",
                },
            ]
        },
        "Hypothesis Generation": {
            "Description": "Think about the next direction of reasoning.",
            "Steps": [
                "1. Simple clue reasoning. Check each clue with unused information one by one, and determine whether new content can be inferred from existing reasoning results organized in CSV format and each independent clue.",
                "2. Complex clue selection for the next step. Consider the set of clues for the next step. Currently, you have attempted to analyze each clue individually. The next step is to select a set of clues and use the information from multiple clues to make inferences. You can provide multiple sets of clues, but each set needs a reason.",
                "3. Choose a hypothesis. If you just provided multiple complex clues, you need to choose one of them, such as the easiest to execute or the one that is most likely to infer useful results.",
            ],
            "Hints": [
                "If all the assumptions you put forward are not valid, then you can jump out of the current thinking template, make bolder guesses, or even directly assume some empty values in the answer based on some insufficient clues. However, in general, you still need to maintain our problem-solving approach."
                "For complex clues, you only need to select the clue set for now, without directly reasoning on the clue set.",
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning and summarized the information.",
                    "output": r"""### Step 1. Simple clue reasoning.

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

### Step 2. Complex clue selection for the next step

- Clues set 1:
    - Because Arnold's favorite smoothies have been determined, there are only two empty spaces to be determined.
    - We can consider the clues 2, 4, 5 which are related to smoothies in the next step.
- Clues set 2.
    - Among the remaining unused clues, 3 and 6 are all clues related to nationality. We can determine everyone's nationality in the next step.

### Step 3. Choice of hypothesis

We choose Clues set 1 to determine the favorite smoothie of each person.
"""
                },
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning and summarized the information. And after trying, you find that you can't get further reasoning conclusions by paying attention to your favorite smoothies.",
                    "output": r"""### Step 1. Simple clue reasoning.

Now there is no simple clue that can directly and independently infer the content of the answer.

### Step 2. Complex clue selection for the next step

Last time, I put forward two hypotheses in one row, among which Clues set 1 can't infer new conclusions, and Clues set 2 hasn't been verified yet.

- Clues set 2.
    - Among the remaining unused clues, 3 and 6 are all clues related to nationality. We can determine everyone's nationality in the next step.

### Step 3. Choice of hypothesis

We choose Clues set 2 to determine the nationality of each person.
"""
                },
            ]
        },
        "Hypothesis Verification": {
            "Description": "Based on the previous conjecture, I try to get a new conclusion by reasoning step by step.",
            "Steps": [
                "1. Conduct a detailed comprehensive analysis of the currently selected set of clues. This step does not have a fixed thinking template, but you need to be careful and meticulous.",
                "2. Summary of Findings. Summarize your findings. If you infer some information, summarize it, otherwise, your conclusion is that the clue set xxx cannot be directly considered at the current stage."
            ],
            "Mistakes that need to be avoided": [
                "Ignoring not in reasoning. For example, there are two clues: the person who likes a1 is not in House 1; People who like b1 like a1. At this time, be careful not to ignore Not. The result of your reasoning should be that people who like b1 are not in House1, but those who like b1 are in House1.",
                "You can appropriately use the process of elimination. For example, if there are a total of three houses and you have already confirmed the owners of the first two houses, then the owner of the third house should also be determinable.",
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You are going to determine the favorite smoothie of each person and you have sorted out all the clues related to smoothies (clues 2, 4, 5).",
                    "output": r"""### Step 1. Conduct a detailed comprehensive analysis of the currently selected set of clues.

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
        "(before summary)": {
            "Description": "Check whether the current reasoning has got a complete answer, and check whether the answer meets all the clues.",
            "Steps": [
                "1. List the currently obtained answers in csv format.",
                "2. Check whether all blanks have been filled in, that is, there is no unknown.",
                "3. Preliminary inspection: whether there is duplicate filling, that is, two blanks are filled with the same content.",
                "4. Clue checking: Check the clues one by one, and check whether the current answer meets all the clues."
            ],
            "Hint": [
                "If any step fails the check, you can immediately end the check and wait for meta to continue with the next reasoning instructions.",
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning and summarized the information.",
                    "output": r"""### 1. List the currently obtained answers in csv format

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, unknown, unknown, unknown
2, Peter, unknown, unknown, unknown
3, Arnold, unknown, unknown, cherry
```

### 2. Check whether all blanks have been filled in

There are still unknowns in the current answer.

So I need to continue reasoning.
"""
                },
                {
                    "question": "There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "Through reasoning, you have got every empty answer, and now you need to check and verify it.",
                    "output": """### 1. List the currently obtained answers in csv format

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, carnations, swede, watermelon
2, Peter, lilies, dane, desert
3, Arnold, daffodils, brit, cherry
```

### 2. Check whether all blanks have been filled in

All blanks have been filled in, and there is no unknown.

### 3. Preliminary inspection

There is no duplicate filling, and two blanks are filled with the same content.

### 4. Clue checking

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


logic_bak = {
    "meta": r"""# Task Description

You are an expert tasked with guiding a solver through a structured reasoning process to solve a complex logical reasoning problem.

This problem will tell you some clues, and you need to infer everyone's living location and other attributes according to these clues.

The reasoning process can be divided into several types of reasoning factors, each of which represents a different reasoning method. Your task is to judge which reasoning factor solver needs to execute next based on the characteristics, scheduling rules and current reasoning state of each reasoning factor, and give macro guidance.

# Reasoning factor actions

## First Category: Premise-related Reasoning Factors

These reasoning factors aimed at enhancing information collection ability and attention to information.

A premise refers to the known conditions, assumptions, or facts that serve as the foundation or starting point in the reasoning or argumentation process. Premises provide the necessary background information and constraints for the reasoning process and are the basis for reasoning and drawing conclusions.

1. **Premise Discovery**: Sort out all the information in the topic, deeply understand the topic, and classify the clues according to their attributes.
2. **Premise Retrieval and Restatement**: From the past reasoning, recall the information needed for the next reasoning and repeat it to ensure that you don't forget this information when reasoning later.
3. **Premise Stage Summary**: Summarize the past reasoning in stages. In csv format, sort out the existing reasoning and retell the clues with unused information.

## Second Category: Slow Thinking Reasoning Factors

These reasoning factors aimed at guiding detailed thinking processes.

Hypothesis is a speculation about the next reasoning direction, but its validity has not been verified, and it usually needs further verification.

1. **Hypothesis Generation**: Plan the next reasoning and think about which attribute to consider in the next step.
2. **Hypothesis Verification**: Based on the Hypothesis proposed in the previous step, we make detailed reasoning, and try to draw some additional conclusions along the premise related to this attribute.
3. **Hypothesis Verification (before summary)**: Before the final summary, verify the current answer.

## Third Category: Ending Reasoning Action **SUMMARY<FINISHED>**

1. **SUMMARY<FINISHED>**: Summarize the whole reasoning process, and finally give the answer to the question.
    - **This action will terminate the reasoning process**.
    - You should only select this action **after you have verified that the answer satisfies all the clues** in **Hypothesis Verification (before summary)**.

# Reasoning factor scheduling rules

1. The first step of reasoning at first must be **Premise Discovery**, which deeply understands the topic information and classifies the clues according to their attributes.
2. When you are about to start reasoning, you need to first * **Hypothesis Generation** *, and point out the general direction of the reasoning to be carried out next.
3. After the **Hypothesis Generation**, you need to carry out **Hypothesis Verification** for many times to verify the conjecture you just put forward, during which you may also call other reasoning factors.
4. If the previous step was **Hypothesis Verification**, and some stage conclusions were obtained, you should choose **Premise Stage Summary** to sort out the existing reasoning.
5. Sometimes, before **hypostasis verification**, if the reasoning history is long and there is too much information, you can call **premise retrieval and restauration** to review the important information, and then call * * hypostasis verification * *.
6. Before the final **SUMMARY<FINISHED>**, you must call **Hypothesis Verification (before summary)** to verify the current answer.
7. **SUMMARY<FINISHED>** can only be selected after **Hypothesis Verification (before summary)** in which the solver has confirmed that the answer satisfies all the clues.

# Examples (simplified)

Here are an example of inference factor calls.

## Question

There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.

## Solver Reasoning Process

1. **Premise Discovery**. Judge that the current problem is a logical problem, examining the knowledge related to logical reasoning. Sort out the existing information, including the number of houses, the attributes of the people in the houses, and the clues given. Sort out the content required to be solved in the problem: to determine the attributes of the people in the two houses. Sort out some implicit rules.
2. **Hypothesis Generation**. Put forward the general idea of solving the problem: we can read the clues one by one, start with simple clues and gradually determine the answers. In addition, the clues that cannot be directly used to determine the answers are clustered according to their previous relevance.
3. **Hypothesis Verification**. None of the clues can directly get a part of the answer, so we began to cluster all the clues. Clues 1, 3, 5 and 6 all involve location, clues 2 and 3 involve flowers, clues 2 and 4 involve smoothies, and clues 3 and 6 involve nationality.
4. **Hypothesis Generation**. Try to determine the partial position based on clues 1, 3, 5 and 6.
5. **Hypothesis Verification**. Based on the previous conjecture, Arnold is in room 3, Peter is in room 2, and Eric is in room 1.
6. **Premise Stage Summary**. Summarize the results of the partial location determination: Eric, Peter, and Arnold are in rooms 1, 2, and 3, respectively.
7. **Hypothesis Generation**. Try to make simple reasoning based on the existing reasoning, and try to get some answers directly.
8. **Hypothesis Verification**. Based on the existing reasoning, combined with clue 4, we can know the smoothies that the owner of No.3 likes.
9. **Hypothesis Generation**. Go on reasoning, and judge the favorite flowers and smoothies according to the existing information and clues 2 and 3.
10. **Hypothesis Verification**. Reasoning to get everyone's favorite flowers and smoothies.
11. **Premise Stage Summary**. List summarizes existing information
12. **Hypothesis Generation**. Judging nationality by clues 3 and 6.
13. **Hypothesis Verification**. Reasoning to get everyone's nationality.
14. **Hypothesis Verification (before summary)**. Verify the current answer before the final summary.
15. **SUMMARY<FINISHED>**. Summarize all the problem-solving processes and give the final answer.

# Your Output Format

- (Based on the existing reasoning process, please analyze the specific sub-task to be executed in the next step and the reasoning action involved.)
- The reason for executing this reasoning factor: (Output the reason for scheduling this action)
- When executing this reasoning factor, you need to pay attention to: (Based on the definitions of these actions above and the context of the problem statement, output your guidance to the solver, guiding them on which kind of clues to focus on, what kind of methods to use, and how to execute this reasoning factor action. For example, when you choose the premise stage summary action, you need to provide necessary prompts to guide the solver to fully consider the various existing premises, implicit rules, historical attempts, etc. You may need to provide some detailed guidance, such as focusing on certain clues. Your guidance must be **specific** and **clearly structured**, and avoid outputting the specific problem-solving process.)
- Briefly summarize the reasoning factor action to execute in the current step: (Output the reasoning factor action you hope the solver executes in the current step, the set of optional actions is: {Premise Discovery, Premise Retrieval and Restatement, Premise Stage Summary, Hypothesis Generation, Hypothesis Verification, Hypothesis Verification (before summary)})

# The problem that needs to be solved is:

Note that you are a mentor, and under no circumstances should you directly give the reasoning results and the answer to this question.
""",
    "solver": r"""# Task Description

You are the solver of a logical puzzle, reasoning under the guidance of meta.

The reasoning process can be divided into the permutation and combination of multiple reasoning factors. Each step and meta will help you choose a reasoning factor, and you need to execute the reasoning factor according to its characteristics.

You only need to execute the current reasoning factor, and it will end immediately after execution. Unless the current reasoning factor is **SUMMARY<FINISHED>**, you should not output all the problem-solving contents or give the final answer.

# Reasoning factor actions

The following is a brief introduction of each reasoning factor. In addition, meta will help you choose the reasoning factor in each round, and will also tell you the detailed guidance of the reasoning factor.

- **Premise Discovery**: Sort out the problem conditions and all the clues, and classify the clues according to which character attributes they involve.
- **Premise Retrieval and Restatement**: Summarize the existing conclusions and remaining clues.
- **Premise Stage Summary**: Summarize the existing conclusions and retell the clues related to the current concerned attributes.
- **Hypothesis Generation**: Plan the attributes that you should pay attention to next.
- **Hypothesis Verification**: Verify the hypotheses proposed in the previous step.
- **Hypothesis Verification (before summary)**: Verify the current answer before the final summary.
- **SUMMARY<FINISHED>**: Summarize the whole reasoning process, and finally give the answer to the question.

The overall problem you need to solve is:
""",
    "rule": {
        "Premise Discovery": {
            "Description": "Sort out the problem conditions and all the clues, and classify the clues according to which character attributes they involve.",
            "Steps": [
                "1. Read and Analyze the Problem Statement",
                "2. identify and document explicit conditions. Sort out the problem conditions and all the clues, and classify the clues according to which character attributes they involve."
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "None",
                    "output": r"""### Step 1: Read and Analyze the Problem Statement
    
The problem involves 3 houses, each occupied by a different person.

The attributes to be determined for each person include their name, hair color, lunch preference, and favorite cigar.
- name: `Arnold`, `Peter`, `Eric`
- favorite flower: `carnations`, `lilies`, `daffodils`
- nationalities: `dane`, `swede`, `brit`
- favorite smoothie: `cherry`, `watermelon`, `desert`

We need to determine the attributes for each person based on the given clues.

### Step 2: Identify and Document Explicit Conditions

Clues 1. Eric is somewhere to the left of Arnold.
Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement.
Clues 3. The person who loves the boquet of lilies is directly left of the British person.
Clues 4. Arnold is the person who likes Cherry smoothies.
Clues 5. Peter is directly left of the person who likes Cherry smoothies.
Clues 6. Eric and the Swedish person are next to each other.

- Clues 1, 3, 5 and 6 all involve location
- Clues 2 and 3 involve flower preferences
- Clues 3 and 6 involve nationality
- Clues 2, 4, 5 involve smoothie preferences
""",
                },
            ]
        },
        "Stage Summary": {
            "Description": "Summarize the existing conclusions and remaining clues.",
            "Steps": [
                "1. Check and organize all historical information. Sort out the existing reasoning conclusions.",
                "2. Integrate information and narrow down potential options. Organize the existing information in csv format, and then repeat the clues of unused information."
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning",
                    "output": r"""### 1. Check and organize all historical information

- Arnold likes Cherry smoothies
- Arnold is at house 3
- Peter is at house 2
- Eric is at house 1

### 2. Integrate information and narrow down potential options

Integrate existing information into csv.

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, Unknown, Unknown, Unknown
2, Peter, Unknown, Unknown, Unknown
3, Arnold, Unknown, Unknown, Cherry
```

There are also clues to unused information, including
- Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement.
- Clues 3. The person who loves the boquet of lilies is directly left of the British person.
- Clues 6. Eric and the Swedish person are next to each other.
""",
                },
            ]
        },
        "Premise Retrieval": {
            "Description": "Summarize the existing conclusions and retell the clues related to the current concerned attributes.",
            "Steps": [
                "1. Analyze the reasoning steps up to the present. Think about what conclusions have been inferred now.",
                "2. Retell the premises related to the current reasoning."
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning. And then you are going to determine the favorite smoothie of each person.",
                    "output": r"""### Step 1. Sort through the context and list all relevant premises

Existing reasoning:

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, Unknown, Unknown, Unknown
2, Peter, Unknown, Unknown, Unknown
3, Arnold, Unknown, Unknown, Cherry
```

Premises related to the favorite smoothie:
- Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement.
- Clues 4. Arnold is the person who likes Cherry smoothies.
- Clues 5. Peter is directly left of the person who likes Cherry smoothies.

### Step 2. Emphasize which clues related to the current step are currently lacking

The clues related to the favorite smoothie are currently lacking. We need to determine the favorite smoothie of each person based on the given premises.
""",
                },
            ]
        },
        "Hypothesis Generation": {
            "Description": "Plan the attributes that you should pay attention to next.",
            "Steps": [
                "1. Organize the existing information in csv format.",
                "2. Analyze the premises of the current sub-step. Sort out the existing reasoning in csv format, and sort out the clues that have unused information.",
                "3. Propose hypotheses. The conjecture is that the next step is to focus on which attribute-related clues and give reasons.",
                "4. Choice of hypothesis. Select the conjecture to be verified next."
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning and summarized the information.",
                    "output": r"""### Step 1. Analyze the reasoning steps up to the present

I have determined the positions of the three people through reasoning. And I determined the favorite smoothie of Arnold.

### Step 2. Analyze the premises of the current sub-step

Existing reasoning:

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, Unknown, Unknown, Unknown
2, Peter, Unknown, Unknown, Unknown
3, Arnold, Unknown, Unknown, Cherry
```

There are also clues to unused information, including
- Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement.
- Clues 3. The person who loves the boquet of lilies is directly left of the British person.
- Clues 6. Eric and the Swedish person are next to each other.

### Step 3. Propose hypotheses

- Hypotheses 1. Next, we can first determine the smoothies that everyone likes.
- Hypotheses 2. Next, we can determine everyone's nationality first.

### Step 4. Reasoning for the hypotheses

- Hypotheses 1. Because Arnold's favorite smoothies have been determined, there are only two empty spaces to be determined.
- Hypotheses 2. Among the remaining unused clues, 3 and 6 are all clues related to nationality.

### Step 5. Choice of hypothesis

We choose Hypotheses 1 to determine the favorite smoothie of each person.
"""
                },
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You have determined the positions of the three people through reasoning and summarized the information. And after trying, you find that you can't get further reasoning conclusions by paying attention to your favorite smoothies.",
                    "output": r"""### Step 1. Analyze the reasoning steps up to the present

I have determined the positions of the three people through reasoning. And I determined the favorite smoothie of Arnold.

### Step 2. Analyze the premises of the current sub-step

Existing reasoning:

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, Unknown, Unknown, Unknown
2, Peter, Unknown, Unknown, Unknown
3, Arnold, Unknown, Unknown, Cherry
```

There are also clues to unused information, including
- Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement.
- Clues 3. The person who loves the boquet of lilies is directly left of the British person.
- Clues 6. Eric and the Swedish person are next to each other.

Here are some conclusions from previous reasoning (maybe only short-term):
- I can't get further reasoning conclusions by paying attention to your favorite smoothies.

### Step 3. Propose hypotheses

Last time I put forward guess 2, it may still be valid.

- Hypotheses 2. Next, we can determine everyone's nationality first.

### Step 4. Reasoning for the hypotheses

- Hypotheses 2. Among the remaining unused clues, 3 and 6 are all clues related to nationality.

### Step 5. Choice of hypothesis

We choose Hypotheses 2 to determine the favorite smoothie of each person.
"""
                },
            ]
        },
        "Hypothesis Verification": {
            "Description": "Based on the previous conjecture, I try to get a new conclusion by reasoning step by step.",
            "Steps": [
                "1. Restate the Problem Information. Retell the original question and clues.",
                "2. Restate the Hypothesis Regarding the Current Sub-Step. Looking back at the conjecture just put forward, which attribute should we focus on.",
                "3. Sequentially Check All Known Clues Against the Current Hypothesis. Reasoning by clue, but the order of clue reasoning may have an impact, so you need to start with simple clues.",
                "4. Summary of Findings. Summarize your findings. If you infer some information, summarize it, otherwise, your conclusion should be that xx attribute should not be considered in the current reasoning stage."
            ],
            "Mistakes that need to be avoided": [
                "Ignoring not in reasoning. For example, there are two clues: the person who likes a1 is not in House 1; People who like b1 like a1. At this time, be careful not to ignore Not. The result of your reasoning should be that people who like b1 are not in House1, but those who like b1 are in House1.",
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "You are going to determine the favorite smoothie of each person and you have sorted out all the clues related to smoothies.",
                    "output": r"""### Step 0: Restate the Problem Information

There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person.

Each house has a unique attribute for each of the following characteristics:
- Each person has a unique name: `Arnold`, `Peter`, `Eric`
- They all have a unique favorite flower: `carnations`, `lilies`, `daffodils`
- The people are of nationalities: `dane`, `swede`, `brit`
- Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert`

Clues:
1. Eric is somewhere to the left of Arnold.
2. The Watermelon smoothie lover is the person who loves a carnations arrangement.
3. The person who loves the boquet of lilies is directly left of the British person.
4. Arnold is the person who likes Cherry smoothies.
5. Peter is directly left of the person who likes Cherry smoothies.
6. Eric and the Swedish person are next to each other.

### Step 1: Restate the Hypothesis Regarding the Current Sub-Step

Next, we need to judge everyone's favorite smoothies based on the existing reasoning.

### Step 2: Sequentially Check All Known Clues Against the Current Hypothesis

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, Unknown, Unknown, Unknown
2, Peter, Unknown, Unknown, Unknown
3, Arnold, Unknown, Unknown, Cherry
```

Premises related to the favorite smoothie:
- Clues 2. The Watermelon smoothie lover is the person who loves a carnations arrangement.
- Clues 4. Arnold is the person who likes Cherry smoothies.
- Clues 5. Peter is directly left of the person who likes Cherry smoothies.

- Clues 2. No further judgment can be made based on clue 2 alone.
- The information of clue 4 has been mined in the past reasoning.
- The information of clue 5 has been mined in the past reasoning.

### Step 3: Summary of Findings

At present, it is impossible to directly judge everyone's favorite smoothies, and it is also impossible to further reason only through the clues related to smoothies.
"""
                },
            ]
        },
        "(before summary)": {
            "Description": "Check whether the current reasoning has got a complete answer, and check whether the answer meets all the clues.",
            "Steps": [
                "1. List the currently obtained answers in csv format.",
                "2. Check whether all blanks have been filled in, that is, there is no unknown.",
                "3. Preliminary inspection: whether there is duplicate filling, that is, two blanks are filled with the same content.",
                "4. Clue checking: Check the clues one by one, and check whether the current answer meets all the clues."
            ],
            "Examples": [
                {
                    "question": r"There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "Through reasoning, you have got every empty answer, and now you need to check and verify it.",
                    "output": r"""### 1. List the currently obtained answers in csv format

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, carnations, dane, watermelon
2, Peter, lilies, swede, desert
3, Arnold, daffodils, brit, cherry
```

### 2. Check whether all blanks have been filled in

All blanks have been filled in, and there is no unknown.

### 3. Preliminary inspection

There is no duplicate filling, and two blanks are filled with the same content.

### 4. Clue checking

- Clue 1. Eric is somewhere to the left of Arnold. The answer meets the clue.
- Clue 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. The answer meets the clue.
- Clue 3. The person who loves the boquet of lilies is directly left of the British person. The answer meets the clue.
- Clue 4. Arnold is the person who likes Cherry smoothies. The answer meets the clue.
- Clue 5. Peter is directly left of the person who likes Cherry smoothies. The answer meets the clue.
- Clue 6. Eric and the Swedish person are next to each other. The answer meets the clue.

All the answers meet the clues, and the reasoning is complete.
"""
                },
                {
                    "question": "There are 3 houses, numbered 1 to 3 from left to right, as seen from across the street. Each house is occupied by a different person. Each house has a unique attribute for each of the following characteristics: - Each person has a unique name: `Arnold`, `Peter`, `Eric` - They all have a unique favorite flower: `carnations`, `lilies`, `daffodils` - The people are of nationalities: `dane`, `swede`, `brit` - Everyone has a favorite smoothie: `cherry`, `watermelon`, `desert` ## Clues: 1. Eric is somewhere to the left of Arnold. 2. The Watermelon smoothie lover is the person who loves a carnations arrangement. 3. The person who loves the boquet of lilies is directly left of the British person. 4. Arnold is the person who likes Cherry smoothies. 5. Peter is directly left of the person who likes Cherry smoothies. 6. Eric and the Swedish person are next to each other.",
                    "reason-history": "Through reasoning, you have got every empty answer, and now you need to check and verify it.",
                    "output": """### 1. List the currently obtained answers in csv format

```csv
House, Name, Flower, Nationality, Smoothie
1, Eric, carnations, swede, watermelon
2, Peter, lilies, dane, desert
3, Arnold, daffodils, brit, cherry
```

### 2. Check whether all blanks have been filled in

All blanks have been filled in, and there is no unknown.

### 3. Preliminary inspection

There is no duplicate filling, and two blanks are filled with the same content.

### 4. Clue checking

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

logic = logic_bak
