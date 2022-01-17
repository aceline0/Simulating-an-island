"""
Tests for the Landscape class.
"""
__author__ = ''
__email__ = ''

import pytest
from biosim.animals import Herbivore, Carnivore
from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.island import Island
import textwrap

SEED = 12345678

def test_set_pop_in_loc():
        geogr = """\
                       WWWWW
                       WLLLW
                       WLLWW
                       WLLLW
                       WWWWW"""
        geogr = textwrap.dedent(geogr)
        island = Island(geogr)

        ini_herbs = [{'loc': (2, 3),
                      'pop': [{'species': 'Herbivore',
                               'age': 5,
                               'weight': 20}
                              for _ in range(150)]}]

        island.set_pop_in_location(ini_herbs)

        assert island.get_num_herbivores_year() == 150



