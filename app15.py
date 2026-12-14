def greet(name):
    print(f"Hi {name}")


greet("amir")


def greet_2(name):
    return f"Hi {name}"


message = greet_2("Amir")
file = open("content.txt", "w")
file.write(message)
