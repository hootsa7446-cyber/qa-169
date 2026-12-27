from parking import (
    parking_fee,
    is_valid_code,
    member_discount
)


def test_free_hours_169():
    assert parking_fee(0) == 0
    assert parking_fee(1) == 0
    assert parking_fee(2) == 0


def test_paid_hours_169():
    assert parking_fee(3) == 9
    assert parking_fee(4) == 18


def test_daily_cap_169():
    assert parking_fee(10) == 20
    assert parking_fee(20) == 20


def test_valid_code_169():
    assert is_valid_code("123456789") is True


def test_short_code_169():
    assert is_valid_code("12345678") is False


def test_long_code_169():
    assert is_valid_code("12345678901234") is False


def test_hash_code_169():
    assert is_valid_code("1234#6789") is False


def test_member_discount_169():
    assert member_discount(100, 10) == 90
    assert member_discount(200, 20) == 160
    assert member_discount(50, 0) == 50