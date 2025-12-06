with open("1/input.txt") as f:
    lines = f.read().splitlines()

dial = 50
count = 0
for rotation in lines:
    direction: str = rotation[0]
    amount = int(rotation[1:])
    dial = (dial + amount) % 100 if direction == "R" else (dial - amount) % 100
    if dial == 0:
        count += 1

print(count)

print("wassup")
