# CS188 Local Setup

Project 0 files are in:

```powershell
F:\Learn\AILearning\CS188\projects\tutorial
```

Use the local virtual environment:

```powershell
cd F:\Learn\AILearning\CS188\projects\tutorial
..\..\.venv\Scripts\python.exe autograder.py
```

Run one question at a time:

```powershell
..\..\.venv\Scripts\python.exe autograder.py -q q1
..\..\.venv\Scripts\python.exe autograder.py -q q2
..\..\.venv\Scripts\python.exe autograder.py -q q3
```

## Project 1: Search

Project 1 files are in:

```powershell
F:\Learn\AILearning\CS188\projects\search
```

Use the local virtual environment:

```powershell
cd F:\Learn\AILearning\CS188\projects\search
..\..\.venv\Scripts\python.exe autograder.py --no-graphics
```

Run one question at a time:

```powershell
..\..\.venv\Scripts\python.exe autograder.py -q q1 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q2 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q3 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q4 --no-graphics
```

Smoke test:

```powershell
..\..\.venv\Scripts\python.exe pacman.py -q -l tinyMaze -p SearchAgent -a fn=tinyMazeSearch
```

## Project 2: Multi-Agent Search

Project 2 files are in:

```powershell
F:\Learn\AILearning\CS188\projects\multiagent
```

Use the local virtual environment:

```powershell
cd F:\Learn\AILearning\CS188\projects\multiagent
..\..\.venv\Scripts\python.exe autograder.py --no-graphics
```

Run one question at a time:

```powershell
..\..\.venv\Scripts\python.exe autograder.py -q q1 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q2 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q3 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q4 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q5 --no-graphics
```

Smoke test:

```powershell
..\..\.venv\Scripts\python.exe pacman.py -q -n 1 -l testClassic -p ReflexAgent --frameTime 0
```

Project 2 notes to read:

- Note 3.1 Games: game formulation, players, actions, transitions, terminal tests, utilities.
- Note 3.2 Minimax: minimax, alpha-beta pruning, depth-limited search, evaluation functions.
- Note 3.3 Expectimax: chance nodes, expected utility, random/suboptimal opponents, mixed layers.
- Note 3.4-3.6: skim general games and summary; MCTS is useful context, but not required for the Project 2 implementation.

## Project 3: Reinforcement Learning

Project 3 files are in:

```powershell
F:\Learn\AILearning\CS188\projects\reinforcement
```

Use the local virtual environment:

```powershell
cd F:\Learn\AILearning\CS188\projects\reinforcement
..\..\.venv\Scripts\python.exe autograder.py --no-graphics
```

Run one question at a time:

```powershell
..\..\.venv\Scripts\python.exe autograder.py -q q1 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q2 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q3 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q5 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q6 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q7 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q8 --no-graphics
..\..\.venv\Scripts\python.exe autograder.py -q q9 --no-graphics
```

Extra credit:

```powershell
..\..\.venv\Scripts\python.exe autograder.py -q q4 --no-graphics
```

Smoke tests:

```powershell
..\..\.venv\Scripts\python.exe gridworld.py -h
..\..\.venv\Scripts\python.exe gridworld.py -a value -i 5 -t
```

Files to edit and submit:

- `valueIterationAgents.py`
- `qlearningAgents.py`
- `analysis.py`

Project 3 notes to read:

- Note 4.1-4.2 MDPs I: Markov decision processes, transitions, rewards, values.
- Note 4.3-4.5 MDPs II: value iteration, policies, discounting, noise, living reward.
- Note 5.1-5.3 RL I: model-free learning, temporal difference learning, Q-learning.
- Note 5.4-5.5 RL II: exploration, epsilon-greedy, approximate Q-learning.
