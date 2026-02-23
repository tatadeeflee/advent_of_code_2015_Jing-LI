#part 1
with open('/Users/lijing/Desktop/advent_of_code_2015/input/day_03.txt', 'r') as f:
    directions = f.read().strip()

x = 0
y = 0
visited = set()
visited.add((x, y))

for char in directions:
    if char == '^':
        y += 1
    elif char == 'v':
        y -= 1
    elif char == '>':
        x += 1
    elif char == '<':
        x -= 1
    visited.add((x, y))
print(len(visited))

#part 2
with open('/Users/lijing/Desktop/advent_of_code_2015/input/day_03.txt', 'r') as f:
    directions = f.read().strip()

santa_x = 0
santa_y = 0
robo_x = 0
robo_y = 0
visited = set()
visited.add((0, 0))

step = 1
for char in directions:
    if step == 1:
        if char == '^':
            santa_y += 1
        elif char == 'v':
            santa_y -= 1
        elif char == '>':
            santa_x += 1
        elif char == '<':
            santa_x -= 1
        visited.add((santa_x, santa_y))
        step = 2
    else:
        if char == '^':
            robo_y += 1
        elif char == 'v':
            robo_y -= 1
        elif char == '>':
            robo_x += 1
        elif char == '<':
            robo_x -= 1
        visited.add((robo_x, robo_y))
        step = 1
print(len(visited))