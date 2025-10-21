print("=================================")
print(" 🐍PYTHON INTERACTIVE TUTORIAL   ")
print("=================================")

print("📘PRELIM LESSONS")
print("1.Introduction")
print("2.What is programming")
print("3.Python Print Syntax")
print("4.Python Comments")
print("5.Variables and Data Types")
print("6.Arithmetic Operators")

print("📒MIDTERM LESSON")
print("7.Input Function")
print("8.f-String")
print("9.Conditional Statement")

print("📙FINAL LESSON")
print("10.Looping")
print("=================================")

while True:
    print()
    print("Enter 0 to stop")
    choose = int(input("Choose From The Menu (1-10):"))

    if choose == 0:
        break
    elif choose == 1:
        print()
        print("Introduction:")
        print(
            "Programming is a way to communicate with computers by writing code. \n"
            "It allows us to create software, apps, websites, "
            "and automate tasks by giving instructions that computers can understand and execute.")
        print()
    elif choose == 2:
        print()
        print("What is Programming:")
        print("Programming is the process of writing instructions for a computer to perform specific tasks. "
              "It involves creating code using programming languages to solve problems or automate tasks.")
        print()
    elif choose == 3:
        print()
        print("Python print() function:")
        print("The print() function in Python is used to display output to the console. "
              "It takes one or more items, converts them to strings if necessary, and prints them. "
              "By default, it separates multiple items with spaces and ends with a newline.")
        print("\nprint(Hello, world!)")
        print()
    elif choose == 4:
        print()
        print("Python Comments:")
        print("Comments in Python are lines of text in the code that are ignored by the interpreter "
              "and used to explain or annotate the code for better readability. Single-line comments start with the '#' symbol.")

    elif choose == 5:
        print()
        print("Variables:")
        print("Variables are named containers used to store information or data in a program. "
              "They allow you to label and keep track of values that can be used and changed throughout the code.\n")

        print("Data Types:")
        print("Data types define the category or kind of data that a variable holds. "
              "They determine what operations can be performed on the data and how it is stored in memory. "
              "Common data types include numbers, text (strings), boolean values, and collections like lists or dictionaries.")

    elif choose == 6:
        print()
        print("Arithmetic Operators:")
        print("Arithmetic operators are special symbols used to perform mathematical calculations on numeric values.")
        print(
            "They allow you to add, subtract, multiply, divide, and perform other basic math operations in your code.\n")
        print("Common arithmetic operators in Python include:")
        print("- + (addition)")
        print("- - (subtraction)")
        print("- * (multiplication)")
        print("- / (division)")
        print("- % (modulus, which gives the remainder)")
        print("- ** (exponentiation, for powers)")
        print("- // (floor division, which divides and rounds down to the nearest whole number)")
    elif choose == 7:
        print()
        print("Input Function:")
        print("The input() function in Python allows the program to take input from the user via the keyboard.")
        print("When called, it pauses the program’s execution and waits for the user to type something.")
        print(
            "After the user presses Enter, the function returns the input as a string that can be used in the program.")
    elif choose == 8:
        print()
        print("f-Strings:")
        print(
            "f-Strings, or formatted string literals, are a way to embed expressions inside string literals using curly braces {}.")
        print(
            "They were introduced in Python 3.6 and provide a concise and readable way to include variables or expressions inside strings.")
        print(
            "By prefixing a string with the letter 'f', you can directly insert variables and expressions into the string.")
    elif choose == 9:
        print()
        print("Conditional Statements:")
        print("Conditional statements allow a program to execute certain code only if a specific condition is true.")
        print("They enable decision-making by controlling the flow of the program based on conditions.")
        print("The most common conditional statements in Python are if, elif, and else.")
    elif choose == 10:
        print()
        print("Looping:")
        print("Looping is a way to repeat a block of code multiple times.")
        print("It helps automate repetitive tasks and process items in a collection.")
        print("Python mainly uses two types of loops: for loops and while loops.")
    else:
        print("\nPlease Choose From The Menu!")
print("\n Goodluck!")