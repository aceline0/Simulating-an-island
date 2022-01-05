"""
This module provides classes implementing animals. Animal types are herbivores and carnivores.
Parameters are identical for animal of the same species.
"""

import random
import math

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


    def calc_birth_weight(self):
        """Calculating birth weight Gaussian distribution"""
        weight = random.gauss(self.params['w_birth'], self.params['sigma_birth'])
        return weight


    def eat(self, amount_of_fodder_eaten):
        """Eating makes the weight increase by beta*amount of fodder"""
        self.weight += self.params['beta'] * amount_of_fodder_eaten


    def give_birth(self, number_of_animals):
        """Animals can mate under following contidions:
        If an animal gives birth, weight is reduced"""


        prob_birth = min(1, self.params['gamma'] * self.fitness * (number_of_animals - 1))

        if not 0 <= prob_birth <= 1:
            raise ValueError('prob_birth must be in [0, 1] for an animal to give birth')
        else:
            birth_ = random.random() < prob_birth


        if not 0 <= prob_birth <= 1:
            raise ValueError('prob_birth must be in [0, 1] for an animal to give birth')

        if number_of_animals <= 1 and self.weight < (self.params['zeta'] * (self.params['w_birth'] + self.params['sigma_birth'])):
            pass  # no birth
            # return None or break?
        else:
            if self.weight > self.params['xi'] * new_animal_weight:
                new_animal = ??
                self.weight = self.params['xi'] * new_animal_weight
            else:
                pass


    def migrate(self):
        pass

    def ageing(self):
        """Herbivore ages by one year."""
        self.age += 1

    def gain_weight(self):
        """Weight increases when animal eats"""
        self.weight = self.weight

    def lose_weight(self):
        """Every year, the weight of an animal decreases by eta*weight"""
        self.weight = self.params['eta'] * self.weight

    def gain_fitness(self):
        """Fitness is calculated based on age and weight using formula from task description."""

        a_half = self.params["a_half"]
        phi_age = self.params["phi_age"]
        w_half = self.params["w_half"]
        phi_weight = self.params["phi_weight"]

        q_plus = 1 / (1 + math.exp(phi_age * (self.age - a_half) ) )
        q_minus = 1 / (1 + math.exp(phi_weight * (self.weight - w_half) ) )

        if self.weight <= 0:
            self.fitness = 0
        else:
            self.fitness = q_plus * q_minus

        return self.fitness

    def death(self):

        if self.weight == 0:
            return True
        else:
            return random.random() < self.params["omega"] * (1 - self.fitness)