class ver:
    def not_empthy(_list):
        if not _list:
            return False
        else:
            return True
    
    def search_name(_list,name):
        for i in range(len(_list)):
            if name == _list[i]["name"]:
                return True, i
        return False

class recipes: 
    def add(_list,name,number_steps,number_ingredients):
        steps = []
        ingredients = []
        print("Add the ingredients")
        for i in range(number_ingredients):
            ingredients.append(input(f"{i + 1} - "))  
        print("Add the steps")    
        for i in range(number_steps):  
            steps.append(input(f"{i + 1} - "))
        _list.append({"name":name,"ingredients":ingredients,"steps":steps})
        print("Sucessfully added\n")

    def print(_list,i):
        print(f"Name: {_list[i]["name"]}\nIngredients:")
        for e in range(len(_list[i]["ingredients"])):
            print(f"{e + 1} - {_list[i]["ingredients"][e]}")
        print("Steps:")
        for e in range(len(_list[i]["steps"])):
            print(f"{e + 1} - {_list[i]["steps"][e]}")
        print("")
    
    def search_name(_list,name):
        search, i = ver.search_name(_list,name)
        if search:
            recipes.print(_list,i)
            return
        else:
            print("There is not a recipe with that name.")
    
    def show(_list):
        for i in range(len(_list)):
            recipes.print(_list,i)

    def delete(_list,name):
        search, i = ver.search_name(_list,name)
        if search:
            _list.pop(i)
            print("Sucessfully deleted\n")
        else:
            print("There is not a recipe with that name.")