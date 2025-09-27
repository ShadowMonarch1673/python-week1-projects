tasks = []


def add_task(task):
    tasks.append(task)


def remove_task(task):
    tasks.remove(task)

add_task("Learn Python")
add_task("Push to Github")
add_task("Become a millionaire!")

print("Your tasks: ", tasks)

add_task("Become a failure")

#print("Your tasks: ", tasks)

# remove_task("Become a failure")

# print("Your tasks: ", tasks)
