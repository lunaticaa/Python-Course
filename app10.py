for number in range(3):
    print("Sending a message", number + 1, (number + 1) * ".")
for number in range(1, 10, 2):
    print("Sending a message", number, number * ".")

successful = False
for number in range(3):
    print("Attempt")
    if successful:
        print("Successful")
        break
else:
    print("Attempted 3 times")
