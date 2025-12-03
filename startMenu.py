import sys
from settingsFile import settings_area

def start_menu():
    print("\nWelcome Player!\n")

    print("please select an option:")
    print("\n1.Start Random Game")
    print("2.Settings")
    print("3.Exit")
    menu_option = int(input("\nEnter Option Here As A Number:"))

    if menu_option == 1:
        return True
    if menu_option == 2:
        settings_area()
        sys.exit()
    if menu_option == 3:
        print("\nHave a good Day/Night")
        sys.exit()
