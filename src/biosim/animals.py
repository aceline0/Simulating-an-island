"""
This module provides classes implementing animals. Animal types are herbivores and carnivores.
Parameters are identical for animal of the same species.
"""

import random

# __author__ = ''
# __email__ = '@nmbu.no'


class Herbivores(object): # does it have to say object inside paranthesis?
    """
    Implements a herbivore indivdual.
    """

    def __init__(self, age, weight):
        self.age = age
        self.weight = weight
        self.w_birth= 8


    def eat(self):
        pass
