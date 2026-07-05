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
