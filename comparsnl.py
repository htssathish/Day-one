class Ground:
	def __init__(self,Name,Account_Number,Amount,ID):
		self.__Name=Name
		self.__Account_Number=Account_Number
		self.__Amount=Amount
		self.__ID=ID
	def __displayName(self):
		print("Account Holder Name is",self.__Name)
	def __displayAccount_Number(self):
		print("Account_Number is",self.__Account_Number)
	def __Amount(self):
		print("Amount is",self.__Amount)
	def __displayID(self):
		print("Account Holder ID is",self.__ID)
	def display(self):
		print(self.__Name)
		print(self.__Account_Number)
		print(self.__Amount)
		print(self.__ID)
x=Ground("Kennady",5879521,50000,12879)
x.display()
