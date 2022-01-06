from .animals import Herbivores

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
        self.animals = [Herbivores() for _ in range(animals)]

    def get_num_animals(self):
        """Return number of animals in one cell."""

        return len(self.animals)


    def herbivore_feeding(self):

        fodder = self.landscape_params["f_max"]

        for herbi in self.animals:
            herbi.gain_weight(Herbivores.animal_params["F"])
            fodder -= Herbivores.animal_params["F"]


    def giving_birth(self):
        """ Animals can mate under following conditions
        -
        -
        - New animals are appended to the list"""
        for herbi in self.animals:
            herbi.give_birth(Lowland.get_num_animals())
            self.weight -= herbi.calc_birth_weight()
            self.animals.extend(newborn)

        # call on give_birth, but how??
        # method runs if give_birth in Herbivores class returns True

        # implement that each animal can only give birthonce pr year/cycle --> create Island.py
        def newborns(pop): # is pop herbi??
            return [Bacteria() for parent in pop if parent.divides()]#where is parent

        self.a_pop.extend(newborns(self.a_pop)) #self.herbi.extend(newborns(self.herbi))
        self.b_pop.extend(newborns(self.b_pop))


        #what i wrote eralier in the day (5.jan)
        if self.weight > self.animal_params['xi'] * new_animal_weight:
            new_animal = ??
            self.weight = self.animal_params['xi'] * new_animal_weight
        else:
            pass

        ###############################################################
        # last code 05.01.2022, kl 19.19
        # if self.weight > self.animal_params['xi'] * new_animal_weight:
        #   new_animal = Herbivores()
        #   self.animals.append(new_animal)

        #set new weight for the animal that gave birth:
        #self.weight = self.animal_params['xi'] * new_animal_weight
        # does only one of the two mating animals lose weight after giving birt??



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



