# pai-a1: Student Marks Analysis

Programming for Artificial Intelligence, Assignment 1, Fall 2026, DHA Suffa University.

## Commands used to create the virtual environment (Windows)

```bash
pip install uv
mkdir pai-a1
cd pai-a1
uv venv
.venv\Scripts\activate
```

## Commands used to install the libraries

```bash
uv pip install numpy pandas matplotlib
uv pip freeze > requirements.txt
python check_env.py
```

## Why is a virtual environment needed?

It is needed to separate the packages of our project from the global system and from other projects.
Different projects can need different versions of the same library, and with a virtual environment each project keeps its own versions without breaking the others.

## Files

- `analysis.ipynb`: the answers to Parts (c) to (h)
- `check_env.py`: prints the library versions and the environment folder
- `requirements.txt`: the installed packages
- `students.csv`: the data