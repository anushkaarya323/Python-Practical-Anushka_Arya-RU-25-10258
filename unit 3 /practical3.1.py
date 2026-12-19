
# MULTI-ACCOUNT BANKING APPLICATION
# Concepts: Classes, Constructors, Encapsulation & Class Variables


class BankAccount:

    # Class variables
    total_accounts = 0
    interest_rate = 4.0

    # Constructor
    def __init__(self, account_number, holder_name, balance=0):

        # Validate account number
        if not self.validate_account_number(account_number):
            raise ValueError("Invalid account number!")

        if balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        # Protected attribute
        self._account_number = account_number

        # Public attribute
        self.holder_name = holder_name

        # Private attribute
        self.__balance = balance

        # Transaction history
        self.transaction_history = []

        # Update class variable
        BankAccount.total_accounts += 1

        self.transaction_history.append(
            f"Account created with balance Rs. {balance}"
        )

    # ---------------------------------
    # Static method: Validate account
    # ---------------------------------

    @staticmethod
    def validate_account_number(account_number):

        return (
            isinstance(account_number, str)
            and account_number.isdigit()
            and len(account_number) == 10
        )

    # ---------------------------------
    # Class method: Update interest rate
    # ---------------------------------

    @classmethod
    def update_interest_rate(cls, new_rate):

        if new_rate < 0:
            print("Interest rate cannot be negative.")
            return

        cls.interest_rate = new_rate

        print("Interest rate updated to", new_rate, "%")

    # ---------------------------------
    # Deposit method
    # ---------------------------------

    def deposit(self, amount):

        if amount <= 0:
            print("Deposit amount must be positive.")
            return False

        self.__balance += amount

        self.transaction_history.append(
            f"Deposited Rs. {amount}"
        )

        print("Deposit successful!")
        return True

    # ---------------------------------
    # Withdraw with overdraft protection
    # ---------------------------------

    def withdraw(self, amount):

        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False

        # Overdraft protection
        if amount > self.__balance:
            print("Transaction declined!")
            print("Insufficient balance. Overdraft not allowed.")
            return False

        self.__balance -= amount

        self.transaction_history.append(
            f"Withdrawn Rs. {amount}"
        )

        print("Withdrawal successful!")
        return True

    # ---------------------------------
    # Transfer between accounts
    # ---------------------------------

    def transfer(self, receiver, amount):

        if not isinstance(receiver, BankAccount):
            print("Invalid receiver account!")
            return False

        if receiver is self:
            print("Cannot transfer to the same account!")
            return False

        if amount <= 0:
            print("Transfer amount must be positive.")
            return False

        if amount > self.__balance:
            print("Transfer failed! Insufficient balance.")
            return False

        # Update both account balances
        self.__balance -= amount
        receiver.__balance += amount

        # Record transactions
        self.transaction_history.append(
            f"Transferred Rs. {amount} to {receiver._account_number}"
        )

        receiver.transaction_history.append(
            f"Received Rs. {amount} from {self._account_number}"
        )

        print("Transfer completed successfully!")
        return True

    # ---------------------------------
    # Apply interest
    # ---------------------------------

    def apply_interest(self):

        interest = self.__balance * BankAccount.interest_rate / 100

        self.__balance += interest

        self.transaction_history.append(
            f"Interest credited: Rs. {interest:.2f}"
        )

        print("Interest credited: Rs.", round(interest, 2))

    # ---------------------------------
    # Display account details
    # ---------------------------------

    def display_details(self):

        print("\n------ ACCOUNT DETAILS ------")
        print("Account Number:", self._account_number)
        print("Account Holder:", self.holder_name)
        print("Balance: Rs.", round(self.__balance, 2))

    # ---------------------------------
    # Display transaction history
    # ---------------------------------

    def show_transactions(self):

        print("\n------ TRANSACTION HISTORY ------")

        if not self.transaction_history:
            print("No transactions available.")
        else:
            for transaction in self.transaction_history:
                print("-", transaction)


