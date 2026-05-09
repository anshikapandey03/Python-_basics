# Conditional Statements - Example 1
age = int(input("enter age: "))

if age >= 18:          
    print("you can vote")
    print("you can drive")
else:
    print("you can't vote")
    print("you can't drive")



# Example 2 - Traffic Light
color = input("enter color: ")

if color == "red":
    print("Stop")
elif color == "yellow":
    print("Look")
elif color == "green":
    print("Go")
else:
    print("wrong color")