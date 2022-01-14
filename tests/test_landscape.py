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
ALPHA = 0.001


@pytest.fixture
def set_parameters_l(request):
    Landscape.set_parameters_l(request.param)
    yield
    Landscape.set_parameters_l(Landscape.landscape_parameters)


def test_set_population(): # passed
    """
    Test that population is larger after adding animals.
    """
    cell = Lowland()
    population_before_population_add = cell.get_num_herbivores()
    population = [{'species': 'Herbivore', 'age': 8, 'weight': 31.0},
                  {'species': 'Herbivore', 'age': 4, 'weight': 29.0},
                  {'species': 'Herbivore', 'age': 7, 'weight': 24.0}]
    cell.set_population(population)
    population_after_population_add = cell.get_num_herbivores()
    assert population_after_population_add > population_before_population_add


def test_get_num_herbivores(): # passed
    """Test get_num_herbivores to see if it returns
    the number of herbivores in one cell"""
    cell = Lowland()
    population = [{'species': 'Herbivore', 'age': 8, 'weight': 31.0},
                  {'species': 'Herbivore', 'age': 4, 'weight': 29.0},
                  {'species': 'Herbivore', 'age': 7, 'weight': 24.0}]
    cell.set_population(population)
    assert cell.get_num_herbivores() == len(population)


def test_get_num_carnivores(): # passed
    """
    Test get_num_carnivores
    :return: the length of given population
    """
    landscape = Lowland()
    assert landscape.get_num_carnivores() == 0


def test_herbivore_feeding():
    """
    Test that amount of food in cell is less after herbivore has eaten
    :return:
    """
    cell = Lowland()

    population = [{"species": "Herbivore", "age": 1, "weight": 30.0},
                  {"species": "Herbivore", "age": 2, "weight": 20.0},
                  {"species": "Herbivore", "age": 3, "weight": 10.0},
                  {"species": "Carnivore", "age": 1, "weight": 30.0},
                  {"species": "Carnivore", "age": 2, "weight": 20.0},
                  {"species": "Carnivore", "age": 3, "weight": 10.0}]

    cell.set_population(population)

    weight_before_feeding = cell.herbivores[0].weight
    cell.herbivore_feeding()
    weight_after_feeding = cell.herbivores[0].weight

    assert weight_before_feeding < weight_after_feeding


def test_carnivore_feeding():
    """Test that number of herbivores decreases after carnivore has eaten"""
    # new_number_of_herbivores = []
    # assert Landscape.get_num_herbivores() < new_number_of_herbivores
    pass


def test_giving_birth(mocker):
    mocker.patch('random.random', return_value=0)
    cell = Lowland()
    # herb = Herbivore(cell)
    cell.giving_birth()
    assert True

def test_giving_birth_without_mocker(): # passed...but how
    cell = Lowland()
    population = [{"species": "Herbivore", "age": 1, "weight": 30.0},
                  {"species": "Herbivore", "age": 2, "weight": 20.0},
                  {"species": "Herbivore", "age": 3, "weight": 10.0},
                  {"species": "Carnivore", "age": 1, "weight": 30.0},
                  {"species": "Carnivore", "age": 2, "weight": 20.0},
                  {"species": "Carnivore", "age": 3, "weight": 10.0}]
    cell.set_population(population)
    number_of_herbivores = cell.get_num_herbivores()
    number_of_carnivores = cell.get_num_carnivores()

    cell.giving_birth()
    new_number_of_herbivores = cell.get_num_herbivores()
    new_number_of_carnivores = cell.get_num_carnivores()

    assert number_of_herbivores < new_number_of_herbivores \
           and number_of_carnivores < new_number_of_carnivores


# def test_giving_birth(mocker):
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


def test_migration():
    pass


def test_aging():
    """Test that herbivore in cell age by one year."""
    lowland = Lowland()

    population = [{'species': 'Herbivore', 'age': 8, 'weight': 31.0},
                  {'species': 'Herbivore', 'age': 4, 'weight': 29.0},
                  {'species': 'Herbivore', 'age': 7, 'weight': 24.0}]

    lowland.set_population(population)
    lowland.aging()
    assert lowland.herbivores[0].age == 9


def test_weight_loss(): # passed
    lowland = Lowland()

    population = [{'species': 'Herbivore', 'age': 8, 'weight': 31.0},
                  {'species': 'Herbivore', 'age': 4, 'weight': 29.0},
                  {'species': 'Herbivore', 'age': 7, 'weight': 24.0}]

    lowland.set_population(population)

    weight_before = lowland.herbivores[0].weight
    lowland.weight_loss()
    weight_after = lowland.herbivores[0].weight

    assert weight_before > weight_after


def test_death(mocker):
    mocker.patch('random.random', return_value=0)

    lowland = Lowland()

    population = [{'age': 8, 'weight': 31.0},
                  {'age': 4, 'weight': 29.0},
                  {'age': 7, 'weight': 24.0}]

    lowland.set_population(population)

    lowland.herbivores[0].weight = 0

    population_before_death = lowland.get_num_herbivores()

    lowland.death()

    population_after_death = lowland.get_num_herbivores()

    assert population_before_death > population_after_death


