from biosim.landscape import Lowland, Highland, Desert, Water
import random

# letter is a class instance, then match with x and y, two for loops (one for rows, one for columns)
class Island:
    """Class for the island, provides information about the landscape types the island contains, where these are
     and this class creates the island.
    """
    def __init__(self, geogr_input):
        self.geogr = geogr_input
        self.island_with_coordinates = self.map_with_coordinates()
        self.island_with_landscape = self.map_with_landscape()
        self.cycle = 0

    def map_with_coordinates(self):
        """Returns a dictionary, key: lowland (landscape) and value: coordinates"""
        island_coord_and_landscape = {}
        lines = self.geogr.splitlines()

        for i in range(len(lines)):
            for j in range(len(lines[i])):
                island_coord_and_landscape[(i + 1, j + 1)] = [character for character in lines[i]][j]

        return island_coord_and_landscape

    def map_with_landscape(self):
        """Takes the values from island_geography, returns map with corresponding landscape class"""
        map_with_landscape = {}
        island_geo = self.map_with_coordinates()

        for key in island_geo:
            if island_geo[key] == 'L':
                map_with_landscape[key] = Lowland()
            if island_geo[key] == 'H':
                map_with_landscape[key] = Highland()
            if island_geo[key] == 'D':
                map_with_landscape[key] = Desert()
            if island_geo[key] == 'W':
                map_with_landscape[key] = Water()

        return map_with_landscape

    def annual_cycle(self):
        # """Update all landscape by one cycle"""
        # island_geo = self.map_with_coordinates()
        # all_positions = island_geo.keys()
        # for island in all_positions:
        pass

    def count_cycles(self):
        self.cycle += 1

    def num_animals_in_cell(self, coord):
        num_herbivores_in_cell = self.island_with_landscape[coord].get_num_herbivores()
        num_carnivores_in_cell = self.island_with_landscape[coord].get_num_carnivores()

        return num_herbivores_in_cell, num_carnivores_in_cell

    def set_pop_in_location(self, pop):

        for animal in pop:
            pop = animal["pop"]
            loc = animal["loc"]
            self.island_with_landscape[loc].set_population(pop)

    def age_the_animals(self):
        # for animal in self.landscape
        #     animal.aging += 1
        pass

    def feed_the_animal(self):
        # call on herbivore_feeding from Lowland
        pass

    def weight_loss(self):
        for animals in self.total:
            animals.aging()

    @staticmethod
    def find_random_neighbour_cell(coordinate):
        """Find which cell each migrating animal will move to"""
        x = coordinate[1]
        y = coordinate[0]

        neighbour_cells = [(y + 1,     x), (y - 1, x),
                           (y,     x + 1), (y,     x - 1)]

        random_neighbour_cell = random.choice(neighbour_cells)
        return random_neighbour_cell

    def move_animal(self, curren_position):
        #target_cell = self.find_random_neighbour_cell(curren_position)

        herbivores_wants_to_move = self.island_with_landscape[curren_position].migrate_herbivores()
        for herbivore in herbivores_wants_to_move:
            target_cell = self.find_random_neighbour_cell(curren_position)
            if self.island_with_landscape[target_cell].landscape_type != 'W':
                self.island_with_landscape[target_cell].herbivores.append(herbivore)
                self.island_with_landscape[curren_position].herbivores.remove(herbivore)

        carnivores_wants_to_move = self.island_with_landscape[curren_position].migrate_carnivores()
        for carnivore in carnivores_wants_to_move:
            target_cell = self.find_random_neighbour_cell(curren_position)
            if self.island_with_landscape[target_cell].landscape_type != 'W':
                self.island_with_landscape[target_cell].carnivores.append(carnivore)
                self.island_with_landscape[curren_position].carnivores.remove(carnivore)

    def procreate(self):
        pass
