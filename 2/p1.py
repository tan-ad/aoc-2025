with open("2/input.txt") as f:
    content = f.read().strip()

# assumption: start and end are within 2 orders of magnitude (differ by 1 digit)
pairs = []
for pair in content.split(","):
    start, end = pair.split("-")
    pairs.append((int(start), int(end)))


