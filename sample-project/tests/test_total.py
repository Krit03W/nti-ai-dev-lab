from cart.total import apply_discounts, subtotal, total


def test_subtotal_sums_price_times_qty():
    items = [
        {"sku": "TS-001", "price": 250, "qty": 2},
        {"sku": "HW-001", "price": 180, "qty": 1},
    ]
    assert subtotal(items) == 680


def test_single_percent_discount():
    assert apply_discounts(1000, [{"type": "percent", "value": 10}]) == 900


def test_single_fixed_discount():
    assert apply_discounts(1000, [{"type": "fixed", "value": 50}]) == 950


def test_shipping_is_added_after_discounts():
    items = [{"sku": "TS-001", "price": 200, "qty": 1}]
    discounts = [{"type": "percent", "value": 10}]
    assert total(items, discounts, shipping=40) == 220


def test_stacked_discounts_never_negative():
    # 1000 → ลด 60% เหลือ 400 → ลด 50% ของ 400 (= 200) เหลือ 200
    items = [{"sku": "TS-001", "price": 1000, "qty": 1}]
    stacked = [
        {"type": "percent", "value": 60},
        {"type": "percent", "value": 50},
    ]
    assert total(items, stacked) == 200.0

    # ส่วนลดแบบคงที่ที่มากกว่ายอดสินค้า ต้องไม่ทำให้ยอดติดลบ
    assert total(items, [{"type": "fixed", "value": 2000}]) == 0
