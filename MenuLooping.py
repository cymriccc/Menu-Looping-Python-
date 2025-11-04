from colorama import Fore, Style, init
import time

init(autoreset=True)

ANSIcyan = '\033[96m'
ANSIreset = '\033[0m'
cyan = Fore.CYAN
red = Fore.RED
bright = Style.BRIGHT
dim = Style.DIM
white = Fore.WHITE
yellow = Fore.YELLOW
reset = Style.RESET_ALL

def display_menu():
    print(Fore.CYAN + "\nMenu:")
    print(Fore.CYAN + "1. Check Grades")
    print(Fore.CYAN + "2. Check COR (Certificate of Registration)")
    print(Fore.CYAN + "3. Exit")

print(Style.DIM + "=" * 20)
print(Style.BRIGHT + "    Menu Looping")
print(Style.DIM + "=" * 20)
time.sleep(1)

while True:
    display_menu()
    choice = input("Enter your choice (1-3): ")

    if choice == '1':
        print("\033[H\033[J", end="")
        print("You selected: Check Grades")

        name = input("Enter your name: ")
        student_id = input("Enter your student ID: ")

        print(f"\nHello, {name} (ID: {student_id})! Here are your grades:")

        if student_id == "1055147":
            print("Math: 88")
            print("Science: 95")
            print("History: 92")
        else:
            print("No records found for the provided student ID.")
        

        time.sleep(1)
    elif choice == '2':
        print("\033[H\033[J", end="")
        print("You selected: Check COR")

        name = input("Enter your name: ")
        student_id = input("Enter your student ID: ")

        print(f"\nHello, {name} (ID: {student_id})! Here is your Certificate of Registration (COR):")
        print("--------------------------------------------------")
        print(f"Name: {name}")
        print(f"Student ID: {student_id}")
        print("Course: Bachelor of Science in Information Technology")
        print("Status: Enrolled")
        print("--------------------------------------------------")

        time.sleep(1)
    elif choice == '3':
        print("\033[H\033[J", end="")
        print(red + "Exiting the program. Goodbye!")
        break
    else:
        print(red + "Invalid choice. Please try again.")
        time.sleep(1)