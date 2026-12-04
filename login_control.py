
import time

# Login credentials
correct_username = "admin"
correct_password = "admin123"

max_attempts = 3
attempts = 0
lock_time = 30

print("================================")
print("    LOGIN ATTEMPT CONTROL SYSTEM")
print("================================")

while attempts < max_attempts:

    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:
        print("\nLogin Successful!")
        print("Welcome,", username)
        break

    else:
        attempts += 1
        remaining = max_attempts - attempts

        print("\nInvalid username or password!")

        if remaining > 0:
            print("Attempts remaining:", remaining)

        else:
            print("\nAccount Locked!")
            print("Please wait", lock_time, "seconds.")

            time.sleep(lock_time)

            print("\nAccount Unlocked!")
            attempts = 0

print("\nProgram Ended.")
