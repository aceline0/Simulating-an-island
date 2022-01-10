"""
Tests for the Landscape class.
"""
__author__ = ''
__email__ = ''

import pytest
import pytest_mock
from biosim.landscape import Landscape
from biosim.animals import Animal

SEED = 12345678
ALPHA = 0.001


@pytest.fixture
def set_parameters_l(request):
    Landscape.set_parameters_l(request.param)
    yield
    Landscape.set_parameters_l(Landscape.landscape_params)


def test_set_population():  # Passed
    """
    Test that population is larger after adding animals.
    """
    lowland = Landscape(800, 10)
    population_before_population_add = lowland.get_num_animals()
    population = [{'age': 8, 'weight': 31.0},
                  {'age': 4, 'weight': 29.0},
                  {'age': 7, 'weight': 24.0}]
    lowland.set_population(population)
    population_after_population_add = lowland.get_num_animals()
    assert population_after_population_add > population_before_population_add


def test_get_num_herbivores():
    landscape_params = {'f_max': 800}
    landscape = Landscape(landscape_params)
    assert landscape.get_num_herbivores() == 10


def test_get_num_carnivores():
    lowland = Landscape(800, 10)
    assert lowland.get_num_carnivores() == 10


def test_feed_herbivores():  # Passed

    lowland = Landscape(800, 0)

    population = [{'age': 8, 'weight': 31.0},
                  {'age': 4, 'weight': 29.0},
                  {'age': 7, 'weight': 24.0}]

    lowland.set_population(population)
    lowland.herbivore_feeding()
    weight_after = lowland.herbivores[0].weight

    assert weight_after == 40.0


# def test_herbivores_giving_birth(mocker):
#
#     mocker.patch('random.random', return_value=0)
#
#     lowland = Lowland(800, 0)
#
#     population = [{'age': 8, 'weight': 31.0},
#                   {'age': 4, 'weight': 29.0},
#                   {'age': 7, 'weight': 24.0}]
#
#     lowland.set_population(population)
#
#     amount_of_herbivores_before_birth = lowland.get_num_animals()
#
#     amount_of_herbivores_after_birth = lowland.get_num_animals()
#
#     assert amount_of_herbivores_after_birth > amount_of_herbivores_before_birth


def test_aging():  # Passed
    """Age all herbivores in dish by one cycle."""

    lowland = Landscape(800, 0)

    population = [{'age': 8, 'weight': 31.0},
                  {'age': 4, 'weight': 29.0},
                  {'age': 7, 'weight': 24.0}]

    lowland.set_population(population)
    lowland.herbivores[0].ages()

    assert lowland.herbivores[0].age == 9


def test_weight_loss():
    lowland = Landscape(800, 0)

    population = [{'age': 8, 'weight': 31.0},
                  {'age': 4, 'weight': 29.0},
                  {'age': 7, 'weight': 24.0}]

    lowland.set_population(population)

    weight_before = lowland.herbivores[0].weight
    lowland.weight_loss()
    weight_after = lowland.herbivores[0].weight

    assert weight_before > weight_after


def test_death(mocker):
    mocker.patch('random.random', return_value=0)

    lowland = Landscape(800, 0)

    population = [{'age': 8, 'weight': 31.0},
                  {'age': 4, 'weight': 29.0},
                  {'age': 7, 'weight': 24.0}]

    lowland.set_population(population)

    lowland.herbivores[0].weight = 0

    population_before_death = lowland.get_num_animals()

    lowland.death()

    population_after_death = lowland.get_num_animals()

    assert population_before_death > population_after_death


