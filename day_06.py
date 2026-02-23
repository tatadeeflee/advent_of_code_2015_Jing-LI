#part 1
lights = []
for i in range(1000):
    row = []
    for j in range(1000):
        row.append(0)
    lights.append(row)

file = open('/Users/lijing/Desktop/advent_of_code_2015/input/day_06.txt', 'r')
lines = file.readlines()

for i in range(len(lines)):
    line = lines[i].strip()
    parts = line.split(' ')

    if parts[0] == 'turn':
        if parts[1] == 'on':
            start = parts[2].split(',')
            x1 = int(start[0])
            y1 = int(start[1])
            end = parts[4].split(',')
            x2 = int(end[0])
            y2 = int(end[1])
            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    lights[x][y] = 1

        else:
            start = parts[2].split(',')
            x1 = int(start[0])
            y1 = int(start[1])
            end = parts[4].split(',')
            x2 = int(end[0])
            y2 = int(end[1])
            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    lights[x][y] = 0

    else:
        start = parts[1].split(',')
        x1 = int(start[0])
        y1 = int(start[1])
        end = parts[3].split(',')
        x2 = int(end[0])
        y2 = int(end[1])
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                if lights[x][y] == 1:
                    lights[x][y] = 0
                else:
                    lights[x][y] = 1

result = 0
for i in range(1000):
    for j in range(1000):
        if lights[i][j] == 1:
            result = result + 1
print(result)

#part 2
lights = []
for i in range(1000):
    row = []
    for j in range(1000):
        row.append(0)
    lights.append(row)

file = open('/Users/lijing/Desktop/advent_of_code_2015/input/day_06.txt', 'r')
lines = file.readlines()

for i in range(len(lines)):
    line = lines[i].strip()
    parts = line.split(' ')

    if parts[0] == 'turn':
        if parts[1] == 'on':
            start = parts[2].split(',')
            x1 = int(start[0])
            y1 = int(start[1])
            end = parts[4].split(',')
            x2 = int(end[0])
            y2 = int(end[1])
            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    lights[x][y] = lights[x][y] + 1

        else:
            start = parts[2].split(',')
            x1 = int(start[0])
            y1 = int(start[1])
            end = parts[4].split(',')
            x2 = int(end[0])
            y2 = int(end[1])
            for x in range(x1, x2 + 1):
                for y in range(y1, y2 + 1):
                    if lights[x][y] > 0: #AI was used here to remind me to check the min value for turn off
                        lights[x][y] = lights[x][y] - 1
                    else:
                        lights[x][y] = 0
    else:
        start = parts[1].split(',')
        x1 = int(start[0])
        y1 = int(start[1])
        end = parts[3].split(',')
        x2 = int(end[0])
        y2 = int(end[1])
        for x in range(x1, x2 + 1):
            for y in range(y1, y2 + 1):
                lights[x][y] = lights[x][y] + 2

total_brightness = 0
for i in range(1000):
    for j in range(1000):
        total_brightness = total_brightness + lights[i][j]
print(total_brightness)