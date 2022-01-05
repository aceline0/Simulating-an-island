from .animals import Herbivores

class Lowland(object):
    """
    Lowland cell in the landscape. Both herbivores and carnivores can be there. There is more fodder available
    in the lowland cells than in the highland cells.
    """

    parameters = {"f_max": 800}

    def __init__(self, fodder, animals):
        """
               Parameters
               ----------
               fodder : int
                   Amount of food available in the cell
               animals : int
                   Number of animals in the cell
               """
        self.fodder = 0
        self.animals = [[Herbivores() for _ in range(animals)]]

    def get_num_animals(self):
        """Return number of animals in one cell."""

        return len(self.animals)

    def growth_of_fodder(self): # New fodder for every year
        self.fodder = self.parameters["f_max"]

    def aging(self):
        """Age all bacteria in dish by one cycle."""

        for bact in itertools.chain(self.a_pop, self.b_pop):
            bact.ages()


