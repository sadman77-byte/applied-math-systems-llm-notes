# Exponential Backoff: 1, 2, 4, 8 sec
for attempt in range(4):
    wait = 2 ** attempt
    print(f"Attempt {attempt+1}: Wait {wait} sec")
