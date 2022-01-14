import random

import matplotlib.pyplot as plt
import numpy as np
import textwrap
from biosim.animals import Herbivore, Carnivore
from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.island import Island

geogr = """\
           WWWWW
           WLLLW
           WLLWW
           WLLLW
           WWWWW"""

geogr_input = textwrap.dedent(geogr)
island = Island(geogr_input)

ini_herbs = [{'loc': (3, 3),
              'pop': [{'species': 'Herbivore',
                       'age': 5,
                       'weight': 20}
                      for _ in range(150)]}]
ini_carns = [{'loc': (3, 3),
              'pop': [{'species': 'Carnivore',
                       'age': 5,
                       'weight': 20}
                      for _ in range(20)]}]

# print(island.find_random_neighbour_cell((3, 3)))

island.set_pop_in_location(ini_herbs)
print(island.get_num_herbivores_in_cell((3, 3)))

island.move_animal((3, 3))
print(island.num_animals_in_cell((3, 3)))
print(island.num_animals_in_cell((3, 4)))
print(island.num_animals_in_cell((4, 3)))
print(island.num_animals_in_cell((3, 2)))
print(island.num_animals_in_cell((2, 3)))

num_years = 10
for year in range(num_years):
    island.annual_cycle()
    print(island.num_animals_in_cell((3, 3)))



#print(island.num_animals_in_cell((10, 10)))
#island.move_animal((10,10))
#print(island.num_animals_in_cell((10, 10)))
