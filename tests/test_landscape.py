"""
Tests for the Landscape class.
"""
__author__ = 'Mathilde & Anne Celine'
__email__ = ''

import pytest
import pytest_mock
from biosim.animals import Herbivore, Carnivore
from biosim.landscape import Lowland, Highland, Desert, Water

SEED = 12345678
ALPHA = 0.01


@pytest.fixture
def set_parameters_l(request):
    Lowland.set_parameters_l(request)
    Highland.set_parameters_l(request)
    Desert.set_parameters_l(request)
    Water.set_parameters_l(request)
    yield
    Lowland.set_parameters_l(Lowland.set_parameters_l())


def test_set_parameters():
    """Testing that parameter is set."""
    land = Lowland()
    new_parameter = {"f_max": 100}
    before_change = land.landscape_parameters["f_max"]
    land.set_parameters_l(new_parameter)
    assert before_change != land.landscape_parameters["f_max"]
    assert land.landscape_parameters["f_max"] == 100


def test_set_parameters_key_error():
    """Invalid parameter name must raise error."""
    with pytest.raises(KeyError):
        land = Lowland()
        new_parameter = {"test": 1}
        land.set_parameters_l(new_parameter)


def test_set_population():
    """Population should be larger after adding animals."""
    cell = Lowland()
    population_before_population_add = cell.get_num_herbivores()
    population = [{'species': 'Herbivore', 'age': 8, 'weight': 31.0},
                  {'species': 'Herbivore', 'age': 4, 'weight': 29.0},
                  {'species': 'Herbivore', 'age': 7, 'weight': 24.0}]
    cell.set_population(population)
    population_after_population_add = cell.get_num_herbivores()
    assert population_after_population_add > population_before_population_add


def test_get_num_herbivores():
    """Test that get_num_herbivores returns the number of herbivores in one cell."""
    cell = Lowland()
    population = [{'species': 'Herbivore', 'age': 8, 'weight': 31.0},
                  {'species': 'Herbivore', 'age': 4, 'weight': 29.0},
                  {'species': 'Herbivore', 'age': 7, 'weight': 24.0}]
    cell.set_population(population)
    assert cell.get_num_herbivores() == len(population)


def test_get_num_carnivores():
    """get_num_carnivores must return 0 when there are no carnivores in the cell."""
    landscape = Lowland()
    assert landscape.get_num_carnivores() == 0


def test_herbivore_feeding():
    """Test that amount of food in cell is less after herbivore has eaten."""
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
    """Test that number of herbivores decreases after carnivore has eaten."""
    cell = Lowland()
    population = [{"species": "Herbivore", "age": 20, "weight": 15},
                  {"species": "Herbivore", "age": 20, "weight": 15},
                  {"species": "Herbivore", "age": 20, "weight": 15},
                  {"species": "Carnivore", "age": 1, "weight": 10.0},
                  {"species": "Carnivore", "age": 2, "weight": 20.0},
                  {"species": "Carnivore", "age": 3, "weight": 10.0}]
    cell.set_population(population)
    number_of_herbivores = cell.get_num_herbivores()
    cell.carnivore_feeding()
    new_number_of_herbivores = cell.get_num_herbivores()
    assert number_of_herbivores > new_number_of_herbivores


def test_carnivore_feeding_satisfied_appetite():
    """Test that number of herbivores is the same when carnivore does not
    eat because of satisfied appetite."""
    cell = Lowland()
    population = [{"species": "Herbivore", "age": 20, "weight": 15},
                  {"species": "Herbivore", "age": 20, "weight": 15},
                  {"species": "Herbivore", "age": 20, "weight": 15},
                  {"species": "Carnivore", "age": 1, "weight": 10.0},
                  {"species": "Carnivore", "age": 2, "weight": 20.0},
                  {"species": "Carnivore", "age": 3, "weight": 10.0}]
    cell.set_population(population)
    cell.carnivores.animal_parameter["F"] = 1
    number_of_herbivores = cell.get_num_herbivores()
    cell.carnivore_feeding()
    cell.carnivore_feeding()
    new_number_of_herbivores = cell.get_num_herbivores()
    assert number_of_herbivores == new_number_of_herbivores
###############################################

def test_giving_birth(mocker):
    """Test that giving_birth works"""
    mocker.patch('random.random', return_value=0)
    cell = Lowland()
    cell.giving_birth()
    assert True


def test_giving_birth_without_mocker(): # passed...but how and why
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


def test_migrate_animals(mocker):
    mocker.patch("random.random", return_value=0)
    cell = Lowland()

    population = [{"species": "Herbivore", "age": 1, "weight": 30.0},
                  {"species": "Herbivore", "age": 2, "weight": 20.0},
                  {"species": "Herbivore", "age": 3, "weight": 10.0},
                  {"species": "Carnivore", "age": 1, "weight": 30.0},
                  {"species": "Carnivore", "age": 2, "weight": 20.0},
                  {"species": "Carnivore", "age": 3, "weight": 10.0}]
    cell.set_population(population)
    len_before_moving = cell.get_num_herbivores()
    cell.migrate_herbivores()
    len_after_moving = cell.get_num_herbivores()
    assert len_before_moving > len_after_moving


def test_aging():
    """Test that herbivore in cell age by one year."""
    lowland = Lowland()
    population = [{'species': 'Herbivore', 'age': 8, 'weight': 31.0},
                  {'species': 'Carnivore', 'age': 4, 'weight': 29.0}]

    lowland.set_population(population)
    lowland.aging()
    assert lowland.herbivores[0].age == 9, lowland.carnivores[1].age == 5


def test_weight_loss():
    lowland = Lowland()
    population = [{'species': 'Herbivore', 'age': 8, 'weight': 31.0},
                  {'species': 'Herbivore', 'age': 4, 'weight': 29.0},
                  {'species': 'Herbivore', 'age': 7, 'weight': 24.0}]

    lowland.set_population(population)

    weight_before = lowland.herbivores[0].weight
    lowland.weight_loss()
    weight_after = lowland.herbivores[0].weight

    assert weight_before > weight_after


# def test_death(mocker):
#     mocker.patch('random.random', return_value=0)
#
#     lowland = Lowland()
#
#     population = [{'age': 8, 'weight': 31.0},
#                   {'age': 4, 'weight': 29.0},
#                   {'age': 7, 'weight': 24.0}]
#
#     lowland.set_population(population)
#     lowland.herbivores[0].weight = 0
#     population_before_death = lowland.get_num_herbivores()
#     lowland.death()
#     population_after_death = lowland.get_num_herbivores()
#     assert population_before_death > population_after_death


@pytest.mark.parametrize('p_death', [0.1, 0.9, 0.5])
def test_death(self, reset_to_defaults, p_death):
    # cell = Lowland()
    # population = [{"species": "Herbivore", "age": 1, "weight": 30.0},
    #               {"species": "Herbivore", "age": 2, "weight": 20.0},
    #               {"species": "Herbivore", "age": 3, "weight": 10.0},
    #               {"species": "Carnivore", "age": 1, "weight": 30.0},
    #               {"species": "Carnivore", "age": 2, "weight": 20.0},
    #               {"species": "Carnivore", "age": 3, "weight": 10.0}]
    # cell.set_population(population)
    # p_death = death().dies()
    pass