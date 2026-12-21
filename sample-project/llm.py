"""จุดเดียวที่รู้วิธีคุยกับ LLM gateway (OpenAI-compatible API)"""

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # อ่านค่าจากไฟล์ .env (ถ้ามี) เข้า os.environ


def _env(name: str) -> str:
    """คืนค่าตัวแปร environment หรือโยน RuntimeError เป็นภาษาไทยถ้าไม่มี"""
    value = os.getenv(name, "").strip()
    if not value:
        raise RuntimeError(
            f"ไม่พบตัวแปร {name} — คัดลอก .env.example เป็น .env แล้วใส่ค่าจริงก่อนรัน"
        )
    return value


def get_model() -> str:
    return _env("DEEPSEEK_MODEL")


def get_client() -> OpenAI:
    return OpenAI(base_url=_env("DEEPSEEK_BASE_URL"), api_key=_env("DEEPSEEK_API_KEY"))


def chat(messages, json_mode=False, temperature=0):
    """ส่ง messages ไปที่โมเดล แล้วคืนข้อความตอบกลับ"""
    kwargs = {
        "model": _env("DEEPSEEK_MODEL"),
        "messages": messages,
        "temperature": temperature,
    }
    if json_mode:
        kwargs["response_format"] = {"type": "json_object"}

    response = get_client().chat.completions.create(**kwargs)
    return response.choices[0].message.content
