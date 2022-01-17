import random
import matplotlib.pyplot as plt
import numpy as np
import textwrap
from biosim.animals import Herbivore, Carnivore
from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.island import Island
from biosim.simulation import BioSim

seed = 12345678

ini_herbs = [{'loc': (2, 2),
              'pop': [{'species': 'Herbivore',
                       'age': 5,
                       'weight': 20}
                      for _ in range(50)]}] # 50
ini_carns = [{'loc': (2, 2),
              'pop': [{'species': 'Carnivore',
                       'age': 5,
                       'weight': 20}
                      for _ in range(20)]}] # 20

geogr = """\
           WWWWW
           WLLLW
           WLLWW
           WLLLW
           WWWWW"""

geogr_input = textwrap.dedent(geogr)

sim = BioSim(geogr_input, ini_herbs, seed, vis_years=1)
print(sim.island)

num_animals_species = sim.num_animals_per_species()
print(num_animals_species)