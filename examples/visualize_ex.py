from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.animals import Herbivore, Carnivore
from biosim.island import Island
from biosim.visualization import Visualization
from biosim.simulation import BioSim
import matplotlib.pyplot as plt
import numpy as np
import textwrap
import random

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


vis = Visualization(geogr)
#vis.visualize_island()

vis.set_up(img_year=1)

sim = BioSim()

sim.simulate(10, in vis_years=1)