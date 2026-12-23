tasks = []

def add_task(title):
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty")

    task = {
        "id": len(tasks) + 1,
        "title": title.strip(),
        "completed": False
    }

    tasks.append(task)
    return task
    
def list_tasks():
    return tasks

def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return True
    return False

def delete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return True
    return False

if __name__ == "__main__":
    add_task("Learn GitHub")
    add_task("Understand Git commands")
    print("All tasks:")
    for task in list_tasks():
        print(task)
