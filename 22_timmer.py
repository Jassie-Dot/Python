import time

stopper = int(input("Enter the time in seconds: "))

for x in reversed(range(0, stopper)):
    seconds = x % 6
    minutes = int(x / 60) % 60
    hours = int(x / 3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)
print("Time's up...")
