"""
Tests for the Lowland class.
"""
__author__ = ''
__email__ = ''

import pytest
from scipy.stats import binom_test
from biosim.landscape import Lowland
from biosim.animals import Herbivore

ALPHA = 0.001