def getText(message):
    while True:
        value = input(message).strip()

        if not value:
            print("Input cannot be empty.")
        else:
            return value


def getInt(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Please enter a whole number.")


def getFloat(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Please enter a valid number.")


def confirm(message):
    while True:
        choice = input(message + " (y/n): ").strip().lower()

        if choice == "y":
            return True
        elif choice == "n":
            return False
        else:
            print("Please enter y or n.")


def showTitle(title):
    print("=" * 40)
    print(title)
    print("=" * 40)