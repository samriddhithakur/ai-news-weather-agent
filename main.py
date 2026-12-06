print("================================")
print("     AI NEWS AND WEATHER AGENT")
print("================================")

print("Welcome! I am your AI Assistant.")

name = input("Enter your name: ")

print("Hello", name)
print("How can I help you today?")

while True:
    print("\n1. Latest News")
    print("2. Weather Information")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("News feature coming soon!")

    elif choice == "2":
        print("Weather feature coming soon!")

    elif choice == "3":
        print("Thank you for using my agent!")
        break

    else:
        print("Invalid choice. Please try again.")
