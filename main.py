
from bank import Bank


bank = Bank("Nukus Bank")


def show_menu():
    print("\n" + "=" * 40)
    print("          NUKUS BANK")
    print("=" * 40)

    print("1. Yangi hisob yaratish")
    print("2. Barcha hisoblarni ko'rish")
    print("3. Balansni ko'rish")
    print("4. Hisobga pul qo'shish")
    print("5. Hisobdan pul yechish")
    print("6. Pul o'tkazish")
    print("7. Tranzaksiyalar tarixini ko'rish")
    print("8. Hisobni yopish")
    print("0. Dasturdan chiqish")

    print("=" * 40)


def get_amount():
    try:
        return float(input("Summani kiriting: "))
    except ValueError:
        print("Xatolik: faqat raqam kiriting!")
        return None


while True:

    show_menu()

    choice = input("Tanlang: ").strip()

    # 1. Hisob yaratish
    if choice == "1":

        owner = input("Hisob egasining ismi: ")

        balance = get_amount()

        if balance is not None:
            bank.create_account(owner, balance)

    # 2. Barcha hisoblar
    elif choice == "2":

        bank.show_accounts()

    # 3. Balansni ko'rish
    elif choice == "3":

        number = input("Hisob raqamini kiriting: ")

        account = bank.find_account(number)

        if account:
            print("Balans:", account.get_balance(), "so'm")
        else:
            print("Hisob topilmadi!")

    # 4. Pul qo'shish
    elif choice == "4":

        number = input("Hisob raqami: ")

        account = bank.find_account(number)

        if account:
            amount = get_amount()

            if amount is not None:
                account.deposit(amount)
        else:
            print("Hisob topilmadi!")

    # 5. Pul yechish
    elif choice == "5":

        number = input("Hisob raqami: ")

        account = bank.find_account(number)

        if account:
            amount = get_amount()

            if amount is not None:
                account.withdraw(amount)
        else:
            print("Hisob topilmadi!")

    # 6. Pul o'tkazish
    elif choice == "6":

        sender = input("Jo'natuvchi hisob raqami: ")

        receiver = input("Qabul qiluvchi hisob raqami: ")

        amount = get_amount()

        if amount is not None:
            bank.transfer_money(sender, receiver, amount)

    # 7. Tranzaksiyalar tarixi
    elif choice == "7":

        number = input("Hisob raqami: ")

        account = bank.find_account(number)

        if account:
            account.show_transactions()
        else:
            print("Hisob topilmadi!")

    # 8. Hisobni yopish
    elif choice == "8":

        number = input("Hisob raqami: ")

        bank.close_account(number)

    # 0. Chiqish
    elif choice == "0":

        print("Bank tizimidan chiqdingiz!")
        break

    else:
        print("Noto'g'ri tanlov! Qaytadan urinib ko'ring.")