# ==========================================
# MAIN BANKING APPLICATION
# ==========================================

accounts = {}

while True:

    print("\n" + "=" * 45)
    print("       MULTI-ACCOUNT BANKING SYSTEM")
    print("=" * 45)

    print("1. Create New Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Check Account Details")
    print("6. View Transaction History")
    print("7. Update Bank Interest Rate")
    print("8. Apply Interest")
    print("9. Display Total Accounts")
    print("10. Exit")

    try:
        choice = int(input("\nEnter your choice: "))

    except ValueError:
        print("Invalid choice! Enter a number.")
        continue

    # ----------------------------------
    # OPTION 1: CREATE ACCOUNT
    # ----------------------------------

    if choice == 1:

        acc_no = input("Enter 10-digit account number: ")

        if not BankAccount.validate_account_number(acc_no):
            print("Invalid account number!")
            continue

        if acc_no in accounts:
            print("Account already exists!")
            continue

        name = input("Enter account holder name: ")

        try:
            balance = float(input("Enter initial deposit: "))

            accounts[acc_no] = BankAccount(
                acc_no, name, balance
            )

            print("Account created successfully!")

        except ValueError as e:
            print("Error:", e)

    # ----------------------------------
    # OPTION 2: DEPOSIT
    # ----------------------------------

    elif choice == 2:

        acc_no = input("Enter account number: ")

        if acc_no in accounts:

            try:
                amount = float(input("Enter deposit amount: "))
                accounts[acc_no].deposit(amount)

            except ValueError:
                print("Enter a valid amount!")

        else:
            print("Account not found!")

    # ----------------------------------
    # OPTION 3: WITHDRAW
    # ----------------------------------

    elif choice == 3:

        acc_no = input("Enter account number: ")

        if acc_no in accounts:

            try:
                amount = float(input("Enter withdrawal amount: "))
                accounts[acc_no].withdraw(amount)

            except ValueError:
                print("Enter a valid amount!")

        else:
            print("Account not found!")

    # ----------------------------------
    # OPTION 4: TRANSFER
    # ----------------------------------

    elif choice == 4:

        sender = input("Enter sender account number: ")
        receiver = input("Enter receiver account number: ")

        if sender in accounts and receiver in accounts:

            try:
                amount = float(input("Enter transfer amount: "))

                accounts[sender].transfer(
                    accounts[receiver], amount
                )

            except ValueError:
                print("Enter a valid amount!")

        else:
            print("One or both accounts do not exist!")

    # ----------------------------------
    # OPTION 5: ACCOUNT DETAILS
    # ----------------------------------

    elif choice == 5:

        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            accounts[acc_no].display_details()
        else:
            print("Account not found!")

    # ----------------------------------
    # OPTION 6: TRANSACTION HISTORY
    # ----------------------------------

    elif choice == 6:

        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            accounts[acc_no].show_transactions()
        else:
            print("Account not found!")

    # ----------------------------------
    # OPTION 7: UPDATE INTEREST RATE
    # ----------------------------------

    elif choice == 7:

        try:
            rate = float(input("Enter new interest rate: "))

            BankAccount.update_interest_rate(rate)

        except ValueError:
            print("Enter a valid interest rate!")

    # ----------------------------------
    # OPTION 8: APPLY INTEREST
    # ----------------------------------

    elif choice == 8:

        acc_no = input("Enter account number: ")

        if acc_no in accounts:
            accounts[acc_no].apply_interest()
        else:
            print("Account not found!")

    # ----------------------------------
    # OPTION 9: TOTAL ACCOUNTS
    # ----------------------------------

    elif choice == 9:

        print(
            "Total accounts created:",
            BankAccount.total_accounts
        )

        print(
            "Current bank interest rate:",
            BankAccount.interest_rate, "%"
        )

    # ----------------------------------
    # OPTION 10: EXIT
    # ----------------------------------

    elif choice == 10:

        print("\nThank you for using our banking system!")
        print("Application closed.")
        break

    else:
        print("Invalid menu choice! Try again.")
