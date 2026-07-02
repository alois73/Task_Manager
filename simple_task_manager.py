import os
import time

tasks = []

def menu():
    time.sleep(2)
    os.system('clear')
    print("Command list: ")
    print("[1] Add Task")
    print("[2] Mark as done")
    print("[3] Show All Tasks")
    print("[4] Show Completed Tasks")
    print("[5] Show Pending Tasks")
    print("[6] Remove Task")
    print("[0] Exit")

def add_task():
    name = input("Task name: ")
    priority = int(input("Priority (1 - 5): "))
    status = False
    if priority < 1 or priority > 5:
        print("Priority must be from 1 to 5...")
    else:
        tasks.append({'Name': name, 'Priority': priority, 'Status': status})
    print(tasks)

def mark_as_done():
    name = input("Task name: ")
    for task in tasks:
        if task['Name'] == name:
            task['Status'] = True
            print("Marked as Done")
            return
        
    print("This task is not on tasks list")

def show_tasks():
    if not tasks:
        print("There are currently no tasks...")
    else:
        for i in tasks:
            print(f"{i['Name']}, (Priority: {i['Priority']}, 'Status': {i['Status']})")
        os.system('pause')

def remove_task():
    name = input("Which task to remove: ")
    if not tasks:
        print("There are currently no tasks...")
    else:
        for task in tasks:
            if task['Name'] == name:
                tasks.remove(task)
                print("Task deleted...")

def show_completed():
    if not tasks:
        print("There are currently no tasks...")
    else:
        for task in tasks:
            if task['Status'] == True:
                print(task)
        os.system('pause')

def show_not_completed():
    if not tasks:
        print("There are currently no tasks...")
    else:
        for task in tasks:
            if task['Status'] == False:
                print(task)
        os.system('pause')

def main():
    print('Welcome to To-Do...')
    closed = False
    while not closed:
        menu()
        command = int(input("Enter command: "))
        if command == 1:
            add_task()
        elif command == 2:
            mark_as_done()
        elif command == 3:
            show_tasks()
        elif command == 4:
            show_completed()
        elif command == 5:
            show_not_completed()
        elif command == 6:
            remove_task()
        elif command == 0:
            closed = True
            print("Goodbye...")
        else:
            print("Invalid option. Look at command list")

main()