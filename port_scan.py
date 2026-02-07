import random

for _ in range(10):
    port = random.randint(20, 1024)
    print(f"[ATTACK] Scanning port {port}")
