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

    params = {"w_birth": 8.0,
              "sigma_birth": 1.5,
              "beta": 0.9,
              "eta": 0.05,
              "a_half": 40.0,
              "phi_age": 0.6,
              "w_half": 10.0,
              "phi_weight": 0.1,
              "mu": 0.25,
              "gamma": 0.2,
              "zeta": 3.5,
              "xi": 1.2,
              "omega": 0.4,
              "F": 10.0,
              "DeltaPhiMax": None,
              }

    def __init__(self, age=0, weight=None, fitness=None):
        self.age = age
        self.weight = weight
        self.fitness = fitness

        if weight = None:
            self.weight = random.gauss(w_birth, sigma_birth) # w_birth, sigma_birth must come from somewhere
        self.w_birth= 8

    def eat(self):
        pass

    def give_birth(self):
        pass

    def migrate(self):
        pass

    def ageing(self):
        """Herbivore ages by one year."""
        self.age += 1

    def gain_weight(self):
        pass

    def lose_weight(self):
        pass

    def fitness(self):
        pass

    def death(self):
        pass