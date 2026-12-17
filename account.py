
from datetime import datetime


class BankAccount:
    bank_name = "Nukus Bank"
    account_count = 0

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance
        self.__account_number = self.generate_account_number()
        self.__transactions = []

        BankAccount.account_count += 1

        self.__add_transaction(
            "Account opened",
            balance
        )

    # Unique hisob raqami yaratish
    @classmethod
    def generate_account_number(cls):
        return f"1000{cls.account_count + 1:06d}"

    # Pul miqdorini tekshirish
    @staticmethod
    def is_valid_amount(amount):
        return isinstance(amount, (int, float)) and not isinstance(amount, bool) and 0 < amount < float("inf")

    # Tranzaksiya qo'shish
    def __add_transaction(self, transaction_type, amount):
        transaction = {
            "type": transaction_type,
            "amount": amount,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        self.__transactions.append(transaction)

    # Balansni olish
    def get_balance(self):
        return self.__balance

    # Hisob raqamini olish
    def get_account_number(self):
        return self.__account_number

    # Pul qo'shish
    def deposit(self, amount):
        if not self.is_valid_amount(amount):
            print("Xatolik: noto'g'ri summa!")
            return False

        self.__balance += amount

        self.__add_transaction("Deposit", amount)

        print(f"{amount:,.2f} so'm hisobga qo'shildi.")
        return True

    # Pul yechish
    def withdraw(self, amount):
        if not self.is_valid_amount(amount):
            print("Xatolik: noto'g'ri summa!")
            return False

        if amount > self.__balance:
            print("Xatolik: mablag' yetarli emas!")
            return False

        self.__balance -= amount

        self.__add_transaction("Withdraw", amount)

        print(f"{amount:,.2f} so'm hisobdan yechildi.")
        return True

    # Pul o'tkazish
    def transfer(self, receiver, amount):
        if not isinstance(receiver, BankAccount):
            print("Qabul qiluvchi hisob noto'g'ri!")
            return False

        if receiver is self:
            print("O'z hisobingizga pul o'tkaza olmaysiz!")
            return False

        if not self.is_valid_amount(amount):
            print("Noto'g'ri summa!")
            return False

        if amount > self.__balance:
            print("Mablag' yetarli emas!")
            return False

        self.__balance -= amount
        receiver.__balance += amount

        self.__add_transaction("Transfer sent", amount)
        receiver.__add_transaction("Transfer received", amount)

        print("Pul muvaffaqiyatli o'tkazildi!")
        return True

    # Tranzaksiyalar tarixini ko'rish
    def show_transactions(self):
        if not self.__transactions:
            print("Tranzaksiyalar mavjud emas.")
            return

        for transaction in self.__transactions:
            print(
                f"{transaction['date']} | "
                f"{transaction['type']} | "
                f"{transaction['amount']:,.2f} so'm"
            )

    # Tranzaksiyalar soni
    def __len__(self):
        return len(self.__transactions)

    # Foydalanuvchiga ko'rinadigan ma'lumot
    def __str__(self):
        return (
            f"Egasi: {self.owner}\n"
            f"Hisob raqami: {self.__account_number}\n"
            f"Balans: {self.__balance:,.2f} so'm"
        )

    # Dasturchiga ko'rinadigan ma'lumot
    def __repr__(self):
        return (
            f"BankAccount(owner={self.owner!r}, "
            f"account_number={self.__account_number!r})"
        )
