import random

import matplotlib.pyplot as plt
import numpy as np
import textwrap
from biosim.animals import Herbivore, Carnivore
from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.island import Island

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

geogr_input = textwrap.dedent(geogr)
island = Island(geogr_input)

ini_herbs = [{'loc': (2, 14),
              'pop': [{'species': 'Herbivore',
                       'age': 5,
                       'weight': 20}
                      for _ in range(150)]}]

print(island.find_random_neighbour_cell((10, 10)))

island.set_pop_in_location(ini_herbs)
print(island.num_animals_in_cell((2, 14)))
island.move_animal((2, 14))
print(island.num_animals_in_cell((2, 14)))

#print(island.num_animals_in_cell((10, 10)))
#island.move_animal((10,10))
#print(island.num_animals_in_cell((10, 10)))
