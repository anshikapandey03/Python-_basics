# Example 3
age = int(input("enter age: "))

if age < 13:
    print("child")
elif (age >= 13 and age < 18):
    print("teenager")
else:
    print("adult")



# Example 4 - Login System
username = input("enter username: ")
password = input("enter password: ")

if (username == "admin" and password == "pass"):
    print("login successful!")
elif username != "admin":
    print("wrong username, try again.")
else:
    print("wrong password, try again.")