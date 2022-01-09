from biosim.animals import Herbivore

class Lowland:
    """
    Lowland cell in the landscape. Both herbivores and carnivores can be there. There is more fodder available
    in the lowland cells than in the highland cells.
    """

    landscape_params = {"f_max": 800}
# should location be in the constructure?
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

    def set_population(self, pop_in_cell): # Passed
        for animal in pop_in_cell:
            self.herbivores.append(Herbivore(age=animal['age'], weight=animal['weight']))


    def get_num_animals(self): # Passed
        """Return number of herbivores in one cell."""

        return len(self.herbivores)


    def herbivore_feeding(self):
        """When an animal eats, it gains weight and the amount of fodder shrinks"""

        fodder = self.landscape_params["f_max"]

        for herbi in self.herbivores:
            herbi.gain_weight(Herbivore.animal_params["F"])
            fodder -= Herbivore.animal_params["F"]


    def giving_birth(self):
        """ Animals can mate under following conditions
        -
        -
        New herbivores are appended to the list"""

        newborn_herbivores = []

        for herbi in self.herbivores:
            herbi.give_birth(Lowland.get_num_animals())
            newborn_herbivores.append(herbi)

        self.herbivores.extend(newborn_herbivores)

    def migration(self):
        """Add migrating animals to list"""
        migrating_herbivores = []

        for herbivore in self.herbivores:
            if herbivore.migrate() is True:
                migrating_herbivores.append(herbivore)


    def aging(self):
        """Age all herbivores in dish by one cycle."""
        for herbi in self.herbivores:
            herbi.ages()

    def weight_loss(self):
        """Every year, the weight of an animal decreases"""
        for herbi in self.herbivores:
            herbi.lose_weight()

    def death(self):
        """Remove dying Herbivore."""

        for herbi in self.herbivores[:]:
            if herbi.dies():
                self.herbivores.remove(herbi)

        #def survivors(animal):
         #   return [herbi for herbi in animal if not herbi.death()]

        #self.herbivores = survivors(self.herbivores)





