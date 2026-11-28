shopping_list = []

print("(1) Add Item \n(2) Remove Item \n(3) Show List \n(4) Exit")
choice = input('Please select an option: ')
while True:
     
    if choice == "1":
        item = input('Enter the item you want to add: ')
        # FIX 3: reject empty/whitespace-only input
        if not item.strip():
            print("You cannot add an empty item.")
        elif item in shopping_list:
            while item in shopping_list:
                print(f"{item} is already in the shopping list.\n Choose an item not found in your shopping list.")
                item = input(f'Enter the item you want to add other than {item}. because {item} is already in your list: ')
            shopping_list.append(item)          # FIX 3b: append after retry loop succeeds
            print(f"{item} has been added to the shopping list.")
        else:
            shopping_list.append(item)
            print(f"{item} has been added to the shopping list.")
        
        print("(1) Add Item \n(2) Remove Item \n(3) Show List \n(4) Exit")
        choice = input('Please select an option: ')
        
    elif choice == "2":
        items = input('Enter the item you want to remove: ')
        if items in shopping_list:
            shopping_list.remove(items)
            print(f"{items} is removed from the shopping list")   # FIX: added missing space
        else:
            while items not in shopping_list:
                print(f"{items} are not found in you shopping list , please enter an item already found in you shopping list to remove")
                items = input(f'Enter the item you want to remove other than {items}. because {items} is not in your list: ')
            # FIX 2: actually remove the item after the retry loop succeeds
            shopping_list.remove(items)
            print(f"{items} is removed from the shopping list")
        
        print("(1) Add Item \n(2) Remove Item \n(3) Show List \n(4) Exit")
        choice = input('Please select an option: ')
        
    elif choice == "3":
        print(f"Your shopping list : {shopping_list}")
        print("(1) Add Item \n(2) Remove Item \n(3) Show List \n(4) Exit")
        choice = input('Please select an option: ')
        
    elif choice == "4":
        print("Okay!, see ya!")
        break

    # FIX 1: handle invalid menu choices instead of silently looping forever
    else:
        print("Invalid option. Please choose 1, 2, 3, or 4.")
        print("(1) Add Item \n(2) Remove Item \n(3) Show List \n(4) Exit")
        choice = input('Please select an option: ')
