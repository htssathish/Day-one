class Ground:
    def __init__(self, name, account_number, amount, id_):
        self.__name = name
        self.__account_number = account_number
        self.__amount = amount
        self.__id = id_

    # ---- private helper methods ----
    def __display_name(self):
        print("Account Holder Name is", self.__name)

    def __display_account_number(self):
        print("Account Number is", self.__account_number)

    def __display_amount(self):
        print("Amount is", self.__amount)

    def __display_id(self):
        print("Account Holder ID is", self.__id)

    # ---- public methods ----
    def display(self):
        self.__display_name()
        self.__display_account_number()
        self.__display_amount()
        self.__display_id()

    def deposit(self, value):
        if value <= 0:
            print("Deposit must be greater than 0")
            return
        self.__amount += value
        print(f"Deposited {value}. New balance: {self.__amount}")

    def withdraw(self, value):
        if value <= 0:
            print("Withdrawal must be greater than 0")
        elif value > self.__amount:
            print("Insufficient balance")
        else:
            self.__amount -= value
            print(f"Withdrew {value}. New balance: {self.__amount}")

    # ---- read-only access (getters) ----
    @property
    def name(self):
        return self.__name

    @property
    def balance(self):
        return self.__amount

    def __str__(self):
        return f"{self.__name} (ID: {self.__id}) - Balance: {self.__amount}"


x = Ground("Kennady", 5879521, 50000, 12879)

x.display()
print("-" * 30)

x.deposit(5000)
x.withdraw(20000)
x.withdraw(100000)      # Insufficient balance

print("-" * 30)
print(x)                # uses __str__
print(x.name)           # read via property
print(x.balance)

# x.__amount            -> AttributeError (private)
# x.balance = 1         -> AttributeError (no setter, read-only)
print(x._Ground__amount)  # works via name mangling, but you shouldn't do this
