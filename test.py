import pytest
from wallet import (
    Wallet,
    InvalidAmountError,
    InsufficientBalanceError
)
def test_deposit_success():
    wallet = Wallet()
    wallet.deposit(100000)
    assert wallet.balance == 100000
def test_transfer_insufficient_balance():
    wallet = Wallet()
    with pytest.raises(InsufficientBalanceError):
        wallet.transfer("0987654321", 50000)
def test_invalid_amount():
    wallet = Wallet()
    with pytest.raises(InvalidAmountError):
        wallet.deposit(-1000)