def read_tasks():
    try:
        file = open("tasks.txt", "r")
        data = file.readlines()
        file.close()
        tasks = []
        for line in data:
            tasks.append(line.strip())
        return tasks
    except:
        return []


def write_tasks(tasks):
    file = open("tasks.txt", "w")
    for t in tasks:
        file.write(t + "\n")
    file.close()


def show(tasks):
    if len(tasks) == 0:
        print("No tasks found")
    else:
        print("\nTasks:")
        count = 1
        for t in tasks:
            print(count, "-", t)
            count += 1


def main():
    tasks = read_tasks()
    print("WELCOME TO THE TASK MANAGEMENT APP")

    while True:
        print("\n1 Add")
        print("2 Update")
        print("3 Delete")
        print("4 View")
        print("5 Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            t = input("Enter task: ")
            tasks.append(t)
            write_tasks(tasks)
            print("Added")

        elif choice == "2":
            show(tasks)
            num = int(input("Enter number to update: "))
            if num >= 1 and num <= len(tasks):
                new_t = input("Enter new task: ")
                tasks[num - 1] = new_t
                write_tasks(tasks)
                print("Updated")
            else:
                print("Invalid number")

        elif choice == "3":
            show(tasks)
            num = int(input("Enter number to delete: "))
            if num >= 1 and num <= len(tasks):
                removed = tasks.pop(num - 1)
                write_tasks(tasks)
                print("Deleted:", removed)
            else:
                print("Invalid number")

        elif choice == "4":
            show(tasks)

        elif choice == "5":
            write_tasks(tasks)
            print("Saving tasks...Goodbye!")
            break

        else:
            print("Wrong choice. Try again")


main()