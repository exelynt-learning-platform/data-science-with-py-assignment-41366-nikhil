# 🍽️ Recipe Notes

## Project Overview

Recipe Notes is a simple Python-based application that allows users to store, manage, search, and view different recipes. It provides a menu-driven interface to make recipe management easy and interactive.

## Features

- **Display Recipes:** View all available recipes.
- **View Recipe Details:** Display ingredients, preparation time, category, and cooking instructions.
- **Search Recipes:** Search for recipes by name.
- **Add New Recipes:** Add new recipes with ingredients and instructions.
- **Interactive Menu:** Navigate through different options using a simple menu.

## Technologies Used

- Python 3
- Git
- GitHub

## Project Structure

```text
recipe-notes/
│
├── recipe.py
├── README.md
└── .gitignore
```

## Installation and Execution

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd recipe-notes
```

### 3. Run the Application

```bash
python recipe.py
```

## Git Commands and Activities

### 1. Git Branch

Created a separate branch for the assignment:

```bash
git switch -c assignment/recipe-notes
```

### 2. Git Restore

- Modified an ingredient in `recipe.py`.
- Checked the changes using `git diff`.
- Used `git restore recipe.py` to discard the uncommitted changes.
- Verified that the original file was restored.

**Observation:** The modified ingredient was reverted to its previous committed value. The discarded changes were no longer present in the working directory.

### 3. Git Revert

- Added a temporary recipe note to `recipe.py`.
- Committed the modification.
- Executed `git revert HEAD` to reverse the commit.

**Observation:** Git created a new commit that reversed the temporary modification while preserving the previous commit in the project history.

### 4. Git Push

Pushed the assignment branch to the GitHub repository:

```bash
git push -u origin assignment/recipe-notes
```

## .gitignore Configuration

The `.gitignore` file contains rules to exclude unnecessary files:

```gitignore
__pycache__/
*.zip
.env
```

## Learning Outcomes

Through this project, I practised:

- Python dictionaries, lists, loops, and functions.
- Menu-driven application development.
- Git repository management.
- Creating and switching branches.
- Staging and committing changes.
- Discarding changes using `git
