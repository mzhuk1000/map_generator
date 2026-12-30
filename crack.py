import random 
import os

width = os.get_terminal_size().columns
rows = 200

egg = [[0] * width for y in range(rows)]

#what is a neighbour?
def sosedy(square):
    x, y = square
    n = [((x + 1) % width, y),((x - 1) % width, y)] 
    if y > 0:
        n.append((x, y - 1))
    if y < rows - 1:
        n.append((x, y + 1))
    return n

#giving numbers
def give(square, n):
    x, y = square
    egg[y][x] = n

#what is a number?
def num(square):
    x, y = square
    return egg[y][x]

#making crack
def crack():
    list = []
    for i in range(8):
        rando = (random.randrange(width), random.randrange(rows))  
        give(rando, i+1)
        list.append(rando)
    while list: 
        the_chosen = list.pop(random.randrange(len(list)))
        sdesoy = sosedy(the_chosen) 
        random.shuffle(sdesoy)
        for sosed in sdesoy:
            if num(sosed) == 0:
               give(sosed, num(the_chosen))
               list.append(sosed)



crack()
for row in egg:
    print("".join(str(n) for n in row))


#needs fixing, they go upwards almost always, sometimes very boring and one time got one num everywhere
