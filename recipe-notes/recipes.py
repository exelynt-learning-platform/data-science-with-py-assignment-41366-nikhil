
recipes = {
    "Pasta": {
        "category": "Italian",
        "prep_time": 25,
        "ingredients": [
            "Pasta",
            "Tomatoes",
            "Onion",
            "Garlic",
            "Cheese"
        ],
        "instructions": [
            "Boil the pasta for 10 minutes.",
            "Heat oil and saute onion and garlic.",
            "Add tomatoes and cook the sauce.",
            "Add boiled pasta and mix well.",
            "Garnish with cheese and serve."
        ]
    },

    "Vegetable Sandwich": {
        "category": "Breakfast",
        "prep_time": 15,
        "ingredients": [
            "Bread",
            "Butter",
            "Tomato",
            "Cucumber",
            "Onion"
        ],
        "instructions": [
            "Apply butter to the bread slices.",
            "Add chopped vegetables.",
            "Sprinkle salt and pepper.",
            "Grill until golden brown.",
            "Serve with tomato sauce."
        ]
    },

    "Masala Tea": {
        "category": "Beverages",
        "prep_time": 10,
        "ingredients": [
            "Water",
            "Milk",
            "Tea Powder",
            "Sugar",
            "Ginger"
        ],
        "instructions": [
            "Boil water in a pan.",
            "Add tea powder and crushed ginger.",
            "Add milk and sugar.",
            "Boil for a few minutes.",
            "Strain and serve hot."
        ]
    }
}


def display_recipes():
    print("\n========== ALL RECIPES ==========")

    for recipe_name in recipes:
        print("-", recipe_name)


def view_recipe():
    display_recipes()

    name = input("\nEnter recipe name: ").strip()

    if name in recipes:
        recipe = recipes[name]

        print("\n========== RECIPE DETAILS ==========")
        print("Name:", name)
        print("Category:", recipe["category"])
        print("Preparation Time:", recipe["prep_time"], "minutes")

        print("\nIngredients:")
        for ingredient in recipe["ingredients"]:
            print("-", ingredient)

        print("\nInstructions:")
        for step, instruction in enumerate(recipe["instructions"], start=1):
            print(f"{step}. {instruction}")

    else:
        print("\nRecipe not found!")


def search_recipe():
    search = input("\nSearch recipe: ").strip().lower()

    found = [
        name for name in recipes
        if search in name.lower()
    ]

    if found:
        print("\nMatching Recipes:")
        for name in found:
            print("-", name)
    else:
        print("\nNo matching recipe found!")


def add_recipe():
    name = input("\nEnter recipe name: ").strip()

    if not name:
        print("Recipe name cannot be empty!")
        return

    if name in recipes:
        print("Recipe already exists!")
        return

    category = input("Enter category: ").strip()

    try:
        prep_time = int(input("Enter preparation time in minutes: "))
        if prep_time <= 0:
            print("Preparation time must be positive!")
            return
    except ValueError:
        print("Please enter a valid number!")
        return

    ingredients = input(
        "Enter ingredients separated by commas: "
    ).split(",")

    instructions = input(
        "Enter instructions separated by commas: "
    ).split(",")

    if not category or not all(item.strip() for item in ingredients + instructions):
        print("Please enter valid recipe details!")
        return

    recipes[name] = {
        "category": category,
        "prep_time": prep_time,
        "ingredients": [item.strip() for item in ingredients],
        "instructions": [item.strip() for item in instructions]
    }

    print("\nRecipe added successfully!")


def main():
    while True:
        print("\n========== RECIPE NOTES ==========")
        print("1. Display All Recipes")
        print("2. View Recipe Details")
        print("3. Search Recipe")
        print("4. Add New Recipe")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            display_recipes()

        elif choice == "2":
            view_recipe()

        elif choice == "3":
            search_recipe()

        elif choice == "4":
            add_recipe()

        elif choice == "5":
            print("\nThank you for using Recipe Notes!")
            break

        else:
            print("\nInvalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()
