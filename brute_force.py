import random
import time

passwords = ["123456", "admin", "password", "qwerty"]
real_password = "Secure@123"

for i in range(5):
    guess = random.choice(passwords)
    print(f"[ATTACK] Trying password: {guess}")
    time.sleep(1)
