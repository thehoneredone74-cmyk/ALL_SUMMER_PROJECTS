tasks = {}  # create an empty dictionary.


def add_task():  # the first function.
    
    ID = len(tasks) + 1  # add another key to the dictionary you created.
    # ask details form the user...
    title = input("Enter the title: ")  # ask for title.
    description = input("Enter description: ")  # ask for description.
    deadline = input("Enter the deadline: ")  # ask dead line.
    priority = input("Enter the level of priority(High,Medium,Low)")  # ask priority.
# create the dictionary details.
    tasks[ID] = {"title": title, "description": description, "deadline": deadline, "priority": priority, "status": "pending"}
    print("======================================Task added!!======================================")

def view_task(): 
    ID = int(input("Enter the task number you want to see: "))# ask id.
    if ID not in tasks:  # id not in task?... then tell the user it does not exist. 
        print("Task not found!")  # telling the user the id does not exist...
    else: # if the id is in the task , present it nicely..
        details = tasks[ID] # telling it which id`s details do we want.
        #then we print.. nicely.
        print(f"|   ID     ||~>> {ID}")
        print(f"|  TITLE   ||~>> {details['title']}")
        print(f"| PRIORITY ||~>> {details['priority']}")
        print(f"| DEADLINE ||~>> {details['deadline']}")
        print(f"|  STATUS  ||~>> {details['status']}")

def update_task():
    ID = int(input("Enter the id of the task you want to update: ")) # ask id.
    if ID not in tasks:   # id not in task?... then tell the user it does not exist.
        print("Task not found!")   # telling the user the id does not exist...
    else: # if the id is in the task . do whats written below..
       update_what = input("Enter what you want to update(title , description , priority , status , deadline): ").strip() # what do you want to update?
       update_to = input(f"Enter your new value for your {update_what}: ") # to what do you want to update?

    if update_what in {"title","deadline","priority","status","description"}:
        tasks[ID][update_what] = update_to # do the update..
        print("========================= Task updated =========================")

    else:
        print("invalid input . please enter valid input ('title','deadline','priority','status','description')")


   
def delete_task():
     ID = int(input("Enter the id of the task you want to delete: ")) # ask id.
     if ID not in tasks:   # id not in task?... then tell the user it does not exist.
        print("Task not found!")   # telling the user the id does not exist...
     else: # if the id is in the task . do whats written below..
        tasks.pop(ID)
        print("============================ Task deleted ============================")

def list_tasks():
    if not tasks:
        print("No task found!")
    else:
        print("=============================== ALL LISTS =============================== ")
        for ID ,details in tasks.items():
         
         
         print(f"|   ID     ||~>> {ID}")
         print(f"|  TITLE   ||~>> {details['title']}")
         print(f"| PRIORITY ||~>> {details['priority']}")
         print(f"| DEADLINE ||~>> {details['deadline']}")
         print(f"|  STATUS  ||~>> {details['status']}")

def filter_by_status():
     result = [] # create a list where you store the matching values((Pending/In Progress/Done)) to display it later as a whole.
     status = input("Enter the  status (Pending/In Progress/Done): ") # ask the status.
    
     for ID,detail in tasks.items():  #for every ID and its detail you see in the dictionary , do the following task.....
         if detail ["status"] == status: # go to the detail called "status" and check if its the same as the user input.  if it is...
             result.append(ID) # add the ID of that detail you just went through to the result list...
        

     if not result: # if our result list in the end is empty ... 
         print("No matching status found!! ")  
     else: # if its not empty..
         print(f"============ All matching ID that contain the status '{status}' are listed below ============ ")
         print(result) # print them all.

def filter_by_priority(): # same as the previous
     result = []
     priority = input("Enter the priority you want to search.(High/Medium/Low)")

     for ID,detail in tasks.items():  #for every ID and its detail you see in the dictionary , do the following task.....
         if detail ["priority"] == priority: # go to the detail called "priority" and check if its the same as the user input.  if it is...
             result.append(ID)# add the ID of that detail you just went through to the result list..

     if not result: # if our result list in the end is empty ... 
              print("No matching status found!! ")  
     else: # if its not empty..
          print(f"============ All matching items for priority '{priority}' are listed below ============ ")
          print(result) # print them all.

def mark_complete():
    ID = int(input("Enter the ID of the task you want to mark as done: ")) # ask an id
    if ID not in tasks: # if my id is not in my task ...
     print("=================================== TASK ID NOT FOUND! =================================== ")
    else: # if it is ...
        tasks[ID]["status"] = "DONE"  # change the status of the id i gave you to "DONE"
        print("==========================Task marked as complete!==========================")
             
def menu_system():
     print("================================== TO-DO LIST MANAGER ========================================")
     print("1. Add task")
     print("2. View task")
     print("3. Update task")
     print("4. Delete task")
     print("5. List all tasks")
     print("6. Filter by status")
     print("7. Filter by priority")
     print("8. Mark task as complete")
     print("9. Exit")
    
while True:

    menu_system()  # call the function 
    # just a little warning below...
    print("\N{WARNING SIGN}")
    print("Make sure your choice does not have any spaces before and after the number!!!")
    # now ask it a choice..
    choice = input ("Enter your choice:~> ")
     
    if choice == "1":
        add_task()
    elif choice == "2":
        view_task()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        list_tasks()
    elif choice == "6":
        filter_by_status()
    elif choice == "7":
       filter_by_priority()
    elif choice == "8":
        mark_complete()
    elif choice == "9":
        print(f"BYE SEE YA!")
        print("\N{WAVING HAND SIGN}")
        break
    else:
        print("Invalid choice!")