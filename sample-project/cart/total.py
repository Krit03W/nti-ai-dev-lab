"""คำนวณยอดตะกร้าสินค้า (ราคาเป็นเงินบาท)"""


def subtotal(items):
    """ผลรวมของ price * qty ทุกแถวในตะกร้า

    items = [{"sku": "TS-001", "price": 250, "qty": 2}, ...]
    """
    return sum(item["price"] * item["qty"] for item in items)


def apply_discounts(amount, discounts):
    """ใช้ส่วนลดทีละรายการตามลำดับในลิสต์ แล้วคืนยอดเงินใหม่

    discounts = [{"type": "percent", "value": 10}, {"type": "fixed", "value": 50}]
    """
    base = amount
    for discount in discounts:
        kind = discount["type"]
        value = discount["value"]
        if kind == "percent":
            amount = amount - base * value / 100
        elif kind == "fixed":
            amount = amount - value
        else:
            raise ValueError(f"ไม่รู้จักชนิดส่วนลด: {kind}")
    return amount


def total(items, discounts, shipping=0):
    """ยอดสุทธิ: ผลรวมสินค้า → หักส่วนลด → บวกค่าส่ง"""
    amount = subtotal(items)
    amount = apply_discounts(amount, discounts)
    return amount + shipping
