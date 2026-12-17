
from account import BankAccount


class Bank:
    def __init__(self, name):
        self.name = name
        self.__accounts = {}

    # Yangi hisob yaratish
    def create_account(self, owner, balance=0):
        if not isinstance(owner, str) or not owner.strip():
            print("Ism noto'g'ri!")
            return None

        if not BankAccount.is_valid_amount(balance) and balance != 0:
            print("Boshlang'ich balans noto'g'ri!")
            return None

        account = BankAccount(owner, balance)

        account_number = account.get_account_number()

        self.__accounts[account_number] = account

        print("\nHisob muvaffaqiyatli yaratildi!")
        print(account)

        return account

    # Hisobni qidirish
    def find_account(self, account_number):
        return self.__accounts.get(account_number)

    # Barcha hisoblarni ko'rish
    def show_accounts(self):
        if not self.__accounts:
            print("Bankda hisoblar mavjud emas!")
            return

        for account in self.__accounts.values():
            print("-" * 35)
            print(account)

    # Pul o'tkazish
    def transfer_money(self, sender_number, receiver_number, amount):
        sender = self.find_account(sender_number)
        receiver = self.find_account(receiver_number)

        if sender is None:
            print("Jo'natuvchi hisob topilmadi!")
            return False

        if receiver is None:
            print("Qabul qiluvchi hisob topilmadi!")
            return False

        return sender.transfer(receiver, amount)

    # Hisobni yopish
    def close_account(self, account_number):
        account = self.find_account(account_number)

        if account is None:
            print("Hisob topilmadi!")
            return False

        if account.get_balance() != 0:
            print("Hisobni yopish uchun balans 0 bo'lishi kerak!")
            return False

        del self.__accounts[account_number]

        print("Hisob muvaffaqiyatli yopildi!")
        return True

    # Hisoblar soni
    def __len__(self):
        return len(self.__accounts)

    # Bank nomini o'zgartirish
    @classmethod
    def change_bank_name(cls, account_name):
        BankAccount.bank_name = account_name
