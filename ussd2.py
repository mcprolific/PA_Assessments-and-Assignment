#===Simulated USSD Menu Interaction===
#=====================================

# step 1: Welcome screen
print("Welcome to Publica Academy Mobile Service 🇳🇬")

# step 2: Ask customers to dial a USSD code
# This is for ZAIN
ussd_code = input("Please dial your USSD code (e.g., *123#): ")

# Step 3: Display menu options
menu = "Select an option:\n1. Check Balance\n2. Buy Airtime\n3. Buy Data"
print(menu)

# step 4: Ask user to choose an option
choice = input("Enter option number (1, 2 or 3): ")

# step 5: Confirmation message using f-string
options = {
    "1": "Check Balance",
    "2": "Buy Airtime",
    "3": "Buy Data"
}

selected_option = options.get(choice, "Invalid option")
print(f"You selected option {choice}: {selected_option}")

# step 6 & 7: If option 2 or 3, ask for amount and display summary
if choice in ["2", "3"]:
    amount = float(input("Enter amount: ₦"))
    print(f"\nTransaction Summary:\nYou have successfully purchased {selected_option} worth ₦{amount:.2f}.")
elif choice == "1":
    # Simulate a balance check (just a fixed value here)
    balance = 5000.00
    print(f"\nYour current balance is ₦{balance:.2f}.")
else:
    print("Invalid option selected. Please try again.")
