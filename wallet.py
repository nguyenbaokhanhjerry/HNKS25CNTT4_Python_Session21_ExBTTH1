import logging
import os
class InvalidAmountError(Exception):
    """Exception raised when amount is invalid."""
class InsufficientBalanceError(Exception):
    """Exception raised when balance is insufficient."""
class TransactionLogger:
    """Handle logging configuration."""
    @staticmethod
    def setup_logger():
        logging.basicConfig(
            filename="momo_transactions.log",
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )
class Wallet:
    """Represent a MoMo wallet."""
    def __init__(self):
        self.balance = 0
    def deposit(self, amount):
        if amount <= 0:
            logging.error(
                f"InvalidAmountError: Attempted to process {amount} VND."
            )
            raise InvalidAmountError
        self.balance += amount
        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {self.balance}"
        )
    def transfer(self, phone, amount):
        if amount <= 0:
            logging.error(
                f"InvalidAmountError: Attempted to process {amount} VND."
            )
            raise InvalidAmountError
        if amount > self.balance:
            logging.error(
                f"InsufficientBalanceError: Attempted to transfer "
                f"{amount} VND with balance {self.balance} VND."
            )
            raise InsufficientBalanceError
        if amount >= 10_000_000:
            logging.warning(
                f"High value transaction detected: {amount} VND to {phone}"
            )
        self.balance -= amount
        logging.info(
            f"Transfer successful: -{amount} VND to {phone}. "
            f"Current Balance: {self.balance}"
        )
    def get_balance(self):
        logging.info(
            f"Balance checked. Current Balance: {self.balance}"
        )
        return self.balance
def format_money(amount):
    return f"{amount:,}"
def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("=====================================")
def deposit_money(wallet):
    print("\n--- NẠP TIỀN VÀO VÍ ---")
    while True:
        try:
            amount = int(input("Nhập số tiền cần nạp: "))
            wallet.deposit(amount)
            print(f"\nNạp tiền thành công: +{format_money(amount)} VND")
            print(
                f"Số dư hiện tại: "
                f"{format_money(wallet.balance)} VND"
            )
            break
        except ValueError:
            logging.error(
                "ValueError: Invalid numeric input for deposit."
            )
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
        except InvalidAmountError:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            break
def transfer_money(wallet):
    print("\n--- CHUYỂN TIỀN ---")
    phone = input("Nhập số điện thoại người nhận: ").strip()
    if not (phone.isdigit() and len(phone) == 10):
        print("Lỗi: Số điện thoại phải gồm đúng 10 chữ số.")
        return
    try:
        amount = int(input("Nhập số tiền cần chuyển: "))
        wallet.transfer(phone, amount)
        print(f"\nChuyển tiền thành công tới {phone}.")
        print(f"Số tiền đã chuyển: {format_money(amount)} VND")
        print(
            f"Số dư còn lại: "
            f"{format_money(wallet.balance)} VND"
        )
    except ValueError:
        logging.error(
            "ValueError: Invalid numeric input for transfer."
        )
        print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
    except InvalidAmountError:
        print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
    except InsufficientBalanceError:
        print("Giao dịch thất bại: Số dư của bạn không đủ.")
        print(
            f"Số dư hiện tại: "
            f"{format_money(wallet.balance)} VND"
        )
def read_logs():
    print("\n--- 5 SỰ KIỆN GẦN NHẤT ---")
    if not os.path.exists("momo_transactions.log"):
        print("Chưa có lịch sử giao dịch nào.")
        return
    with open(
        "momo_transactions.log",
        "r",
        encoding="utf-8"
    ) as file:
        logs = file.readlines()
    for index, log in enumerate(logs[-5:], start=1):
        print(f"{index}. {log.strip()}")
def show_balance(wallet):
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(
        f"Số dư hiện tại: "
        f"{format_money(wallet.get_balance())} VND"
    )
def main():
    TransactionLogger.setup_logger()
    wallet = Wallet()
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ")
        match choice:
            case "1":
                deposit_money(wallet)
            case "2":
                transfer_money(wallet)
            case "3":
                read_logs()
            case "4":
                show_balance(wallet)
            case "5":
                print("Cảm ơn bạn đã sử dụng dịch vụ.")
                logging.info("System shutdown")
                break
            case _:
                print("Lựa chọn không hợp lệ.")
if __name__ == "__main__":
    main()
