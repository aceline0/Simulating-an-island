import random
import matplotlib.pyplot as plt
import numpy as np
import scipy as sp
import textwrap

from biosim.animals import Herbivore, Carnivore


class Landscape:
    """
    Parent class for all the landscape types; lowland, highland, desert and water.
    """
    landscape_type = None
    landscape_parameters = {}

    @classmethod
    def set_parameters_l(cls, new_parameters_l):
        """
        Class method that sets parameters that apply to all members of the Landscape class.
        Updates the parameters.
        """
        for key in new_parameters_l:
            if key not in cls.landscape_parameters:
                raise KeyError('Invalid parameter name')
            else:
                cls.landscape_parameters[key] = new_parameters_l[key]

    def __init__(self):
        """
               Parameters
               ----------
               fodder : int
                   Amount of food available in the cell
               herbivores : int
                   Number of herbivores in the cell
               """
        self.fodder = self.landscape_parameters['f_max']
        self.herbivores = []  # check object type
        self.carnivores = []  # check dict, because animal is dict, if herb, create list with herb, else carn

    def set_population(self, ini_population):  # if migrate, if born, this function add to existing list
        """
        Sets a population for given population with the two species. Adds carnivore to carnivore
        population and herbivore to herbivore population.
        :return: population in given cell (location)
        """
        for herbivore in ini_population:
            if herbivore["species"] == "Herbivore":
                self.herbivores.append(Herbivore(age=herbivore['age'], weight=herbivore['weight']))

        for carnivore in ini_population:
            if carnivore["species"] == "Carnivore":
                self.carnivores.append((Carnivore(age=carnivore['age'], weight=carnivore['weight'])))

    def get_num_herbivores(self):
        """
        :return: number of herbivores in one cell.
        """
        return len(self.herbivores)

    def get_num_carnivores(self):
        """
        Return number of carnivores in one cell.
        """
        return len(self.carnivores)

    def herbivore_feeding(self):
        """
        When herbivore eats, it gains weight and the amount of available_fodder shrinks.
        :return: amount of food left in cell
        """
        available_fodder = self.landscape_parameters['f_max']
        herbivore_apetite = Herbivore.animal_parameters["F"]
        herbivores_sorted = sorted(self.herbivores, key=lambda x: x.fitness)

        for herbivore in herbivores_sorted:
            if available_fodder >= herbivore_apetite:
                herbivore.herbivore_eat()
                available_fodder -= herbivore_apetite
            elif 0 < available_fodder < herbivore_apetite:
                herbivore.herbivore_eat()

    def carnivore_feeding(self):
        """When a carnivore eats, ...
        """
        self.herbivores = sorted(self.herbivores, key=lambda x: x.fitness)
        random.shuffle(self.carnivores)

        max_carn_appetite = Carnivore.animal_parameters["F"]

        for carnivore in self.carnivores:
            appetite = 0
            killed_herbivores = []
            for herbivore in self.herbivores:
                if appetite < max_carn_appetite and carnivore.calc_prob_to_kill(herbivore):
                    if appetite + herbivore.weight > max_carn_appetite:
                        weight_eaten_remaining_herbivore = max_carn_appetite - appetite
                        appetite += weight_eaten_remaining_herbivore
                        carnivore.carnivore_eat(weight_eaten_remaining_herbivore)
                        killed_herbivores.append(herbivore)
                    else:
                        carnivore.carnivore_eat(herbivore.weight)
                        appetite += herbivore.weight
                        killed_herbivores.append(herbivore)

            self.herbivores = [herbi for herbi in self.herbivores if herbi not in killed_herbivores]

    def giving_birth(self):
        """ Animals can mate under following conditions
        -
        -
        New herbivores are appended to the list.
        """

        newborn_herbivores = []
        newborn_carnivores = []

        n_herb = self.get_num_herbivores()
        for herbivore in self.herbivores:
            newborn_herbivore_baby = herbivore.give_birth(n_herb)
            if newborn_herbivore_baby is not None:
                newborn_herbivores.append(newborn_herbivore_baby)
        self.herbivores.extend(newborn_herbivores)

        n_carn = self.get_num_carnivores()
        for carnivore in self.carnivores:
            newborn_carnivore_baby = carnivore.give_birth(n_carn)
            if newborn_carnivore_baby is not None:
                newborn_carnivores.append(newborn_carnivore_baby)
        self.carnivores.extend(newborn_carnivores)

    def migrate_herbivores(self):
        """
        Add migrating animals to list.
        :return list with migrating herbivores
        """

        herbivores_wants_to_move = []

        for herbivore in self.herbivores:
            if herbivore.migrate():
                herbivores_wants_to_move.append(herbivore)

        return herbivores_wants_to_move

    def migrate_carnivores(self):

        carnivores_wants_to_move = []

        for carnivore in self.carnivores:
            if carnivore.migrate():
                carnivores_wants_to_move.append(carnivore)

        return carnivores_wants_to_move


        # Remove this animal from cell it migrates from. Add it to the new cell.
        # Find the naborcells, the island knows this.
        # Cell wants to know its neighbours, ask the island, witch neighbours
        # island sends a list with neighbours that the cell has
        # In the cell we can pick one of those, lets say we pick one dest
        # The current cell would say to the target cell: take this animal
        # The destination cell would add it to its population
        # If that cell is water, the water cell should refuse to take in the animal

    def aging(self):
        """
        Age all animals age by one cycle/year.
        :return animal with its new age?
        """
        for herbivore in self.herbivores:
            herbivore.age_animal()

        for carnivore in self.carnivores:
            carnivore.age_animal()

    def weight_loss(self):
        """
        Every year, the weight of an animal decreases.
        :return animal with its new weight????????????????????
        """
        for herbivore in self.herbivores:
            herbivore.lose_weight()

        for carnivore in self.carnivores:
            carnivore.lose_weight()

    def death(self):
        """
        Remove dying animals.
        :return list with dead animals
        """
        for herbi in self.herbivores:
            if herbi.dies():
                self.herbivores.remove(herbi)

        for carni in self.carnivores:
            if carni.dies():
                self.carnivores.remove(carni)


class Lowland(Landscape):
    """
    Subclass of Landscape.
    Provides large amounts of fodder.
    """
    landscape_parameters = {'f_max': 800}

    landscape_type = 'L'


class Highland(Landscape):
    """
    Subclass of Landscape.
    Provides a limited amount of fodder.
    """
    landscape_parameters = {'f_max': 300}

    landscape_type = 'H'


class Desert(Landscape):
    """
    Subclass of Landscape.
    Does not provide fodder, but carnivores still hunt here
    """
    landscape_parameters = {'f_max': 0}

    landscape_type = 'D'


class Water(Landscape):
    """
    Subclass of Landscape.
    Impassible for both species.
    """
    landscape_parameters = {'f_max': 0}

    landscape_type = 'W'
