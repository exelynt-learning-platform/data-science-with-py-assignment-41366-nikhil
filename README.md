# Recipe Notes

## Project Overview

Recipe Notes is a menu-driven Python application that allows users to manage and explore recipes. Users can view available recipes, search for recipes, check ingredients and cooking instructions, and add new recipes.

## Features

- Display all available recipes.
- View recipe details, including category and preparation time.
- Search recipes by name.
- Add new recipes.
- Validate recipe information to prevent empty ingredients and instructions.
- Interactive menu-driven interface.

## Technologies Used

- Python 3
- Git
- GitHub

## Project Structure

```text
recipe-notes/
│
├── recipes.py
├── README.md
└── .gitignore
```

## How to Run

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd recipe-notes
```

3. Run the application:

```bash
python recipes.py
```

## Git Activities

### 1. Branch Creation

Created a separate branch for this assignment:

```bash
git switch -c assignment/recipe-notes
```

### 2. Git Restore Experiment

- Modified an existing ingredient in `recipes.py`.
- Checked the modification using `git diff`.
- Executed `git restore recipes.py`.
- Verified the file using `git status`.

**Result:** The uncommitted modification was discarded, and the file returned to its previously committed state.

### 3. Git Revert Experiment

- Added a temporary print statement to `recipes.py`.
- Committed the temporary change.
- Executed `git revert HEAD`.

**Result:** Git created a new commit that reversed the temporary change while preserving the original commit in the project history.

### 4. Git Push

Pushed the assignment branch to GitHub:

```bash
git push -u origin assignment/recipe-notes
```

## Git Ignore Configuration

The `.gitignore` file excludes:

```gitignore
__pycache__/
*.zip
.env
```

## Learning Outcomes

- Practised Python dictionaries, lists, functions, loops and conditional statements.
- Learned how to organize code using reusable functions.
- Practised input validation.
- Learned Git branching and committing.
- Understood the difference between `git restore` and `git revert`.
- Practised pushing changes to GitHub.

**Project Name:** Recipe Notes  
**Language:** Python  
**Version Control:** Git and GitHub
