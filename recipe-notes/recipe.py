recipes = {
    "Pasta": {
        "ingredients": [
            "Pasta",
            "Tomato",
            "Onion",
            "Salt",
            "Cheese"
        ],
        "instructions": "Boil pasta, prepare sauce, mix and serve."
    },

    "Sandwich": {
        "ingredients": [
            "Bread",
            "Butter",
            "Tomato",
            "Cucumber"
        ],
        "instructions": "Apply butter, add vegetables and grill."
    },

    "Tea": {
        "ingredients": [
            "Water",
            "Milk",
            "Tea Powder",
            "Sugar"
        ],
        "instructions": "Boil water, add tea powder, milk and sugar."
    }
}

for name, details in recipes.items():
    print("\nRecipe:", name)
    print("Ingredients:", details["ingredients"])
    print("Instructions:", details["instructions"])
