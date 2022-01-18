"""
This module provides a class which implements an island.
The island consists of four different landscape types.
"""

from biosim.landscape import Lowland, Highland, Desert, Water
import random

class Island:
    """
    Class for the island, provides information about the landscape types the island contains, where these are
    and this class creates the island.
    """
    landscapes = {"W": Water, "D": Desert, "H": Highland, "L": Lowland}

    def __init__(self, geogr_input):
        self.geogr = geogr_input
        self.island_with_coordinates = self.map_with_coordinates()
        self.island_with_landscape = self.map_with_landscape()
        self.x_axis = None
        self.y_axis = None
        self.cycle = 0

    def get_len_x(self):
        """
        Get the length of the map's x-axis.
        :return: int, length
        """
        lines = self.geogr.splitlines()
        x_axis = len(lines)
        return x_axis

    def get_len_y(self):
        """
        Get the length of the map's y-axis.
        :return: int, length
        """
        lines = self.geogr.splitlines()
        y_axis = len(lines)
        return y_axis

    def map_with_coordinates(self):
        """
        Makes an island map as a dictionary with each letter as keys
        :return: dictionary
                Legal keys: 'L', 'H', 'D', 'W' and value coordinates
                Values: Two-element tuple representing coordinates
        """
        island_coord_and_landscape = {}
        lines = self.geogr.splitlines()

        self.lines = self.geogr.splitlines()
        for cell in range(len(self.lines)):
            if self.lines[cell][-1] != "W":
                raise ValueError("Island must be surrounded by water")
            elif self.lines[cell][0] != "W":
                raise ValueError("Island must be surrounded by water")

        for line in self.lines:
            for letter in line:
                if letter not in self.landscapes:
                    raise ValueError("Invalid lanscape type")

        for line in self.lines:
            if len(self.lines[0]) != len(line):
                raise ValueError("All the lines in the island map must have the same length")

        for i in range(len(lines)):
            for j in range(len(lines[i])):
                island_coord_and_landscape[(i + 1, j + 1)] = [character for character in lines[i]][j]

        return island_coord_and_landscape

    def map_with_landscape(self):
        """
        Takes the values from island_geography, returns map with corresponding landscape class.
        """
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
        """
        Update all landscape by one cycle.
        """
        for cell_coord in self.island_with_landscape:
            self.island_with_landscape[cell_coord].herbivore_feeding()
            self.island_with_landscape[cell_coord].carnivore_feeding()
            self.island_with_landscape[cell_coord].giving_birth()
        for cell_coord in self.island_with_landscape:
            self.move_animal(cell_coord)
        for cell_coord in self.island_with_landscape:
            self.island_with_landscape[cell_coord].aging()
            self.island_with_landscape[cell_coord].weight_loss()
            self.island_with_landscape[cell_coord].death()
            self.get_num_animals_year()
        self.count_cycles()


    def count_cycles(self):
        """
        Count the number of cycles.
        """
        self.cycle += 1

    def get_num_herbivores_year(self):
        """
        Count the number of herbivores at the island.
        """
        num_herbivores_year = 0
        for cell in self.island_with_landscape:
            num_herbivores_year += self.island_with_landscape[cell].get_num_herbivores()
        return num_herbivores_year

    def get_num_carnivores_year(self):
        """
        Count the number of carnivores at the island.
        """
        num_carnivores_year = 0
        for cell in self.island_with_landscape:
            num_carnivores_year += self.island_with_landscape[cell].get_num_carnivores()
        return num_carnivores_year

    def get_num_animals_year(self):
        """
        Count all animals at the island.
        :return: number of animals
        """
        return self.get_num_herbivores_year() + self.get_num_carnivores_year()

    def set_pop_in_location(self, pop):
        """
        Sets a population in specified location.
        :param: list with dictionaries specifying location and population
        Legal keys: "loc" with tuple value
                    "pop" with a list with dictionaries
                    Legal keys: "species", "age", "weight"
        """
        for animal in pop:
            pop = animal["pop"]
            loc = animal["loc"]
            self.island_with_landscape[loc].set_population(pop)

    def age_histogram_data_herbivores(self):
        """
        Age data for visualization.
        :return: list with age data for herbivores in one year.
        """
        age_herbivores = []
        for cells in self.island_with_landscape:
            landscape = self.island_with_landscape[cells]
            for herbivore in landscape.herbivores:
                age_herbivores.append(herbivore.age)
        return age_herbivores

    def age_histogram_data_carnivores(self):
        """
        Age data for visualization.
        :return: list with age data for carnivores in one year.
        """
        age_carnivores = []
        for cells in self.island_with_landscape:
            landscape = self.island_with_landscape[cells]
            for carnivore in landscape.carnivores:
                age_carnivores.append(carnivore.age)
        return age_carnivores

    def weight_histogram_data_herbivores(self):
        """
        Weight data for visualization.
        :return: list with weight data for herbivores in one year.
        """
        weight_herbivores = []
        for cells in self.island_with_landscape:
            landscape = self.island_with_landscape[cells]
            for herbivore in landscape.herbivores:
                weight_herbivores.append(herbivore.weight)
        return weight_herbivores

    def weight_histogram_data_carnivores(self):
        """
        Weight data for visualization.
        :return: list with weight data for carnivores in one year.
        """
        weight_carnivores = []
        for cells in self.island_with_landscape:
            landscape = self.island_with_landscape[cells]
            for carnivore in landscape.carnivores:
                weight_carnivores.append(carnivore.weight)
        return weight_carnivores

    @staticmethod
    def find_random_neighbour_cell(coordinate):
        """
        Find which cell each migrating animal wants to move to.
        :param: current position
        :return: the cell migrating animal wants to move to
        """
        x = coordinate[1]
        y = coordinate[0]

        neighbour_cells = [(y + 1,     x), (y - 1, x),
                           (y,     x + 1), (y,     x - 1)]

        random_neighbour_cell = random.choice(neighbour_cells)
        return random_neighbour_cell

    def move_animal(self, current_position):
        """
        Adds animal to one of the neighbour cell and removes it from current cell.
        :param current_position: the coordinate of the animals current position.
        :return: updated island
        """
        herbivores_wants_to_move = self.island_with_landscape[current_position].migrate_herbivores()
        for herbivore in herbivores_wants_to_move:
            target_cell = self.find_random_neighbour_cell(current_position)
            if self.island_with_landscape[target_cell].landscape_type != 'W':
                self.island_with_landscape[target_cell].herbivores.append(herbivore)
                self.island_with_landscape[current_position].herbivores.remove(herbivore)

        carnivores_wants_to_move = self.island_with_landscape[current_position].migrate_carnivores()
        for carnivore in carnivores_wants_to_move:
            target_cell = self.find_random_neighbour_cell(current_position)
            if self.island_with_landscape[target_cell].landscape_type != 'W':
                self.island_with_landscape[target_cell].carnivores.append(carnivore)
                self.island_with_landscape[current_position].carnivores.remove(carnivore)