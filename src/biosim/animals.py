"""
This module provides classes implementing animals. The two species are herbivores and carnivores.
Parameters are identical for animal of the same species.
"""

import random
import math


class Animal:
    """
    An animal can be either herbivore or carnivore.
    """

    animal_parameters = {}

    @classmethod
    def set_parameters_a(cls, new_parameters_a):
        """
        Set class parameters.

        :param new_parameters_a : dict
                                Legal keys are:
                                'w_birth', 'sigma_birth', 'beta', 'eta', 'a_half',
                                'phi_age', 'w_half', 'phi_weight','mu', 'gamma',
                                'zeta', 'xi', 'omega', 'F', 'DeltaPhiMax'
        :raises: ValueError, KeyError
        """
        for key in new_parameters_a:
            if key not in cls.animal_parameters:
                raise KeyError('Invalid parameter name: ' + key)
            if key in new_parameters_a:
                if new_parameters_a[key] < 0:
                    raise ValueError('Parameter must be non-negative.')
            if key == "DeltaPhiMax":
                if new_parameters_a[key] <= 0:
                    raise ValueError('DeltaPhiMax must be strictly positive.')
            if key == "eta":
                if not new_parameters_a[key] <= 1:
                    raise ValueError('eta must be 1 or smaller than one.')
            else:
                cls.animal_parameters.update(new_parameters_a)

    def __init__(self, age=0, weight=None, fitness=None):
        """
        Create animal with age, weight and fitness.
        """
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
        """
        Herbivore ages by one year.
        """
        self.age += 1
        self.calculate_fitness()

    def lose_weight(self):
        """
        Every year, the weight of an animal decreases by eta*weight.
        """
        self.weight -= self.animal_parameters["eta"] * self.weight
        self.fitness = self.calculate_fitness()

    def calculate_fitness(self):
        """
        Fitness is calculated based on age and weight using formula from task description.
        :return: fitness, float between 0 and 1.
        """
        a_half = self.animal_parameters["a_half"]
        phi_age = self.animal_parameters["phi_age"]
        w_half = self.animal_parameters["w_half"]
        phi_weight = self.animal_parameters["phi_weight"]
        try:
            q_plus = 1 / (1 + math.exp(phi_age * (self.age - a_half)))
            q_minus = 1 / (1 + math.exp((-phi_weight) * (self.weight - w_half)))
        except OverflowError:
            print("Overflow")
            print(phi_age, self.age, a_half, phi_weight, self.weight, w_half)

        fitness = q_plus * q_minus
        self.fitness = fitness

        return self.fitness

    def migrate(self):
        """"
        Animals migrate with probability mu*fitness.
        """
        probability_of_migrating = self.animal_parameters["mu"] * self.fitness
        return random.random() < probability_of_migrating

    def calc_birth_weight(self):
        """
        When animals are born, birth weight is calculated from a Gaussian distribution.
        """
        birth_weight = random.gauss(self.animal_parameters["w_birth"], self.animal_parameters["sigma_birth"])
        return birth_weight

    def give_birth(self, number_of_animals_in_cell):
        """
        Decide whether animal gives birth.
        :param: number of animals in the same cell as the animal that might give birth.
        :return: True if new animal is born
        """
        check_weight_demand = (self.animal_parameters["zeta"]
                      * (self.animal_parameters["w_birth"]
                         + self.animal_parameters["sigma_birth"]))
        if self.weight < check_weight_demand:
            return None

        prob_birth = min(1, self.animal_parameters["gamma"] * self.fitness * (number_of_animals_in_cell - 1))
        if not 0 <= prob_birth <= 1:
            raise ValueError('prob_birth must be in [0, 1] for an animal to give birth')

        if random.random() < prob_birth:
            newborn_weight = self.calc_birth_weight()
            if self.weight - newborn_weight > 0:
                self.weight -= self.animal_parameters["xi"] * newborn_weight
                newborn_baby = type(self)(age=0, weight=newborn_weight)
                return newborn_baby
            return None

    def dies(self):
        """
        An animal dies if its weight reaches zero, otherwise the probability of dying is omega*(1-fitness).
        :return: True if animal dies, False if not.
        """
        prob_death = self.animal_parameters["omega"] * (1 - self.fitness)

        if self.weight == 0:
            return True
        else:
            return random.random() < prob_death


class Herbivore(Animal):
    """
    Implements a herbivore individual.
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

    def herbivore_eat(self):
        """
        Eating makes the weight increase by beta*amount of available_fodder.
        :return: updated weight for herbivore that ate.
        """
        self.weight += self.animal_parameters["beta"] * self.animal_parameters["F"]
        self.fitness = self.calculate_fitness()
        return self.weight


class Carnivore(Animal):
    """
    Implements a carnivore individual.
    """
    animal_parameters = {"w_birth": 6.0,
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

    def calc_prob_to_kill(self, herbivore):
        """
        Calculates the probability for a carnivore to kill a herbivore.
        :param herbivore: the herbivore individual that its destiny is calculated.
        :return: True if carnivore kills, False if not
        """
        if self.fitness <= herbivore.fitness:
            probability_to_kill = 0
        elif 0 < self.fitness - herbivore.fitness < self.animal_parameters["DeltaPhiMax"]:
            probability_to_kill = (self.fitness - herbivore.fitness) / self.animal_parameters["DeltaPhiMax"]
        else:
            probability_to_kill = 1

        return random.random() < probability_to_kill

    def carnivore_eat(self, weight_killed_herbivore):
        """
        When a carnivore eats a herbivore, its weight increases.
        :param weight_killed_herbivore: the weight of the killed herbivore.
        :return: updated weight for carnivore that ate.
        """
        self.weight += self.animal_parameters["beta"] * weight_killed_herbivore
        self.fitness = self.calculate_fitness()
        return self.weight
