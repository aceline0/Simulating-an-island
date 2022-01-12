"""
This module provides classes implementing herbivores. Animal types are herbivores and carnivores.
Parameters are identical for animal of the same species.
"""

import random
import math

class Animal:
    """
    Implements an animal.
    """

    animal_parameters = {}

    @classmethod
    def set_parameters_a(cls, new_parameters_a):
        """
        Set class parameters.

        Parameters
        ----------
        new_parameters_a : dict
            Legal keys: 'w_birth', 'sigma_birth', 'beta', 'eta',
                           'a_half', 'phi_age', 'w_half', 'phi_weight',
                           'mu', 'gamma', 'zeta', 'xi', 'omega', 'F', 'DeltaPhiMax'

        Raises
        ------
        ValueError, KeyError
        """

        for key in new_parameters_a:
            if key not in cls.animal_parameters:
                raise KeyError('Invalid parameter name: ' + key)
            if key == "DeltaPhiMax":
                if new_parameters_a[key] <= 0:
                    raise ValueError('DeltaPhiMax must be strictly positive.')
            if key == "eta":
                if new_parameters_a[key] <= 1:
                    raise ValueError('eta must be 1 or smaller than one.')
            else:
                cls.animal_parameters.update(new_parameters_a)


        for key in cls.animal_parameters:
            if key in new_parameters_a:
                if new_parameters_a[key] <= 0:
                    raise ValueError('Parameter must be non-negative.')


    def __init__(self, age=0, weight=None, fitness=None):
        """Create animal with age 0."""
        self.age = age
        self.weight = weight
        self.fitness = fitness

        if self.age < 0:
            raise ValueError('Age must be positive')

        if self.weight is None:
            self.weight = self.calc_birth_weight()
        elif weight < 0:
            raise ValueError('Weight must be positive')

        if self.fitness is None:
            self.fitness = self.calculate_fitness()
        elif self.fitness < 0:
            raise ValueError('Fitness must be positive')


    def age_animal(self):
        """Herbivore ages by one year."""
        self.age += 1
        self.calculate_fitness()


    def herbivore_eat(self, available_fodder):
        """Eating makes the weight increase by beta*amount of available_fodder"""

        self.weight += self.animal_parameters["beta"] * available_fodder
        self.fitness = self.calculate_fitness()
        return self.weight


    def calc_prob_to_kill(self, herbivore):

        if self.fitness <= herbivore.fitness:
            probability_to_kill = 0
        elif 0 < self.fitness - herbivore.fitness < self.animal_parameters["DeltaPhiMax"]:
            probability_to_kill = (self.fitness - herbivore.fitness) / self.animal_parameters["DeltaPhiMax"]
        else:
            probability_to_kill = 1

        return random.random() < probability_to_kill


    def carnivore_eat(self, weight_killed_herbivore):
        self.weight += self.animal_parameters["beta"] * weight_killed_herbivore
        self.calculate_fitness()
        return self.weight


    def lose_weight(self):
        """Every year, the weight of an animal decreases by eta*weight"""
        self.weight -= self.animal_parameters["eta"] * self.weight
        self.calculate_fitness()


    def calculate_fitness(self):
        """Fitness is calculated based on age and weight using formula from task description."""

        a_half = self.animal_parameters["a_half"]
        phi_age = self.animal_parameters["phi_age"]
        w_half = self.animal_parameters["w_half"]
        phi_weight = self.animal_parameters["phi_weight"]

        q_plus = 1 / (1 + math.exp(phi_age * (self.age - a_half)))
        q_minus = 1 / (1 + math.exp(phi_weight * (self.weight - w_half)))

        fitness = q_plus * q_minus

        #if not 0 <= prob_birth <= 1:

        return fitness


    def migrate(self):
        probability_of_migrating = self.animal_parameters["mu"] * self.fitness
        return random.random() < probability_of_migrating


    def calc_birth_weight(self):
        """Calculating birth birth_weight Gaussian distribution"""
        birth_weight = random.gauss(self.animal_parameters["w_birth"], self.animal_parameters["sigma_birth"])
        return birth_weight


    def calc_prob_to_birth(self):

        check_prob = (self.animal_parameters["zeta"]
                              * (self.animal_parameters["w_birth"]
                                 + self.animal_parameters["sigma_birth"]))



        return self.weight > check_prob and







    def give_birth(self, number_of_animals_in_cell):
        """Decide whether animal gives birth. Returns True if new animal is born"""

        check_prob = (self.animal_parameters["zeta"]
                      * (self.animal_parameters["w_birth"]
                         + self.animal_parameters["sigma_birth"]))

        if self.weight < check_prob:
            return None

        prob_birth = min(1, self.animal_parameters["gamma"] * self.fitness * (number_of_animals_in_cell - 1))

        if not 0 <= prob_birth <= 1:
            raise ValueError('prob_birth must be in [0, 1] for an animal to give birth')

        if random.random() < prob_birth:
            newborn_weight = self.calc_birth_weight()
            if self.weight - newborn_weight > 0:
                self.weight -= self.animal_parameters["xi"]*newborn_weight
                newborn_baby = self.__init__(age=0, weight=newborn_weight, fitness=None)
                return newborn_baby

            return None


    def dies(self):
        """An animal dies if its weight reaches zero,
        otherwise the probability of dying is omega*(1-fitness)"""

        prob_death = self.animal_parameters["omega"] * (1 - self.fitness)

        if self.weight == 0:
            return True
        else:
            return random.random() < prob_death


class Herbivore(Animal):
    """
    Implements a herbivores indivdual.
    """
    animal_parameters = {
        "w_birth": 8.0,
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

        super().__init__(age, weight, fitness)


class Carnivore(Animal):
    animal_parameters = {
        "w_birth": 6.0,
        "sigma_birth": 1.0,
        "beta": 0.75,
        "eta": 0.125,
        "a_half": 40.0,
        "phi_age": 0.3,
        "w_half": 4.0,
        "phi_weight": 0.4,
        "mu": 0.4,
        "gamma": 0.8,
        "zeta": 3.5,
        "xi": 1.1,
        "omega": 0.8,
        "F": 50.0,
        "DeltaPhiMax": 10.0,
    }

    def __init__(self, age=0, weight=None, fitness=None):

        super().__init__(age, weight, fitness)

    # def carnivore_calculate_prob_to_kill(self):
    #
    #     if Carnivore.calculate_fitness() <= Herbivore.calculate_fitness():
    #         probability_to_kill = 0
    #     elif 0 < (Carnivore.calculate_fitness() - Herbivore.calculate_fitness()) < Carnivore.animal_parameters["DeltaPhiMax"]
    #         probability_to_kill = (Carnivore.calculate_fitness() - Herbivore.calculate_fitness()) / Carnivore.animal_parameters["DeltaPhiMax"]
    #     else
    #         probability_to_kill = 1
    #
    #     return probability_to_kill
