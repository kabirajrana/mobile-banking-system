user = {
    "username": 'kabiraj',
    "password": 'kabiraj123',
    'pin': 1234,
    'balance': 50000
}

# Register new user
def register():
    username = input('Please enter your username: ')
    if username != user['username']:
        password = input('Enter your password: ')
        print('✅ Registered successfully!')
    else:
        print('❌ User already exists.')

# Login system
def login():
    username = input('Enter your username: ')
    password = input('Enter your password: ')
    if username == user['username'] and password == user['password']:
        print('✅ Login Successful.')
        return True
    else:
        print('❌ Invalid username or password.')
        return False
    
# Balance check
def balance_check():
    print(f"💰 Your current balance is: {user['balance']}")

# Deposit money
def deposit():
    try:
        amount = float(input('Enter amount to deposit: Rs. '))
        if amount > 0:
            user['balance'] += amount
            print(f"✅ Rs. {amount} deposited. New balance: Rs. {user['balance']}.")
        else:
            print('❌ Amount must be greater than 0.')
    except ValueError:
        print('❌ Invalid input! Please enter a number.')

# Withdraw system
def withdraw():
    try:
        amount = float(input('Enter withdraw amount Rs: '))
        pin = int(input("Enter your transaction PIN: "))

        # Pin checking 
        if pin != user['pin']:
            print('❌ Invalid PIN.')
            return

        # Amount checking
        if 0 < amount <= user['balance']:
            user['balance'] -= amount
            print(f"✅ Withdraw successful. Rs. {amount} withdrawn.")
            print(f"💰 Remaining balance: Rs. {user['balance']}")
        else:
            print('❌ Insufficient balance or invalid amount.')
    except ValueError:
        print('❌ Invalid input! Enter a valid number.')

# Main mobile banking system
def banking_system():
    if login():
        while True:
            print("\n==== 📱 Mobile Banking Menu ====")
            print('1. Check Balance')
            print('2. Deposit Money')
            print('3. Withdraw Money')
            print('4. Logout')

            choose_option = input('Choose one option: ')
            if choose_option == '1':
                balance_check()
            elif choose_option == '2':
                deposit()
            elif choose_option == '3':
                withdraw()
            elif choose_option == '4':
                print("👋 Logged out. Thank you for using Mobile Banking!")
                break
            else:
                print('❌ Invalid choice. Please choose 1-4.')

# Run the system
banking_system()
