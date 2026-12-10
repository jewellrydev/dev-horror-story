import os

ENTRY = "On Friday at 11:58 at night, Maya hit deploy, the users table vanished with no backup from March, and her manager was still on the phone with the CTO explaining why ten million users were locked out."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
