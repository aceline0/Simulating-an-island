from .landscape import Lowland

class Island:
    """..."""
    def __init__(self, geogr, years):
        self.geogr = geogr
        self.years = years


    def annual_cycle():
        #call on aging: Lowland.aging()
        pass


    def count_cycles(self):
        pass


    def counting_animals_in_pop(self):
        return len(self.herbivores)
        # len(self.herbivores + self.carnivores)

    def create_coordinates_for_map(self, geogr):
        """Returns a dictionary, key: lowland (landscape) and value: coordinates"""
        pass

    def set_pop_in_location(self):
        pass


    def age_the_animals(self):
        # for animal in self.landscape
        #     animal.aging += 1
        pass


    def feed_the_animal(self):
        # call on herbivore_feeding from Lowland
        pass


    def weight_loss(self):
        pass


    def move_animal(self):
        pass



    def procreate(self):
        pass

