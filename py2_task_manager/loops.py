MAX_TODOS = 4

user_input = input("Enter a todo: ")
user_inputs = []

while len(user_inputs) < MAX_TODOS:
    user_inputs.append(user_input)
    print("Task N{}: {}".format(len(user_inputs), user_input))
    if len(user_inputs) < MAX_TODOS:
        user_input = input("Enter a todo: ")

print(user_inputs)