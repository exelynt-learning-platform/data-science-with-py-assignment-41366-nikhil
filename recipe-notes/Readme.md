# Recipe Notes Project

A simple Python project to store and display
different recipes and their ingredients.

## Recipes Included
1. Pasta
2. Sandwich
3. Tea

## How to Run

Run the following command:

python recipes.py

## Git Practice

### Git Restore

I edited the recipe file and changed an ingredient.
After checking the changes using git diff, I used:

git restore recipes.py

The changes were discarded, and the file
returned to its previous committed state.

### Git Revert

I created a temporary change and committed it.
Then I used git revert to undo that commit.

Git created a new commit that reversed the
previous changes while preserving commit history.
