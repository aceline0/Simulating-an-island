import random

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
        self.herbivores = [] # check object type
        self.carnivores = [] # check dict, because animal is dict, if herb, create list with herb, else carn

    def set_population(self, pop_in_cell): # if migrate, if born, this function add to existing list
        """
        Sets a population for given population with the two species. Adds carnivore to carnivore
        population and herbivore to herbivore population.
        :return: population in given cell (location)
        """

        for herbivore in pop_in_cell:
            self.herbivores.append(Herbivore(age=herbivore['age'], weight=herbivore['weight']))
        # for carnivore in pop_in_cell:
        #     self.carnivores.append((Carnivore(age=carnivore['age'], weight=carnivore['weight'])))

# is this method correct? the test passes but dont know if its correct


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
        herbivore_apetite = herbivore.animal_parameters["F"]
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
        self.carnivores = random.shuffle(self.carnivores)

        carnivore_appetite = Carnivore.animal_parameters["F"]
        killed_herbivores = []

        for carnivore in self.carnivores:
            for herbivore in self.herbivores:
                if carnivore_appetite <= carnivore.animal_parameters["F"] and random.random() < p_kill:
                    if appetite + herb.weight > carn.default_parameters["F"]:

                        weight_remaining = carnivore.animal_parameters["F"] - carnivore_appetite

                    carnivore.carnivore_eat(herbivore.weight)

                    killed_herbivores.append(herbivore)
                    self.herbivores
                elif 0 < self.herbivores < herbivore.animal_parameters["F"]:
                    herbivore.herbivore_eat()


            if available_fodder >= herbivore.animal_parameters["F"]:
                herbivore.herbivore_eat(available_fodder)
                fodder -= herbivore.animal_parameters["F"]

        pass


    def giving_birth(self):
        """ Animals can mate under following conditions
        -
        -
        New herbivores are appended to the list.
        """

        newborn_herbivores = []
        newborn_carnivores = []

        n_herb = self.get_num_herbivores()
        for herb in self.herbivores:
            herb.give_birth(n_herb)
            newborn_herbivores.append(herb)
        self.herbivores.extend(newborn_herbivores)

        n_carn = self.get_num_carnivores()
        for carn in self.carnivores:
            carn.give_birth(n_carn)
            newborn_carnivores.append(carn)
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
        :return animal with its new age???????????????
        """
        for herb in self.herbivores:
            herb.ages()

        for carn in self.carnivores:
            carn.ages()


    def weight_loss(self):
        """
        Every year, the weight of an animal decreases.
        :return animal with its new weight????????????????????
        """
        for herb in self.herbivores:
            herb.lose_weight()

        for carn in self.carnivores:
            carn.lose_weight()


    def death(self):
        """
        Remove dying animals.
        :return list with dead animals
        """
        for herbi in self.herbivores[:]:
            if herbi.dies():
                self.herbivores.remove(herbi)

        #def survivors(animal):
         #   return [herbi for herbi in animal if not herbi.death()]

        #self.herbivores = survivors(self.herbivores)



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



