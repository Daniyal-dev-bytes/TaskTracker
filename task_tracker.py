import json

try:
    with open("tasks.json", "r") as file:
        saved_tasks = json.load(file)

    tasks = {}

    for key, value in saved_tasks.items():
        tasks[int(key)] = value

except (FileNotFoundError, json.JSONDecodeError):
    tasks = {}

# Add new tasks
number_of_tasks = int(input("How many tasks do you want to add? "))

for i in range(number_of_tasks):
    task = input("Enter task: ")

    if tasks:
        task_id = max(tasks) + 1
    else:
        task_id = 1

    tasks[task_id] = {
        "name": task,
        "completed": False
    }

# Display tasks
print("\n--- YOUR TASKS ---")

for key, values in tasks.items():
    if values["completed"]:
        print(f"{key}. {values['name']} - Completed")
    else:
        print(f"{key}. {values['name']} - Pending")

# Mark a task as completed
complete_task = int(input("\nWhich task do you want to mark done? "))

if complete_task in tasks:
    tasks[complete_task]["completed"] = True
    print("Task marked as done!")
else:
    print("Task doesn't exist.")

# Delete a task
task_to_delete = int(input("\nWhich task do you want to delete? "))

if task_to_delete in tasks:
    tasks.pop(task_to_delete)
    print("Task deleted!")
else:
    print("Task not found.")

# Save updated tasks
with open("tasks.json", "w") as file:
    json.dump(tasks, file, indent=4)

print("\nTasks saved successfully!")
