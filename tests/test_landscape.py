"""
Tests for the Lowland class.
"""
__author__ = ''
__email__ = ''

import pytest
import pytest_mock
from biosim.landscape import Lowland
from biosim.animals import Herbivore

ALPHA = 0.001

def test_get_num_animals():
    lowland = Lowland(800, 10)
    asser lowland.get_num_animals() == 10

def test_get_num_animals():
    lowland = Lowland(800, None)
    input_population = [{'age': 8, 'weight': 13},
                        {'age': 4, 'weight': 11},
                        {'age': 7, 'weight': 24}]
    lowland.set_population(input_population)
    assert lowland.get_num_animals() == 3

def test_lowland_create():  # Passed
    ll = Lowland(800, 10)
    print(ll.get_num_animals())

    assert ll.get_num_animals() == 10

@pytest.fixture
def lowland_with_herbivores():
    amount_of_food = 800
    initial_population = 10
    lowland = Lowland(amount_of_food, initial_population)
    input_population = [{'age': 8, 'weight': 13},
                             {'age': 4, 'weight': 11},
                             {'age': 7, 'weight': 24}]
    lowland.set_population(input_population)

    return lowland



def test_set_population(lowland_with_herbivores):  # Passed
    assert lowland_with_herbivores.get_num_animals() == 13


def test_feed_herbivores(lowland_with_herbivores):  # Passed

    lowland = Lowland(800, 0)

    population = [{'age': 8, 'weight': 31.0},
                  {'age': 4, 'weight': 29.0},
                  {'age': 7, 'weight': 24.0}]

    lowland.set_population(population)
    lowland.herbivore_feeding()
    weight_after = lowland.herbivores[0].weight

    assert weight_after == 40.0


def test_herbivores_giving_birth(mocker):

    mocker.patch('random.random', return_value=0)

    lowland = Lowland(800, 0)

    population = [{'age': 8, 'weight': 31.0},
                  {'age': 4, 'weight': 29.0},
                  {'age': 7, 'weight': 24.0}]

    lowland.set_population(population)

    amount_of_herbivores_before_birth = lowland.get_num_animals()

    amount_of_herbivores_after_birth = lowland.get_num_animals()

    assert amount_of_herbivores_after_birth > amount_of_herbivores_before_birth

def test_aging(lowland_with_herbivores):
    """Age all herbivores in dish by one cycle."""

    lowland_with_herbivores.

    assert lowland_with_herbivores.herbivores[0].age == 9



