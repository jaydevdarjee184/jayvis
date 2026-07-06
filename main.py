def main():
    print("="*34)
    print("         JAYVIS v0.1")
    print("="*34)

    while True:
        command = input("> ").lower().strip()
        if command == "exit":
            print("Goodbye!")
            break
        elif command == "help":
            print("Available commands:")
            print("  help - Show this help message")
            print("  exit - Exit the program")
            print("  countdown - Start a countdown timer")
        else:
            print(f"Unknown command: {command}")
            print("Type 'help' to see available commands.")
            
if __name__ == "__main__":
    main()