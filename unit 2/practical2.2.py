
# Functional Data Pipeline & Recursive Toolkit
# Topic: Functions, Scope, Lambda, Map, Filter & Recursion

# Global variable to track operations
total_operations = 0


# ==========================================
# A. RECURSIVE FUNCTIONS
# ==========================================

# 1. Fibonacci sequence
def fibonacci(n):
    if n <= 0:
        return []

    if n == 1:
        return [0]

    if n == 2:
        return [0, 1]

    sequence = fibonacci(n - 1)
    sequence.append(sequence[-1] + sequence[-2])

    return sequence


# 2. Factorial using recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# 3. Recursive list sum
def recursive_sum(numbers, index=0):
    if index == len(numbers):
        return 0

    return numbers[index] + recursive_sum(
        numbers, index + 1
    )


# 4. Recursive binary search
def binary_search(numbers, target, low, high):

    if low > high:
        return -1

    mid = (low + high) // 2

    if numbers[mid] == target:
        return mid

    elif target < numbers[mid]:
        return binary_search(
            numbers, target, low, mid - 1
        )

    else:
        return binary_search(
            numbers, target, mid + 1, high
        )


# ==========================================
# B. FUNCTIONS AND SCOPE
# ==========================================

# Default argument demonstration
def calculate_bill(price, quantity=1):
    return price * quantity


# Keyword argument demonstration
def student_details(name, course, year):
    print("Student Name:", name)
    print("Course:", course)
    print("Year:", year)


# Local and global scope demonstration
def operation_tracker():
    global total_operations

    local_count = 1
    total_operations += local_count

    print("Local operation count:", local_count)
    print("Global operation count:", total_operations)


# ==========================================
# C. DATA TRANSFORMATION PIPELINE
# ==========================================

def data_pipeline(numbers):

    print("\nOriginal List:", numbers)

    # Step 1: Remove negative numbers
    clean_numbers = list(
        filter(lambda x: x >= 0, numbers)
    )

    print("After removing negatives:", clean_numbers)

    # Step 2: Extract even numbers
    even_numbers = list(
        filter(lambda x: x % 2 == 0, clean_numbers)
    )

    print("Even Numbers:", even_numbers)

    # Step 3: Apply 10% discount
    discounted = list(
        map(lambda x: round(x * 0.90, 2), even_numbers)
    )

    print("After 10% Discount:", discounted)

    # Step 4: Calculate squares
    squared = list(
        map(lambda x: x ** 2, even_numbers)
    )

    print("Squared Values:", squared)

    return clean_numbers, even_numbers, discounted, squared


# ==========================================
# MAIN MENU-DRIVEN PROGRAM
# ==========================================

while True:

    print("\n" + "=" * 50)
    print("      FUNCTIONAL DATA PIPELINE & TOOLKIT")
    print("=" * 50)

    print("1. Fibonacci Sequence")
    print("2. Factorial Calculation")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default Argument Demonstration")
    print("6. Keyword Argument Demonstration")
    print("7. Local and Global Scope")
    print("8. Data Transformation Pipeline")
    print("9. Display Total Operations")
    print("10. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

    except ValueError:
        print("Invalid choice! Enter a number.")
        continue

    # --------------------------------------
    # OPTION 1: FIBONACCI
    # --------------------------------------

    if choice == 1:

        try:
            n = int(input("Enter number of terms: "))

            if n < 1 or n > 30:
                print("Enter a value between 1 and 30.")
                continue

            result = fibonacci(n)

            print("Fibonacci Sequence:", result)

            total_operations += 1

        except ValueError:
            print("Please enter an integer.")

    # --------------------------------------
    # OPTION 2: FACTORIAL
    # --------------------------------------

    elif choice == 2:

        try:
            n = int(input("Enter a number: "))

            if n < 0 or n > 900:
                print("Enter a number between 0 and 900.")
                continue

            print("Factorial =", factorial(n))

            total_operations += 1

        except ValueError:
            print("Invalid integer!")

    # --------------------------------------
    # OPTION 3: RECURSIVE LIST SUM
    # --------------------------------------

    elif choice == 3:

        try:
            numbers = list(
                map(int, input(
                    "Enter numbers separated by spaces: "
                ).split())
            )

            print("List:", numbers)
            print("Recursive Sum:", recursive_sum(numbers))

            total_operations += 1

        except ValueError:
            print("Enter integers only!")

    # --------------------------------------
    # OPTION 4: RECURSIVE BINARY SEARCH
    # --------------------------------------

    elif choice == 4:

        try:
            numbers = list(
                map(int, input(
                    "Enter sorted numbers separated by spaces: "
                ).split())
            )

            numbers.sort()

            target = int(input("Enter number to search: "))

            result = binary_search(
                numbers, target, 0, len(numbers) - 1
            )

            if result != -1:
                print("Element found at index:", result)
            else:
                print("Element not found.")

            total_operations += 1

        except ValueError:
            print("Invalid input! Enter integers.")

    # --------------------------------------
    # OPTION 5: DEFAULT ARGUMENTS
    # --------------------------------------

    elif choice == 5:

        price = float(input("Enter product price: "))

        print(
            "Bill with default quantity:",
            calculate_bill(price)
        )

        quantity = int(input("Enter quantity: "))

        print(
            "Bill with given quantity:",
            calculate_bill(price, quantity)
        )

        total_operations += 1

    # --------------------------------------
    # OPTION 6: KEYWORD ARGUMENTS
    # --------------------------------------

    elif choice == 6:

        student_details(
            year=2,
            name="Rahul",
            course="Python Programming"
        )

        total_operations += 1

    # --------------------------------------
    # OPTION 7: LOCAL AND GLOBAL SCOPE
    # --------------------------------------

    elif choice == 7:

        operation_tracker()

    # --------------------------------------
    # OPTION 8: DATA PIPELINE
    # --------------------------------------

    elif choice == 8:

        try:
            numbers = list(
                map(float, input(
                    "Enter numbers separated by spaces: "
                ).split())
            )

            data_pipeline(numbers)

            total_operations += 1

        except ValueError:
            print("Please enter valid numeric values.")

    # --------------------------------------
    # OPTION 9: OPERATION COUNTER
    # --------------------------------------

    elif choice == 9:

        print(
            "Total Operations Executed:",
            total_operations
        )

    # --------------------------------------
    # OPTION 10: EXIT
    # --------------------------------------

    elif choice == 10:

        print("\nProgram terminated successfully!")
        print("Total Operations:", total_operations)
        break

    else:
        print("Invalid menu choice! Try again.")
