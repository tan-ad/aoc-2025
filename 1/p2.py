with open("1/input.txt") as f:
    lines = f.read().splitlines()

dial = 50
count = 0
for rotation in lines:
    direction: str = rotation[0]
    amount: int = int(rotation[1:])

    turns = amount // 100
    count += turns

    last_dial = dial
    if direction == "R":
        dial = (dial + amount) % 100
        if dial < last_dial:
            count += 1
    else:
        dial = (dial - amount) % 100
        if last_dial != 0 and (dial > last_dial or dial == 0):
            count += 1
        

print(count)
