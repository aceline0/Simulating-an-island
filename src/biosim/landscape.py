from biosim.animals import Herbivore

class Landscape:
    """
    Parent class for all the landscape types; lowland, highland, desert and water.
    """
    landscape_type = None
    landscape_params = {'f_max': 800}

    @classmethod
    def set_parameters_l(cls, new_parameters_l):
        """
        Class method that sets parameters that apply to all members of the Landscape class.
        Updates the parameters.
        """
        for key in new_parameters_l:
            if key not in cls.landscape_params:
                raise KeyError('Invalid parameter name')
            else:
                cls.landscape_params[key] = new_parameters_l[key]

    def __init__(self, fodder, herbivores):
        """
               Parameters
               ----------
               fodder : int
                   Amount of food available in the cell
               herbivores : int
                   Number of herbivores in the cell
               """
        self.fodder = fodder
        self.herbivores = []  #[Herbivore() for _ in range(herbivores)]
        self.carnivores = []

    def set_population(self, pop_in_cell): # Passed
        """
        Sets a population for given population with the two species. Adds carnivore to carnivore
        population and herbivore to herbivore population.
        """
        for herbivore in pop_in_cell:
            self.herbivores.append(Herbivore(age=herbivore['age'], weight=herbivore['weight']))
        for carnivore in pop_in_cell:
            self.carnivores.append((Carnivore(age=carnivore['age'], weight=carnivore['weight'])))


    def get_num_animals(self): # Passed
        """
        Return number of herbivores in one cell.
        """
        return len(self.herbivores + self.carnivores)


    def herbivore_feeding(self):
        """
        When herbivore eats, it gains weight and the amount of fodder shrinks.
        """
        fodder = self.landscape_params['f_max']

        for herb in self.herbivores:
            herb.gain_weight(Herbivore.animal_params['F'])
            fodder -= Herbivore.animal_params['F']


    def carnivore_feeding(self):
        """When a carnivore eats, ...
        """
        if carn_eats == True:
            for carn in list_with_carn_that_eats:
                carn.gain_weight()
                carn.fitness()


    def giving_birth(self):
        """ Animals can mate under following conditions
        -
        -
        New herbivores are appended to the list.
        """

        newborn_herbivores = []
        newborn_carnivores = []

        for herb in self.herbivores:
            herb.give_birth(Landscape.get_num_animals())
            newborn_herbivores.append(herb)
        self.herbivores.extend(newborn_herbivores)

        for carn in self.carnivores:
            carn.give_birth(Landscape.get_num_animals())
            newborn_carnivores.append((carn))
        self.carnivores.extend(newborn_carnivores)


    def migration(self):
        """
        Add migrating animals to list.
        """
        migrating_herbivores = []

        for herbivore in self.herbivores:
            if herbivore.migrate() is True:
                migrating_herbivores.append(herbivore)


    def aging(self):
        """
        Age all animals in cell(??) by one cycle/year.
        """
        for herb in self.herbivores:
            herb.ages()

        for carn in self.carnivores:
            carn.ages()


    def weight_loss(self):
        """
        Every year, the weight of an animal decreases.
        """
        for herb in self.herbivores:
            herb.lose_weight()

        for carn in self.carnivores:
            carn.lose_weight()


    def death(self):
        """
        Remove dying animals.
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
    landscape_type = 'L'


class Highland(Landscape):
    """
    Subclass of Landscape.
    Provides a limited amount of fodder.
    """
    landscape_type = 'H'


class Desert(Landscape):
    """
    Subclass of Landscape.
    Does not provide fodder, but carnivores still hunt here
    """
    landscape_type = 'D'


class Water(Landscape):
    """
    Subclass of Landscape.
    Impassible for both species.
    """
    landscape_type = 'W'



