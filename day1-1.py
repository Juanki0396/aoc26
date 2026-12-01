import sys

path=None
if len(sys.argv) >=2:
    for arg in sys.argv[1:]:
        if "-r" != arg:
            path = arg
            break
counter = {}

def add_to_counter(c: dict[int,int], value: int) -> None:
    c[value] = c.setdefault(value,0) + 1

if path is None:
    print("Reading from stdin")
    for line in sys.stdin:
        add_to_counter(counter,int(line))
else:
    print(f"Reading from file: {path}")
    with open(path, "r") as file:
        for line in file:
            add_to_counter(counter,int(line))

most_common = sorted(counter.items(), key=lambda x: x[1], reverse="-r" in sys.argv)[:3]

print(f"Most common IDs are: {most_common}")

result = 1
for id,_ in most_common[:3]:
    result *= id

print(f"The 3 highest IDs multiply is {result}")
