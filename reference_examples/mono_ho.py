"""
Island with single lowland cell, first herbivores only, later carnivores.
"""


__author__ = 'Hans Ekkehard Plesser, NMBU'


import textwrap
from biosim.simulation import BioSim
from biosim.animals import Herbivore
from biosim.landscape import Landscape

geogr = """\
           WWW
           WLW
           WWW"""

geogr = textwrap.dedent(geogr)


ini_herbs = [{'loc': (2, 2),
              'pop': [{'species': 'Herbivore',
                       'age': 5,
                       'weight': 20}
                      for _ in range(50)]}]

Landscape.set_population(ini_herbs)

for seed in range(100, 103):
    sim = BioSim(geogr, ini_herbs, seed=seed,
                 img_dir='results', img_base=f'mono_ho_{seed:05d}', img_years=300)
    sim.simulate(10) # antall år den skal simulere


