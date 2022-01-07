"""
Tests for the Herbivore (later Animal) class.
"""

__author__ = 'Hans E Plesser'
__email__ = 'hans.ekkehard.plesser@nmbu.no'

import random
import math
import pytest
import scipy.stats as stats

from biosim.animals import Herbivore

# Overall parameters for probabilistic tests
SEED = 12345678  # random seed for tests
ALPHA = 0.01


def test_animal_age():
    animal_herb = Herbivore()
    assert animal_herb.age == 0


def test_animal_weight():
    herb_one = Herbivore(0, 8.0)
    assert herb_one.weight == 8.0


def test_gain_weight_with_amount_of_eat():
    """Test that present weight is less than the weight after eating"""
    amount_of_fodder_eaten = 10
    herbivore = Herbivore(3, 40)
    present_weight_herbivore = herbivore.weight
    herbivore.gain_weight(amount_of_fodder_eaten)
    assert present_weight_herbivore < herbivore.weight


def test_lose_weigth():
    """
    Test that weight after weight loss is less than initial weight
    """
    herbivore = Herbivore(1, 10)
    present_weight_herbivore = herbivore.weight
    herbivore.lose_weight()
    assert herbivore.weight < present_weight_herbivore


def test_animal_fiteness():
    herbivore = Herbivore(1000, 8.0)
    herbivore.gain_fitness()
    q_plus = 1 / (1 + math.exp(herbivore.animal_params['phi_age'] * (1000 - herbivore.animal_params['a_half'])))
    q_minus = 1 / (1 + math.exp(herbivore.animal_params['phi_weight'] * (8.0 - herbivore.animal_params['w_half'])))
    assert herbivore.fitness == q_minus * q_plus


def test_gain_fitness_FAILS_but_is_this_one_necessary():
    """Test that present fitness is less than after eating"""
    amount_of_fodder_eaten = 10
    herbivore = Herbivore(3, 40)
    present_fitness_herbivore = herbivore.fitness
    herbivore.gain_weight(amount_of_fodder_eaten)
    assert present_fitness_herbivore < herbivore.weight


def test_migrate():
    pass


def test_calc_birth_weight():
    """Chek if value error is raised when weight value i negative"""
    herbivore = Herbivore(2, -2)
    herbivore_birth_weight = herbivore.weight
    assert herbivore_birth_weight == -2


def test_give_birth_when_animal_weight_too_little():
    pass


def test_give_birth_with_one_animal():
    """
    Testing if the give_baby function returns None if the number animal is 1 or less.
    """
    herbivore = Herbivore(2, 10)
    number_of_animals = 1
    birth_herbivore = herbivore.give_birth(number_of_animals)
    assert birth_herbivore is None


def test_give_birth_probability_says_no():
    assert birth_herbivore is None


def test_give_birth():
    pass


def test_death_something():
    pass

