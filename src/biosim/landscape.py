from .animals import Herbivore

class Lowland:
    """
    Lowland cell in the landscape. Both herbivores and carnivores can be there. There is more fodder available
    in the lowland cells than in the highland cells.
    """

    landscape_params = {"f_max": 800}

    def __init__(self, fodder, animals):
        """
               Parameters
               ----------
               fodder : int
                   Amount of food available in the cell
               animals : int
                   Number of animals in the cell
               """
        self.fodder = fodder
        self.animals = [Herbivore() for _ in range(animals)]

    def set_population(self, pop_in_cell):
        for animal in pop_in_cell:
            self.animals.append(Herbivore(age=animal['age'], weight=animal['weight']))


    def get_num_animals(self):
        """Return number of animals in one cell."""

        return len(self.animals)


    def herbivore_feeding(self):
        """When an animal eats, it gains weight and the amount of fodder shrinks"""

        fodder = self.landscape_params["f_max"]

        for herbi in self.animals:
            herbi.gain_weight(Herbivore.animal_params["F"])
            fodder -= Herbivore.animal_params["F"]


    def giving_birth(self):
        """ Animals can mate under following conditions
        -
        -
        New animals are appended to the list"""

        newborn_herbivores = []

        for herbi in self.animals:
            herbi.give_birth(Lowland.get_num_animals())
            newborn_herbivores.append(herbi)

        self.animals.extend(newborn_herbivores)

    def migration(self):
        pass

    def aging(self):
        """Age all herbivores in dish by one cycle."""
        for herbi in self.animals:
            herbi.ages()

    def weight_loss(self):
        """Every year, the weight of an animal decreases"""
        for herbi in self.animals:
            herbi.lose_weight()

    def death(self):
        """Remove dying bacteria."""

        def survivors(pop):
            return [herbi for herbi in pop if not herbi.death()]

        self.animals = survivors(self.animals)



