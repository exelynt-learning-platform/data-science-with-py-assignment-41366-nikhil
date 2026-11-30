
def display_header(title):
    print("\n" + "=" * 40)
    print(title.center(40))
    print("=" * 40)


def display_recipes(recipes):
    display_header("ALL RECIPES")

    for name in recipes:
        print("-", name)


def view_recipe(recipes):
    display_recipes(recipes)

    name = input("\nEnter recipe name: ").strip()

    if name in recipes:
        recipe = recipes[name]

        display_header("RECIPE DETAILS")
        print("Name:", name)
        print("Category:", recipe["category"])
        print("Preparation Time:", recipe["prep_time"], "minutes")

        print("\nIngredients:")
        for ingredient in recipe["ingredients"]:
            print("-", ingredient)

        print("\nInstructions:")
        for step, instruction in enumerate(
            recipe["instructions"], start=1
        ):
            print(f"{step}. {instruction}")

    else:
        print("Recipe not found!")


def search_recipe(recipes):
    search = input("\nSearch recipe: ").strip().lower()

    found = [
        name for name in recipes
        if search in name.lower()
    ]

    if found:
        display_header("SEARCH RESULTS")
        for name in found:
            print("-", name)
    else:
        print("No matching recipe found!")


def add_recipe(recipes):
    display_header("ADD NEW RECIPE")

    name = input("Enter recipe name: ").strip()

    if not name:
        print("Recipe name cannot be empty!")
        return

    if name in recipes:
        print("Recipe already exists!")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    try:
        prep_time = int(
            input("Enter preparation time in minutes: ")
        )

        if prep_time <= 0:
            print("Preparation time must be positive!")
            return

    except ValueError:
        print("Please enter a valid number!")
        return

    ingredients = input(
        "Enter ingredients separated by commas: "
    ).split(",")

    if not all(item.strip() for item in ingredients):
        print("Ingredients cannot contain empty values!")
        return

    ingredients = [item.strip() for item in ingredients]

    instructions = input(
        "Enter instructions separated by commas: "
    ).split(",")

    if not all(item.strip() for item in instructions):
        print("Instructions cannot contain empty values!")
        return

    instructions = [item.strip() for item in instructions]

    recipes[name] = {
        "category": category,
        "prep_time": prep_time,
        "ingredients": ingredients,
        "instructions": instructions
    }

    print("\nRecipe added successfully!")


def main():
    recipes = {
        "Pasta": {
            "category": "Italian",
            "prep_time": 25,
            "ingredients": [
                "Pasta", "Tomatoes", "Onion", "Garlic", "Cheese"
            ],
            "instructions": [
                "Boil pasta",
                "Prepare tomato sauce",
                "Mix pasta with sauce",
                "Garnish with cheese"
            ]
        },

        "Vegetable Sandwich": {
            "category": "Breakfast",
            "prep_time": 15,
            "ingredients": [
                "Bread", "Butter", "Tomato", "Cucumber", "Onion"
            ],
            "instructions": [
                "Apply butter to bread",
                "Add chopped vegetables",
                "Grill until golden brown",
                "Serve with sauce"
            ]
        },

        "Masala Tea": {
            "category": "Beverages",
            "prep_time": 10,
            "ingredients": [
                "Water", "Milk", "Tea Powder", "Sugar", "Ginger"
            ],
            "instructions": [
                "Boil water",
                "Add tea powder and ginger",
                "Add milk and sugar",
                "Strain and serve"
            ]
        }
    }

    while True:
        display_header("RECIPE NOTES")

        print("1. Display All Recipes")
        print("2. View Recipe Details")
        print("3. Search Recipe")
        print("4. Add New Recipe")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ").strip()

        if choice == "1":
            display_recipes(recipes)

        elif choice == "2":
            view_recipe(recipes)

        elif choice == "3":
            search_recipe(recipes)

        elif choice == "4":
            add_recipe(recipes)

        elif choice == "5":
            print("Thank you for using Recipe Notes!")
            break

        else:
            print("Invalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()
