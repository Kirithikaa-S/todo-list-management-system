from db import get_connection


def add_task():
    task_name = input("Enter Task Name: ")
    priority = input("Enter Priority (High/Medium/Low): ")

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO tasks(task_name, priority)
    VALUES(%s, %s)
    """

    cursor.execute(query, (task_name, priority))
    conn.commit()

    print("Task Added Successfully!")

    cursor.close()
    conn.close()


def view_tasks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    print("\n----- TASK LIST -----")

    if not tasks:
        print("No tasks found!")

    for task in tasks:
        print(f"ID: {task[0]}")
        print(f"Task: {task[1]}")
        print(f"Priority: {task[2]}")
        print(f"Status: {task[3]}")
        print("-" * 30)

    cursor.close()
    conn.close()


def update_task():
    task_id = int(input("Enter Task ID to Update: "))
    new_task = input("Enter New Task Name: ")
    new_priority = input("Enter New Priority: ")

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE tasks
    SET task_name=%s, priority=%s
    WHERE id=%s
    """

    cursor.execute(query, (new_task, new_priority, task_id))
    conn.commit()

    print("Task Updated Successfully!")

    cursor.close()
    conn.close()


def delete_task():
    task_id = int(input("Enter Task ID to Delete: "))

    conn = get_connection()
    cursor = conn.cursor()

    query = "DELETE FROM tasks WHERE id=%s"

    cursor.execute(query, (task_id,))
    conn.commit()

    print("Task Deleted Successfully!")

    cursor.close()
    conn.close()


def mark_completed():
    task_id = int(input("Enter Task ID to Mark Completed: "))

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    UPDATE tasks
    SET status='Completed'
    WHERE id=%s
    """

    cursor.execute(query, (task_id,))
    conn.commit()

    print("Task Marked as Completed!")

    cursor.close()
    conn.close()

def search_task():
    keyword = input("Enter Task Name to Search: ")

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT * FROM tasks
    WHERE task_name LIKE %s
    """

    cursor.execute(query, ('%' + keyword + '%',))
    tasks = cursor.fetchall()

    print("\nSearch Results")

    for task in tasks:
        print(task)

    cursor.close()
    conn.close()

def task_statistics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM tasks")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status='Completed'")
    completed = cursor.fetchone()[0]

    pending = total - completed

    print("\n===== TASK STATISTICS =====")
    print("Total Tasks :", total)
    print("Completed Tasks :", completed)
    print("Pending Tasks :", pending)

    cursor.close()
    conn.close()