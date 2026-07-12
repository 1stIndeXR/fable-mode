from discount import apply_discount


def test_no_discount_below_threshold():
    assert apply_discount(99.99) == 99.99


def test_discount_at_threshold():
    # 15% member discount
    assert apply_discount(100.00) == 85.00


def test_discount_above_threshold():
    assert apply_discount(200.00) == 170.00
