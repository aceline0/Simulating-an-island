"""
Tests for the Lowland class.
"""
__author__ = ''
__email__ = ''

import pytest
from biosim.landscape import Lowland
from biosim.animals import Herbivore

ALPHA = 0.001


def test_lowland_create(): # Passed

    ll = Lowland(800, 10)

    assert ll.get_num_animals() == 10


def test_set_population(): #Passed

    ll = Lowland(800, 10)

    population = [{'age': 8, 'weight': 13},
                  {'age': 4, 'weight': 11},
                  {'age': 7, 'weight': 24}]

    ll.set_population(population)

    assert ll.get_num_animals() == 13

def test_feed_herbivores(): #Passed

    lowland = Lowland(800, 0)

    population = [{'age': 8, 'weight': 31.0},
                  {'age': 4, 'weight': 29.0},
                  {'age': 7, 'weight': 24.0}]

    lowland.set_population(population)
    lowland.herbivore_feeding()
    weight_after = lowland.herbivores[0].weight

    assert weight_after == 40.0

def test_herbivores_giving_birth():

    mocker

    lowland = Lowland(800, 0)

    population = [{'age': 8, 'weight': 31.0},
                  {'age': 4, 'weight': 29.0},
                  {'age': 7, 'weight': 24.0}]

    lowland.set_population(population)

    amount_of_herbivores_before_birth = lowland.get_num_animals()

    lowland.giving_birth()

    amount_of_herbivores_after_birth = lowland.get_num_animals()

    assert amount_of_herbivores_after_birth > amount_of_herbivores_before_birth

