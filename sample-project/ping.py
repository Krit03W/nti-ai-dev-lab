"""ทดสอบว่าเรียกโมเดลได้จริง: python3 ping.py"""

import time

import llm

MESSAGES = [{"role": "user", "content": "ตอบคำว่า pong คำเดียว"}]


def main() -> None:
    model = llm.get_model()
    started = time.perf_counter()
    reply = llm.chat(MESSAGES)
    elapsed = time.perf_counter() - started

    print(f"model  : {model}")
    print(f"reply  : {reply}")
    print(f"latency: {elapsed:.2f} วินาที")


if __name__ == "__main__":
    main()
