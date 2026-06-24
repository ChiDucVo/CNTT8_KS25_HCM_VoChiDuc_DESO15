# def check_number_input(message):
#     while True:
#         try:
#             number = float(input(message))
#             if number <= 0:
#                 print("Số tiền phải lớn hơn 0:")
#                 return
#         except ValueError:
#             print("Vui lòng nhập đúng định dạng số")




class BankAccount():
    def __init__(self, id, owner_name, bank_name, initial_balance, deposit_amount, withdraw_amount, transantion_fee):
        self.id = id
        self.owner_name = owner_name
        self.bank_name = bank_name
        self.initial_balance = initial_balance #So du ban dau
        self.deposit_amount = deposit_amount #So tien nap
        self.withdraw_amount = withdraw_amount #SO tien rut
        self.transantion_fee = transantion_fee #phi giao dich

        self.final_balance = 0
        self.balance_type = ""
    

    def caculate_final_balance(self):
        self.final_balance = self.initial_balance + self.deposit_amount - self.withdraw_amount - self.transantion_fee

    def classify_balance(self):
        if self.final_balance < 0:
            self.blance_type = "Âm"
        elif 0 <= self.final_balance < 5000000:
            self.blance_type = "Thấp"
        elif 5000000 <= self.final_balance < 50000000:
            self.blance_type = "Trung bình"
        else:
            self.blance_type = "Cao"
            
        


class BankAccountManager():
    def __init__(self):
        self.account = []
        
    # def input_account_id_index(messsage):
    #     while True:
    #         for 
                
    
    def add_acount(self):
        owner_id = input("Nhập mã tài khoản: ")
        owner_name = input("Nhập tên chủ tài khoản: ")
        bank_name = input("Nhập tên ngân hàng: ")
        initial_balance = float(input("Nhập số dư ban đầu: "))
        deposit_amount = float(input("Nhập số tiền nạp: "))
        withdraw_amount = float(input("Nhập số tiền rút: "))
        transantion_fee = float(input("Nhập phí giao dịch: "))

        
        new_account = BankAccount(id, owner_name, bank_name, initial_balance, deposit_amount, withdraw_amount, transantion_fee)
        new_account.caculate_final_balance()
        new_account.classify_balance()

        self.account.append(new_account)
        print("Đã thêm thành công!")

    def show_all(self):
        header = (
            f"{'Mã tài khoản':<15} | "
            f"{'Tên chủ tài khoản':<20} | "
            f"{'Tên ngân hàng':<15} | "
            f"{'Số dư ban đầu':<10} | "
            f"{'Số tiền nạp':<10} | "
            f"{'Số tiền rút':<10} | "
            f"{'Phí giao dịch':<7} | "
            f"{'Số dư cuối kỳ':<10} | "
            f"{'Phân loại số dư':<10} | "
        )
        footer = "_" * len(header)
        print(header)
        print(footer)

        for acounts in self.account:
            print(
                f"{acounts.id:<15} | "
                f"{acounts.owner_name:<20} | "
                f"{acounts.bank_name:<20} | "
                f"{acounts.initial_balance:<15} | "
                f"{acounts.deposit_amount:<10.2f} | "
                f"{acounts.withdraw_amount:<10.2f} | "
                f"{acounts.withdraw_amount:<7.2f} | "
                f"{acounts.final_balance:<10.2f} | "
                f"{acounts.balance_type:<10.2f} | "
                )


    def update_account(self):
        pass

    def delete_account(self):
        pass
    
    def search_account(self):
        pass









def display_menu():
    header = "============ MENU ============"
    footer = "=" * len(header)
    print(header)
    print("""1. Hiển thị danh sách tài khoản
2. Thêm tài khoản mới
3. Cập nhật tài khoản
4. Xóa tài khoản
5. Tìm kiếm tài khoản
6. Thoát""")
    print(footer)

bankaccountmanager = BankAccountManager()


while True:
    display_menu()
    user_choice = input("Nhập lựa chọn của bạn: ")
    match user_choice:
        case "1":
            bankaccountmanager.show_all()
            continue
        case "2":
            bankaccountmanager.add_acount()
            continue
        case "3":
            pass
            continue
        case "4":
            pass
            continue
        case "5":
            pass
            continue
        case "6":
            print("Đã thoát chương trình....")
            break
        case _:
            print("Nhập không hợp lệ. Vui lòng nhập lại")
            continue
