atm_vault_balance = 50000000
user_account_balance = 10000000


def display_balances():
    """
    Hiển thị số dư tài khoản và số tiền mặt trong ATM.

    Parameters:
        None

    Returns:
        None
    """
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money(amount):
    """
    Nạp tiền vào tài khoản và ATM.

    Parameters:
        amount (int): Số tiền cần nạp.

    Returns:
        bool: True nếu nạp thành công.
    """
    global user_account_balance
    global atm_vault_balance

    user_account_balance += amount
    atm_vault_balance += amount

    return True


def check_withdrawal_rules(amount):
    """
    Kiểm tra các điều kiện rút tiền.

    Parameters:
        amount (int): Số tiền khách muốn rút.

    Returns:
        tuple:
            ("INVALID_AMOUNT", 0) nếu số tiền không hợp lệ.
            ("INVALID_MULTIPLE", 0) nếu không phải bội số 50.000.
            ("INSUFFICIENT_FUNDS", total_deduction) nếu tài khoản không đủ tiền.
            ("ATM_OUT_OF_CASH", total_deduction) nếu ATM không đủ tiền mặt.
            ("OK", total_deduction) nếu hợp lệ.
    """
    fee = 1100
    total_deduction = amount + fee

    if amount <= 0:
        return "INVALID_AMOUNT", 0

    if amount % 50000 != 0:
        return "INVALID_MULTIPLE", 0

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS", total_deduction

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH", total_deduction

    return "OK", total_deduction


def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Thực hiện giao dịch rút tiền.

    Parameters:
        total_deduction (int): Tổng số tiền bị trừ khỏi tài khoản.
        amount_to_dispense (int): Số tiền ATM trả cho khách.

    Returns:
        None
    """
    global user_account_balance
    global atm_vault_balance

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense

    fee = total_deduction - amount_to_dispense

    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: {fee:,} VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")


def main():
    """
    Chương trình ATM chính.

    Parameters:
        None

    Returns:
        None
    """
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")

        choice = input("Vui lòng chọn giao dịch (1-4): ")

        match choice:
            case "1":
                display_balances()

            case "2":
                print("\n--- NẠP TIỀN ---")
                amount = int(input("Nhập số tiền muốn nạp: "))

                if amount <= 0:
                    print("Số tiền không hợp lệ")
                else:
                    if deposit_money(amount):
                        print(
                            f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND."
                        )

            case "3":
                print("\n--- RÚT TIỀN ---")
                amount = int(input("Nhập số tiền cần rút: "))

                status, total_deduction = check_withdrawal_rules(amount)

                match status:
                    case "INVALID_AMOUNT":
                        print("Số tiền không hợp lệ")

                    case "INVALID_MULTIPLE":
                        print("Số tiền rút phải là bội số của 50,000")

                    case "INSUFFICIENT_FUNDS":
                        print("Giao dịch thất bại: Tài khoản không đủ số dư.")

                    case "ATM_OUT_OF_CASH":
                        print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")

                    case "OK":
                        execute_withdrawal(total_deduction, amount)

            case "4":
                print("Cảm ơn quý khách đã sử dụng dịch vụ!")
                break

            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")


main()