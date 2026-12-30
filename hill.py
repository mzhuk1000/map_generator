import random
import os
import math

width = os.get_terminal_size().columns
rows = 200

total_heights = [[0] * width for y in range(rows)]

H = 100 #max height
ocean = 60



def height(square, heights):
    x, y = square
    return heights[y][x]

def set_height(square, h, heights):
    x, y = square
    heights[y][x] = h

def neighbours(square):
    x, y = square
    n = [((x + 1) % width, y),((x - 1) % width, y)] 
    if y > 0:
        n.append((x, y - 1))
    if y < rows - 1:
        n.append((x, y + 1))
    return n

def hill(min,max):
    heights = [[0] * width for y in range(rows)]
    rsquare = (random.randrange(width), random.randrange(rows)) 
    set_height(rsquare, random.uniform(min, max), heights)
    sthh = [] #stands for squares that have height
    sthh.append(rsquare)
    while sthh:
        current = sthh.pop(random.randrange(len(sthh)))
        for square in neighbours(current):
            if height(square, heights) == 0:
                set_height(square, height(current, heights) ** 0.95 * random.uniform(0.9, 1.1), heights)
                if height(square, heights) > 1:
                    sthh.append(square)
    for y in range(rows):
        for x in range(width):
            total_heights[y][x] += heights[y][x]

def cap():
    for y in range(rows):
        for x in range(width):
            h = total_heights[y][x]
            total_heights[y][x] =  H * math.tanh(h / H)
    return total_heights

def smooth():
    smooth_heights = [[0] * width for y in range(rows)]
    for y in range(rows):
        for x in range(width):
            h = [height(s, total_heights) for s in neighbours((x, y))]
            h.append(total_heights[y][x])
            n = sum(h) / len(h)
            smooth_heights[y][x] = n
    total_heights[:] = smooth_heights

LEVELS = [
    (-20, (20, 40, 90)),     # deep sea
    (0, (40, 90, 160)),    # shallow sea
    (3, (220, 200, 140)),  # beach
    (30, (110, 170, 80)),   # grass
    (55, (40, 110, 50)),    # forest
    (75, (140, 110, 80)),   # hills
    (90, (150, 150, 150)),  # rock
]
SNOW = (245, 245, 245)

def colour(h):
    d = (h - sea_level) / (top - sea_level) * 100
    for limit, rgb in LEVELS:
        if d < limit:
            return rgb
    return SNOW


def draw():
    for y in range(0, rows, 2):
        line = ""
        for x in range(width):
            r, g, b = colour(total_heights[y][x])
            r2, g2, b2 = colour(total_heights[y + 1][x])
            line += f"\033[38;2;{r};{g};{b}m\033[48;2;{r2};{g2};{b2}m▀"
        print(line + "\033[0m")


for i in range(2):
    hill(60, 80)
for i in range(30):
    hill(10, 30)
cap()
smooth()
smooth()
all_heights = sorted(h for row in total_heights for h in row)
sea_level = all_heights[len(all_heights) * ocean // 100]
top = all_heights[-1]
draw()

