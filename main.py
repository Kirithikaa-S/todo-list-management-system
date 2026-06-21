from task_operation import (
    add_task,
    view_tasks,
    update_task,
    delete_task,
    mark_completed,
    search_task,
    task_statistics
)

while True:
    print("\n" + "=" * 30)
    print("      TO DO LIST MENU")
    print("=" * 30)
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Completed")
    print("6. Search Task")
    print("7. Task Statistics")
    print("8. Exit")
    print("=" * 30)

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        update_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        mark_completed()

    elif choice == "6":
        search_task()

    elif choice == "7":
        task_statistics()

    elif choice == "8":
        print("Thank you for using To-Do List App!")
        break