import json
with open("tasks.json", "w") as file:
    json.dump(tasks, file, indent=4)

print("Tasks saved successfully!")
try:
    with open("tasks.json", "r") as file:
        saved_tasks = json.load(file)

    tasks = {}

    for key, value in saved_tasks.items():
        tasks[int(key)] = value

except FileNotFoundError:
    tasks = {}

tasks = {
    
}
number_of_tasks = int(input("How many tasks you want to add :"))
#print (f"Number of Tasks: {number_of_tasks}")

for i in range (number_of_tasks) :
    task = input("Enter Task : ")

    tasks[i + 1] = {
        "name" : task ,
        "completed" : False
    }
print(tasks)

for key,values in tasks.items():
    if values["completed"] == True :
        print(f"{tasks[key]["name"]} is completed ")
    else :
        print(f" {tasks[key]["name"]} is pending")


complete_task = int(input("Which Task you want to mark done"))

if complete_task in tasks :
    tasks[complete_task]["completed"]  = True
    print("Task is marked done")

else :
    print("Task doesn't exist")

task_to_delete = int(input("WHich task u want to delete"))

if task_to_delete in tasks :
    tasks.pop(task_to_delete)
    print("Task Deleted")

else :
    print("Task not found")

print(tasks)
