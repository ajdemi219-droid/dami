print(1,2,3,4,5,6,7)

# class BankCard:
#     def __init__(self, balance, pin):
#         self.__balance = balance
#         self.__pin = pin
#         @property
#         def get_balance(self, entered_pin):
#             if entered_pin == self.__pin:
#                 return self.__balance
#             else:
#                 print('PIN-код туура эмес!')
#                 return None

#         @balance.setter
#         def set_balance(self, new_balance):
#             if self.__balance < new_balance:
#                 print('Баланс терс сан боло албайт!')
#             else:
#                 print('Баланс жаныланды!')

# bankCard = BankCard(50000, 1234)
# print(f'Баланс {bankCard.__balance}: ПИН код {bankCard.__pin}')