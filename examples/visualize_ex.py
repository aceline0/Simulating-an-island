from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.animals import Herbivore, Carnivore
from biosim.island import Island
from biosim.visualization import Visualization
from biosim.simulation import BioSim
import matplotlib.pyplot as plt
import numpy as np
import textwrap
import random

# geogr = """\
#                WWWWWWWWWWWWWWWWWWWWW
#                WWWWWWWWHWWWWLLLLLLLW
#                WHHHHHLLLLWWLLLLLLLWW
#                WHHHHHHHHHWWLLLLLLWWW
#                WHHHHHLLLLLLLLLLLLWWW
#                WHHHHHLLLDDLLLHLLLWWW
#                WHHLLLLLDDDLLLHHHHWWW
#                WWHHHHLLLDDLLLHWWWWWW
#                WHHHLLLLLDDLLLLLLLWWW
#                WHHHHLLLLDDLLLLWWWWWW
#                WWHHHHLLLLLLLLWWWWWWW
#                WWWHHHHLLLLLLLWWWWWWW
#                WWWWWWWWWWWWWWWWWWWWW"""
geogr = """\
           WWWWW
           WLLLW
           WLLWW
           WLLLW
           WWWWW"""
geogr = textwrap.dedent(geogr)

ini_herbs = [{'loc': (3, 3),
              'pop': [{'species': 'Herbivore',
                       'age': 5,
                       'weight': 20}
                      for _ in range(150)]}]


#vis = Visualization(geogr)


#vis.set_up()
#vis.visualize_island()

sim = BioSim(geogr, ini_herbs, 1234, vis_years=1)
#sim.distribution_herbivores()


sim.simulate(50, vis_steps=1)




#sim.make_movie()

#island = Island(geogr)

