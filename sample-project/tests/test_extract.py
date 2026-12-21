import pytest

from orderbot.extract import build_messages, load_catalog, parse_json


def test_parse_json_plain():
    text = '{"items": [], "province": null, "paid_claimed": false, "needs_human": false}'
    assert parse_json(text) == {
        "items": [],
        "province": None,
        "paid_claimed": False,
        "needs_human": False,
    }


def test_parse_json_strips_json_fence():
    text = '```json\n{"items": [{"sku": "TS-001", "qty": 1, "size": "M"}]}\n```'
    data = parse_json(text)
    assert data["items"] == [{"sku": "TS-001", "qty": 1, "size": "M"}]


def test_parse_json_garbage_raises():
    with pytest.raises(ValueError):
        parse_json("ขอโทษค่ะ ไม่เข้าใจคำถาม")
    with pytest.raises(ValueError):
        parse_json('{"items": [')


def test_build_messages_puts_catalog_in_system_prompt():
    catalog = [{"sku": "TS-001", "name": "เสื้อยืดทดสอบ", "price": 250, "sizes": ["M"]}]
    messages = build_messages("อยากสั่งเสื้อยืด 1 ตัวค่ะ", catalog)

    assert messages[0]["role"] == "system"
    assert "TS-001" in messages[0]["content"]
    assert "เสื้อยืดทดสอบ" in messages[0]["content"]
    assert messages[1] == {"role": "user", "content": "อยากสั่งเสื้อยืด 1 ตัวค่ะ"}


def test_catalog_file_has_all_skus():
    catalog = load_catalog()
    skus = [product["sku"] for product in catalog]
    assert len(catalog) == 8
    assert "TS-001" in skus
    assert len(set(skus)) == len(skus)

