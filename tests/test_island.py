"""
Tests for the Island class.
"""
__author__ = 'Mathilde & Anne Celine'
__email__ = ''

import pytest
from biosim.animals import Herbivore, Carnivore
from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.island import Island
import textwrap

SEED = 12345678


def test_map_with_coord():
    """Invalid landscape type must raise error"""
    with pytest.raises(KeyError):
        geogr = """\
                   NOT
                   VAL
                   LID"""
        geogr = textwrap.dedent(geogr)
        island = Island(geogr)
        island.map_with_coordinates()


def test_map_with_cord_lenght():
    """Inconsistent line length must raise error"""
    with pytest.raises(KeyError):
        geogr = """\
                   NOTT
                   VAL
                   LID"""
        geogr = textwrap.dedent(geogr)
        island = Island(geogr)
        island.map_with_coordinates()


def test_map_with_landscape():
    """Map_with_landscape should return a dict,
    keys: tuples, values: landscape object from Landscape class"""
    geogr = """\
               WWW
               WLW
               WWW"""
    geogr = textwrap.dedent(geogr)
    island = Island(geogr)
    landscape_map = island.map_with_landscape()
    assert landscape_map


def test_annual_cycle():
    geogr = """\
               WWW
               WLW
               WWW"""
    geogr = textwrap.dedent(geogr)
    island = Island(geogr)
    ini_herbs = [{'loc': (2, 2),
                  'pop': [{'species': 'Herbivore',
                           'age': 5,
                           'weight': 20}
                          for _ in range(150)]}]
    island.set_pop_in_location(ini_herbs)

    num_animals = island.get_num_animals_year()
    island.annual_cycle()
    new_num_animals = island.get_num_animals_year()
    assert num_animals != new_num_animals


def test_num_herbivores_year():
    geogr = """\
               WWW
               WLW
               WWW"""
    geogr = textwrap.dedent(geogr)
    island = Island(geogr)
    ini_herbs = [{'loc': (2, 2),
                  'pop': [{'species': 'Herbivore',
                           'age': 5,
                           'weight': 0}
                          for _ in range(150)]}]
    island.set_pop_in_location(ini_herbs)

    first_count = island.get_num_herbivores_year()
    island.annual_cycle()
    second_count = island.get_num_herbivores_year()
    assert first_count != second_count


def test_find_random_neighbour_cell(mocker):
    mocker.patch("random.choice", return_value=1)
    geogr = """\
               WWWWWW
               WDHHDW
               WDDDDW
               WWWWWW"""

    island = Island(geogr)
    coord = (2, 3)
    next_cell = island.find_random_neighbour_cell(coord)

    assert coord != next_cell


def test_something():
    geogr = """\
                   WWW
                   WLW
                   WWW"""
    geogr = textwrap.dedent(geogr)
    island = Island(geogr)
    ini_herbs = [{'loc': (2, 2),
                  'pop': [{'species': 'Herbivore',
                           'age': 5,
                           'weight': 10}
                          for _ in range(150)]}]
    island.set_pop_in_location(ini_herbs)
    fit = island.fitness_histogram_data_herbivores()
    assert fit[0] == fit[1]
