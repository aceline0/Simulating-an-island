import random

import matplotlib.pyplot as plt
import numpy as np
import textwrap
from biosim.animals import Herbivore, Carnivore
from biosim.landscape import Lowland, Highland, Desert, Water

geogr = """\
               WWWWWWWWWWWWWWWWWWWWW
               WWWWWWWWHWWWWLLLLLLLW
               WHHHHHLLLLWWLLLLLLLWW
               WHHHHHHHHHWWLLLLLLWWW
               WHHHHHLLLLLLLLLLLLWWW
               WHHHHHLLLDDLLLHLLLWWW
               WHHLLLLLDDDLLLHHHHWWW
               WWHHHHLLLDDLLLHWWWWWW
               WHHHLLLLLDDLLLLLLLWWW
               WHHHHLLLLDDLLLLWWWWWW
               WWHHHHLLLLLLLLWWWWWWW
               WWWHHHHLLLLLLLWWWWWWW
               WWWWWWWWWWWWWWWWWWWWW"""

geogr = textwrap.dedent(geogr)
#print(geogr)

lines = geogr.splitlines()
#print(lines)

island_geography = {}

for i in range(len(lines)):
    for j in range(len(lines[i])):
        island_geography[(i + 1, j + 1)] = [character for character in lines[i]][j]

print(island_geography)


x = list(island_geography.keys())[0][0]
y = list(island_geography.keys())[0][1]

print(x, y)
# cell_position is the key (containing a tuple) in the data structure (dict) for representing cells that forms the island

neighbour_cells = [(y + 1, x), (y - 1, x),
                   (y, x + 1), (y, - 1)]

random_neighbour_cell = random.choice(neighbour_cells)
print(random_neighbour_cell)