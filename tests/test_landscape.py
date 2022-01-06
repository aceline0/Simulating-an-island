"""
Tests for the Lowland class.
"""
__author__ = ''
__email__ = ''

import pytest
from biosim.landscape import Lowland
from biosim.animals import Herbivore

ALPHA = 0.001


def test_lowland_create():
    ll = Lowland(800, 10)
    assert ll.get_num_animals() == 10
