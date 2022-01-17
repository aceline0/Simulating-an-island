"""
Tests for the Herbivore (later Animal) class.
"""

__author__ = 'Mathilde & Anne Celine'
__email__ = '@nmbu.no'

import random
import math
import pytest
import pytest_mock
import scipy.stats as stats

from biosim.animals import Herbivore, Carnivore

SEED = 12345678
ALPHA = 0.01


def test_set_parameters_a():
    """
    Testing the parameter_set function are able to update parameters
    """
    new_parameters_a = {"a_half": 100, "F": 2}
    present_parameters_a = Herbivore.animal_parameters
    set_new_parameters_a = Herbivore.set_parameters_a(new_parameters_a)
    assert present_parameters_a is not set_new_parameters_a


def test_set_parameters_a_key_error():
    with pytest.raises(KeyError):
        herb = Herbivore()
        new_parameter = {"test": 1}
        herb.set_parameters_a(new_parameter)


def test_set_parameters_value_error_non_neg():
    """
    Testing the parameter_set function are able to update parameters
    """
    with pytest.raises(ValueError):
        herb = Herbivore()
        new_parameter = {"a_half": -2}
        herb.set_parameters_a(new_parameter)


def test_set_parameters_value_error_deltaphimax():
    """
    Testing the parameter_set function are able to update parameters
    """
    with pytest.raises(ValueError):
        herb = Herbivore()
        new_parameter = {"DeltaPhiMax": 0}
        herb.set_parameters_a(new_parameter)


def test_set_parameters_value_error_eta():
    """
    Testing the parameter_set function are able to update parameters
    """
    with pytest.raises(ValueError):
        herb = Herbivore()
        new_parameter = {"DeltaPhiMax": 0}
        herb.set_parameters_a(new_parameter)


def test_animal_create():  # Passed
    """
    Test that a new bacterium has age 0.
    """
    #################fixture here?#####################
    herbivore = Herbivore(0, weight=None, fitness=None)
    carnivore = Herbivore(0, weight=None, fitness=None)
    assert herbivore.age == 0, carnivore.age == 0


def test_animal_age():
    """Test that a new animal has age 0"""
    herbivore = Herbivore(0, weight=None, fitness=None)
    carnivore = Carnivore(0, weight=None, fitness=None)
    herbivore.age_animal()
    carnivore.age_animal()
    assert herbivore.age == 1, carnivore.age == 1

def test_eat():
    herbivore = Herbivore(0, weight=None, fitness=None)
    herbivore_weight_before = herbivore.weight
    herbivore.herbivore_eat(10)
    herbivore_weight_after = herbivore.weight

    carnivore = Carnivore(0, weight=None, fitness=None)
    carnivore_weight_before = carnivore.weight
    carnivore.carnivore_eat(10)
    carnivore_weight_after = carnivore.weight

    assert herbivore_weight_after > herbivore_weight_before, carnivore_weight_after > carnivore_weight_before

def test_calc_prob_to_kill(mocker):
    mocker.patch('random.random', value=0)
    carnivore = Carnivore(20, 2)
    herbivore = Herbivore(2, 20)
    carnivore.calc_prob_to_kill(herbivore)
    assert carnivore.calc_prob_to_kill() is True
    # assert round(prob) == False # or: 0, is None, carnivore.calc_prob_to_kill() is True

def test_lose_weight():
    herbivore = Herbivore(0, weight=None, fitness=None)
    herbivore_weight_before = herbivore.weight
    herbivore.lose_weight()
    herbivore_weight_after = herbivore.weight

    carnivore = Carnivore(0, weight=None, fitness=None)
    carnivore_weight_before = carnivore.weight
    carnivore.lose_weight()
    carnivore_weight_after = carnivore.weight

    assert herbivore_weight_after < herbivore_weight_before, carnivore_weight_after < carnivore_weight_before


def test_animal_fitness():
     """Test that very old animals has almost zero fitness"""
     herbivore = Herbivore(1000, weight=None, fitness=None)
     herbivore.calculate_fitness()

     a_half = herbivore.animal_parameters["a_half"]
     phi_age = herbivore.animal_parameters["phi_age"]
     w_half = herbivore.animal_parameters["w_half"]
     phi_weight = herbivore.animal_parameters["phi_weight"]

     q_plus = 1 / (1 + math.exp(phi_age * (herbivore.age - a_half)))
     q_minus = 1 / (1 + math.exp(phi_weight * (herbivore.weight - w_half)))

     fitness = q_plus * q_minus

     assert round(fitness) == 0


def test_migrate(mocker):
    """Test that migrate method gives true if the random.random() is lower than the probability"""
    mocker.patch("random.random", return_value=0)
    herbivore = Herbivore(2, 10)
    assert herbivore.migrate() is True
    carnivore = Carnivore(4, 30)
    assert carnivore.migrate() is True


def test_give_birth_when_weight_is_too_little():
    """Test that animals who weights too little do not give birth."""
    animal = Herbivore(10, 2)
    number_of_animals = 10
    birth_herbivore = animal.give_birth(number_of_animals)
    assert birth_herbivore is None


def test_give_birth_with_one_animal():
    """
    Testing if the give_baby function returns None if the number animal is 1 or less.
    """
    animal = Herbivore(10, 8.0)
    number_of_animals = 1
    birth_herbivore = animal.give_birth(number_of_animals)
    assert birth_herbivore is None


def test_give_birth_prob_less_than_random_value(mocker):
    mocker.patch("random.random", value=0)
    herbivores = Herbivore(2, 20)
    num = 10
    birth = herbivores.give_birth(num)
    assert birth is None


def test_dies_when_weight_is_zero():
    """
    Test if the death function gives True when the weight of the animal is zero.
    """
    herbivore = Herbivore(2, 10)
    herbivore.weight = 0

    carnivore = Carnivore(20, 40)
    carnivore.weight = 0
    assert carnivore.dies() is True and herbivore.dies() is True

# @pytest.mark.parametrize('set_animal_parameters', [{'prob_death': 1.0}], indirect=True)
# def test_animal_certain_death(set_animal_parameters):
#     h = Herbivore()
#     for _ in range(100):
#         assert h.dies()

def test_animal_dies(mocker):
    """Test that dies method gives true if the random.random() is lower than the probability"""
    mocker.patch("random.random", return_value=0)
    herbivore = Herbivore(2, 10)
    carnivore = Carnivore(4, 30)
    assert herbivore.dies() is True  and carnivore.dies() is True

    # carnivore = Carnivore(2, 2, 0.375)  # when fitness is 0.375, prob_death= 0.5 --> in half of the cases the animal should die
    # dies = carnivore.dies()
    # assert dies is True