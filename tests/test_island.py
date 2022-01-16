"""
Tests for the Landscape class.
"""
__author__ = ''
__email__ = ''

import pytest
import pytest_mock
from biosim.animals import Herbivore, Carnivore
from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.animals import Animal

SEED = 12345678

@pytest.mark.parametrize
def test_map_with_coordinates():
    geogr = """\
               WWWWW
               WLLLW
               WLLWW
               WLLLW
               WWWWW"""

    geogr_input = textwrap.dedent(geogr)
    island = Island(geogr_input)
    assert something