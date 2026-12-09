from bank import BankAccount, InsufficientFundError


if __name__ == "__main__" :
    try:
        acc = BankAccount("Kathir", 1000)
        print(f"Account Details {acc}")
        acc.deposit(50)

    except (ValueError, InsufficientFundError) as err:
        print(err)

    else:
        print("Transaction Successfully Completed!")
        print(f"Account Balance: {acc}")

    finally:
        print("Session Closed")
