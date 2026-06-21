tasks = []

while True:
    print("\n--- Tasks ---")
    
    counter = 1
    for task in tasks:
        print(f"{counter}. {task}")
        counter = counter + 1

    print("\n1. Add | 2. Delete | 3. Exit")
    choice = input("Choose (1-3): ")

    if choice == "1":
        tasks.append(input("Enter task: "))
        
    elif choice == "2":
        if len(tasks) == 0:
            print("No items to delete!")
        else:
            tasks.pop(int(input("Delete number: ")) - 1)
            
    elif choice == "3":
        break
