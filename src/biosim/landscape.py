import random
import matplotlib.pyplot as plt
import numpy as np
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
                herbivore.herbivore_eat(available_fodder)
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
                if appetite <= max_carn_appetite and carnivore.calc_prob_to_kill(herbivore) is True:
                    if appetite + herbivore.weight > max_carn_appetite:
                        weight_eaten_remaining_herbivore = max_carn_appetite - appetite
                        appetite += weight_eaten_remaining_herbivore
                        carnivore.carnivore_eat(weight_eaten_remaining_herbivore)
                        killed_herbivores.append(herbivore)
                    else:
                        carnivore.carnivore_eat(herbivore.weight)
                        appetite += herbivore.weight
                        killed_herbivores.append(herbivore)

            self.herbivores = [herbi for herbi in self.herbivores if not killed_herbivores]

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
            herbivore.give_birth(n_herb)
            newborn_herbivores.append(herbivore)
        self.herbivores.extend(newborn_herbivores)

        n_carn = self.get_num_carnivores()
        for carnivore in self.carnivores:
            carnivore.give_birth(n_carn)
            newborn_carnivores.append(carnivore)
        self.carnivores.extend(newborn_carnivores)

    def migration(self):
        """
        Add migrating animals to list.
        :return list with migrating herbivores
        """
        # migrating_herbivores = []
        #
        # for herbivore in self.herbivores:
        #     if herbivore.migrate() is True:
        #         migrating_herbivores.append(herbivore)
        pass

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
        for herbi in self.herbivores[:]:
            if herbi.dies():
                self.herbivores.remove(herbi)

        # def survivors(animal):
        #   return [herbi for herbi in animal if not herbi.death()]

        # self.herbivores = survivors(self.herbivores)


class Lowland(Landscape):
    """
    Subclass of Landscape.
    Provides large amounts of fodder.
    """
    landscape_parameters = {'f_max': 20}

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


# ini_herbs = [{'species': 'Herbivore', 'age': 5, 'weight': 10} for _ in range(150)]
#
# ini_carns = [{'species': 'Carnivore', 'age': 5, 'weight': 50} for _ in range(40)]
#
# lowland = Lowland()
# lowland.set_population(ini_herbs)
# lowland.set_population(ini_carns)
# num_herbivores = []
# num_carnivores = []
#
# for i in range(10):
#     num_herbivores.append(lowland.get_num_herbivores())
#     num_carnivores.append(lowland.get_num_carnivores())
#     lowland.herbivore_feeding()
#     lowland.carnivore_feeding()
#     lowland.giving_birth()
#     lowland.aging()
#     lowland.weight_loss()
#     lowland.death()
#
#
# print(num_herbivores)
# print(num_carnivores)
#
# plt.figure(1)
# plt.title("Plot Antall dyr")
# plt.plot(num_herbivores,  label='Herbivores')
# plt.plot(num_carnivores,  label='Carnivores')
# # plt.plot(antall_totalt,  label='Totalt amount of animals')
# plt.xlabel('År')
# plt.ylabel('Antall dyr')
# plt.legend(loc='lower right')
# plt.rcParams["figure.figsize"] = 15, 10
# plt.grid()
# plt.show()
