"""
Tests for the Bacteria class.
"""

__author__ = 'Hans E Plesser'
__email__ = 'hans.ekkehard.plesser@nmbu.no'

import random
import math
import pytest
import scipy.stats as stats

from biosim.animals import Herbivores

# Overall parameters for probabilistic tests
SEED = 12345678  # random seed for tests
ALPHA = 0.01


