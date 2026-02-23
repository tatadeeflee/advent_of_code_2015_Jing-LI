#part 1
def read_input():
    file_path = '/Users/lijing/Desktop/advent_of_code_2015/input/day_01.txt'
    with open(file_path, 'r') as puzzle:
        return puzzle.read().strip()
instructions = read_input()

floor = 0
for char in instructions:
    if char == '(':
        floor += 1
    elif char == ')':
        floor -= 1
print("Part 1:", floor)

#part 2
def read_input():
    file_path = '/Users/lijing/Desktop/advent_of_code_2015/input/day_01.txt'
    with open(file_path, 'r') as puzzle:
        return puzzle.read().strip()
instructions = read_input()

floor = 0
for i, char in enumerate(instructions, start=1):
    if char == '(':
        floor += 1
    elif char == ')':
        floor -= 1

    if floor == -1:
        print("Part 2:", i)
        break

#dont know why there's a "*新" appeared