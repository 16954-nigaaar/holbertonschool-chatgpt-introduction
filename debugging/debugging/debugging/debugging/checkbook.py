#!/usr/bin/python3
import math


class Checkbook:
    def __init__(self):
        self.balance = 0.0

    def deposit(self, amount):
        self.balance += amount
        print("Deposited ${:.2f}".format(amount))
        print("Current Balance: ${:.2f}".format(self.balance))

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds to complete the withdrawal.")
        else:
            self.balance -= amount
            print("Withdrew ${:.2f}".format(amount))
            print("Current Balance: ${:.2f}".format(self.balance))

    def get_balance(self):
        print("Current Balance: ${:.2f}".format(self.balance))


def get_amount(prompt):
    while True:
        try:
            amount = float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if not math.isfinite(amount) or amount <= 0:
            print("Amount must be a positive number.")
            continue
        return amount


def main():
    cb = Checkbook()
    while True:
        try:
            action = input("What would you like to do? (deposit, withdraw, balance, exit): ")
            action = action.strip().lower()
            if action == 'exit':
                break
            elif action == 'deposit':
                cb.deposit(get_amount("Enter the amount to deposit: $"))
            elif action == 'withdraw':
                cb.withdraw(get_amount("Enter the amount to withdraw: $"))
            elif action == 'balance':
                cb.get_balance()
            else:
                print("Invalid command. Please try again.")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break


if __name__ == "__main__":
    main()
