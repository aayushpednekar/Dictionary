balance = 5000.0

while True:
    print("\n--- Bank Menu ---")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print(f"Current Balance: ₹{balance:.2f}")
    elif choice == 2:
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            print(f"Deposited ₹{amount:.2f}. New Balance: ₹{balance:.2f}")
        else:
            print("Enter a valid positive amount.")
    elif choice == 3:
        amount = float(input("Enter withdrawal amount: "))
        if amount <= 0:
            print("Enter a valid positive amount.")
        elif amount > balance:
            print("Insufficient balance.")
        else:
            balance -= amount
            print(f"Withdrew ₹{amount:.2f}. Remaining Balance: ₹{balance:.2f}")
    elif choice == 4:
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid choice. Please try again.")