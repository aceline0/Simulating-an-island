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
    herbivore = Herbivore(0, 8.0)
    fitness_at_birth = herbivore.fitness
    herbivore.gain_fitness()
    q_plus = 1 / (1 + math.exp(herbivore.animal_params['phi_age'] * (herbivore.animal_params['phi_age'] - herbivore.animal_params[''])))
    q_minus = 1 / (1 + math.exp(0.1 * (8.0 - 10.0)))
    assert fitness_at_birth == q_plus * q_minus

def test_animal_fiteness_2():
    herbivore = Herbivore(10, 30)
    herbivore.gain_fitness()
    assert round(herbivore.fitness, 2) == 0.88


def test_gain_fitness():
    pass


def test_migrate():
    pass


def test_give_birth_when_animal_wegight_too_little():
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

