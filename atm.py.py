from abc import ABC,abstractmethod
class ATMbase(ABC):
    @abstractmethod
    def check_balance(self):
        pass
    @abstractmethod
    def deposit(self):
        pass
    @abstractmethod
    def withdraw(self):
        pass
class atm(ATMbase):

    def __init__(self):
        self.__balance=10000
        self.transaction=[]
    def check_balance(self):
        print("your balance is :",self.__balance)

    def deposit(self):
        amount=int(input("enter your ammount"))
        self.__balance=self.__balance+amount
        self.transaction.append("deposited"+str(amount))
    def withdraw(self):
        amount=int(input("entr amount to draw  :"))
        if amount <= self.__balance:
            self.__balance=self.__balance-amount
            self.transaction.append("withdrewn "+ str(amount))
            print("please collect your money")
        else:
            print("inficent balance ")
    def show_transacton(self):
        print("transection history")
        for t in self.transaction:
            print(t)
at=atm()

while True:
    print("1.check balance")
    print("2.deposit")
    print("3.withdraw")
    print("4.transections")
    print("5.exit")
    choice=int(input("enter your choice "))

    if choice==1:
        at.check_balance()
    elif choice==2:
        at.deposit()
    elif choice==3:
        at.withdraw()
    elif choice==4:
        at.show_transacton()
    elif choice==5:
        print("tank u for using atm ")
        break
    else:
        print("invlaid")
        
        
        
        
        
