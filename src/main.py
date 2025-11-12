from commands import *
from utils import parse_input, load_data, save_data
from views import ConsoleView

def main():
    book = load_data()
    view = ConsoleView()

    view.show_message("Welcome to the assistant bot!")
    while True:
        user_input = view.get_input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            view.show_message("Good bye!")
            save_data(book)
            break

        elif command == "hello":
            view.show_message("How can I help you?")

        elif command == "add":
            view.show_message(add_contact(args, book))

        elif command == "change":
            view.show_message(change_contact(args, book))

        elif command == "phone":
            view.show_message(print_phone_numbers(args, book))

        elif command == "all":
            view.show_message(print_all_contacts(book))

        elif command == "add-birthday":
            view.show_message(add_birthday(args, book))

        elif command == "show-birthday":
            view.show_message(show_birthday(args, book))

        elif command == "birthdays":
            view.show_message(birthdays(book))

        else:
            view.show_message("Invalid command.")

if __name__ == '__main__':
    main()