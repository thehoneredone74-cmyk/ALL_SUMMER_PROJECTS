shopping_list = []

print("(1) Add Item \n(2) Remove Item \n(3) Show List \n(4) Exit")
choice = input('Please select an option: ')
while True:
     
    if choice == "1":
        item = input('Enter the item you want to add: ')
        if item in shopping_list:
            while item in shopping_list:
                print(f"{item} is already in the shopping list.\n Choose an item not found in your shopping list.")
                item = input(f'Enter the item you want to add other than {item}. because {item} is already in your list: ')
        elif item not in shopping_list:
            shopping_list.append(item)
            print(f"{item} has been added to the shopping list.")
        
        print("(1) Add Item \n(2) Remove Item \n(3) Show List \n(4) Exit")
        choice = input('Please select an option: ')
        
    elif choice == "2":
        items = input('Enter the item you want to remove: ')
        if items in shopping_list:
            shopping_list.remove(items)
            print(f"{items}is removed from the shopping list")
        elif items not in shopping_list:
            while items not in shopping_list:
                print(f"{items} are not found in you shopping list , please enter an item already found in you shopping list to remove")
                items = input(f'Enter the item you want to remove other than {items}. because {items} is not in your list: ')
            
            print("(1) Add Item \n(2) Remove Item \n(3) Show List \n(4) Exit")
            choice = input('Please select an option: ')
        
    elif choice == "3":
        print(f"Your shopping list : {shopping_list}")
        print("(1) Add Item \n(2) Remove Item \n(3) Show List \n(4) Exit")
        choice = input('Please select an option: ')
        

    elif choice == "4":
     print("Okay!, see ya!")
     break