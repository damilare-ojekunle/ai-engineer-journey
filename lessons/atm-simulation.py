class Atm:
    def __init__(self,account_name,balance,pin):
        self.account_name = account_name
        self.__balance = balance
        self.__pin = pin
    def checkBalance(self):
        print(f"Your balance is {self.__balance }")
    def deposit(self,amount):
        self.__balance += amount
        print(f"{amount},deposited successfully")
        pass
    def withdraw(self,amount,pin):
        if pin != self.__pin:
            print("Incorrect pin")
        elif amount > self.__balance:
            print("Insufficient funds")
        else:
            self.__balance -= amount
            print(f"{amount} withdrawn successfully")
       

user1 = Atm("Dare",30000,9098)
user1.deposit(2000)
user1.withdraw(5000,9098)
user1.checkBalance()
# user2 = Atm("Tayo",9000,9087)
# print(user1.account_name)
# print(user1.balance)