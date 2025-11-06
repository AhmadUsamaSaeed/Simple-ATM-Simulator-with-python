# #Simple ATM Simulator**

# Simulate an ATM system with options:
# * Check Balance
# * Deposit Money
# * Withdraw Money
# * Exit
#   Keep looping until the user chooses exit.

# *(Concepts: Conditionals, Loops, Functions)*

# 💳 Simple ATM Simulator

user_pin = 1234
balance = 0
attempts = 3

while attempts > 0:
    ask_pin = int(input("Enter your PIN: "))

    if ask_pin == user_pin:
        print("✅ Correct PIN! Welcome to your account.")
        
        while True:
            print("\n--- ATM Menu ---")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            option = int(input("Select an option: "))

            if option == 1:
                print(f"💰 Your current balance is: {balance}")
            elif option == 2:
                deposit = int(input("Enter amount to deposit: "))
                balance += deposit
                print(f"✅ {deposit} deposited successfully!")
            elif option == 3:
                withdraw = int(input("Enter amount to withdraw: "))
                if withdraw > balance:
                    print("❌ Insufficient balance.")
                else:
                    balance -= withdraw
                    print(f"✅ {withdraw} withdrawn successfully!")
            elif option == 4:
                print("👋 Thank you for using the ATM. Goodbye!")
                break
            else:
                print("⚠️ Invalid option. Try again.")
        break

    else:
        attempts -= 1
        print(f"❌ Wrong PIN. Remaining attempts: {attempts}")

        if attempts == 0:
            print("🚫 Your card has been blocked. Please contact the bank.")



    