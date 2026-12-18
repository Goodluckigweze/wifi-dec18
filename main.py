import os

ENTRY = "I die at 9:03pm nightly: 38 devices scream my name, none asks how I am, so Grandma's tablet reconnects first. She says thanks."
CAP = 280

assert ENTRY.isascii() and 1 <= len(ENTRY.encode()) <= CAP
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii") as f:
    f.write(ENTRY)
print(len(ENTRY.encode()))
