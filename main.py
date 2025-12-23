import functions

recipes = []
file = "recipes.csv"

while True:
    try:
        system = int(input("1 - Add a recipe\n2 - Search a recipe\n3 - Show the recipes\n4 - Delete a recipe\n5 - Quit\nWhat do you want to do? "))
        if system < 1 or system > 5:
            print("Enter a valid value\n")
        else:
            if system == 1:
                recipe_name = input("Enter the name of the recipe: ").lower()
                if functions.ver.search_name(recipes,recipe_name):
                    print("There is another recipe with that name\n")
                else:
                    recipe_ingredients = int(input("How many ingredients the recipe has? "))
                    recipe_steps = int(input("How many steps the recipe has? "))
                    functions.recipes.add(recipes,recipe_name,recipe_steps,recipe_ingredients)
            elif system == 2:
                if functions.ver.not_empthy(recipes):
                    recipe_name = input("Enter the name of the recipe: ").lower()
                    functions.recipes.search_name(recipes,recipe_name)
                else:
                    print("There are not recipes added\n")
            elif system == 3:
                if functions.ver.not_empthy(recipes):
                    functions.recipes.show(recipes)
                else:
                    print("There are not recipes added\n")
            elif system == 4:
                if functions.ver.not_empthy(recipes):
                    recipe_name = input("Enter the name of the recipe: ").lower()
                    functions.recipes.delete(recipes,recipe_name)
                else:
                    print("There are not recipes added\n")
            else:
                functions.csv_functions.writer(recipes,file,["name","ingredients","steps"])
                break
    except:
        print("Enter a valid value\n")