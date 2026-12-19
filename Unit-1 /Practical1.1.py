 
# Menu-Driven Number Theory & Pattern Suite

while True:
    print("\n========== NUMBER THEORY & PATTERN SUITE ==========")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome Verification")
    print("3. GCD and LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option (Placeholder)")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice (1-6): "))

    except ValueError:
        print("Invalid input! Please enter a numeric choice.")
        continue

    if choice == 1:
        # Prime factors and prime check
        try:
            n = int(input("Enter a positive integer: "))

            if n <= 0:
                print("Please enter a positive integer.")
                continue

            # Prime factorization
            print("Prime factors of", n, "are:")
            num = n
            factor = 2

            while factor <= num:
                if num % factor == 0:
                    print(factor, end=" ")
                    num //= factor
                else:
                    factor += 1

            print()

            # Prime check
            if n > 1:
                is_prime = True

                for i in range(2, int(n ** 0.5) + 1):
                    if n % i == 0:
                        is_prime = False
                        break

                if is_prime:
                    print(n, "is a Prime Number.")
                else:
                    print(n, "is not a Prime Number.")
            else:
                print(n, "is not a Prime Number.")

        except ValueError:
            print("Invalid input! Enter an integer.")

    elif choice == 2:
        # Armstrong and palindrome verification
        try:
            n = int(input("Enter a non-negative integer: "))

            if n < 0:
                print("Please enter a non-negative integer.")
                continue

            # Armstrong number check
            temp = n
            digits = len(str(n))
            total = 0

            while temp > 0:
                digit = temp % 10
                total += digit ** digits
                temp //= 10

            if total == n:
                print(n, "is an Armstrong Number.")
            else:
                print(n, "is not an Armstrong Number.")

            # Palindrome check
            original = str(n)
            reversed_num = original[::-1]

            if original == reversed_num:
                print(n, "is a Palindrome.")
            else:
                print(n, "is not a Palindrome.")

        except ValueError:
            print("Invalid input! Enter an integer.")

    elif choice == 3:
        # GCD and LCM calculation
        try:
            a = int(input("Enter first integer: "))
            b = int(input("Enter second integer: "))

            if a == 0 and b == 0:
                print("GCD and LCM are undefined for 0 and 0.")
                continue

            # Euclidean algorithm for GCD
            x = abs(a)
            y = abs(b)

            while y != 0:
                x, y = y, x % y

            gcd = x

            # LCM using arithmetic operators
            if a == 0 or b == 0:
                lcm = 0
            else:
                lcm = abs((a // gcd) * b)

            print("GCD =", gcd)
            print("LCM =", lcm)

        except ValueError:
            print("Invalid input! Enter integers only.")

    elif choice == 4:
        # Numeric pyramid pattern
        try:
            rows = int(input("Enter number of rows (1-20): "))

            if rows < 1 or rows > 20:
                print("Please enter rows between 1 and 20.")
                continue

            for i in range(1, rows + 1):

                # Print leading spaces
                for j in range(rows - i):
                    print(" ", end="")

                # Print ascending numbers
                for j in range(1, i + 1):
                    print(j, end="")

                # Print descending numbers
                for j in range(i - 1, 0, -1):
                    print(j, end="")

                print()

        except ValueError:
            print("Invalid input! Enter an integer.")

    elif choice == 5:
        # Placeholder for future functionality
        print("This option will be implemented in the future.")
        pass

    elif choice == 6:
        print("Thank you for using Number Theory & Pattern Suite!")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")
        continue
