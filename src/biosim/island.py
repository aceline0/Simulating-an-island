from biosim.landscape import Lowland, Highland, Desert, Water


# letter is a class instance, then match with x and y, two for loops (one for rows, one for columns)
class Island:
    """Class for the island, provides information about the landscape types the island contains, where these are
     and this class creates the island.
    """
    def __init__(self, geogr):
        self.geogr = geogr
        self.map_with_landscape = self.create_map_with_landscape()
        self.cycle = 0


    def map_size(self, geogr):
        return [len(self.geogr.splitlines()), len(self.geogr.splitlines()[0])]


    def create_coordinates_for_map(self, geogr):
        """Returns a dictionary, key: lowland (landscape) and value: coordinates"""
        island_coord_and_landscape = {}
        lines = self.geogr.splitlines()

        for i in range(len(lines)):
            for j in range(len(lines[i])):
                island_coord_and_landscape[(i + 1, j + 1)] = [character for character in lines[i]][j]

        return island_coord_and_landscape


    def create_map_with_landscape(self, island_geo):
        """Takes the values from island_geograpy, returns map with corresponding landscape class"""
        map_with_landscape = {}
        island_geo = self.create_coordinates_for_map()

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
        """Update all landscape by one cycle"""
        island_geo = self.create_coordinates_for_map()
        all_positions = island_geo.keys()
        for island in all_positions:
            pass


    def count_cycles(self):
        pass


    def counting_animals_in_pop(self):
        return len(self.herbivores)
        # len(self.herbivores + self.carnivores)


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
        for animals in self.total:
            animals.aging()


    def find_cell(self, cell_position):
        """Find which cell each migrating animal will move to"""
        x = cell_position[1]
        y = cell_position[0]
        # cell_position is the key (containing a tuple) in the data structure (dict) for representing cells that forms the island

        neighbour_cells = [(y + 1,     x), (y - 1, x),
                           (y,     x + 1), (y,      - 1)]
        random_neighbour_cell = random.choice(neighbour_cells)
        return random_neighbour_cell


    def move_animal(self):
        for coordinate in self.island_with_landscape_properties:
            target_cell = self.find_cell(cell_position)

            moving_herbi
            for animal in migrating_herbivores:
                if random_neighbour_cell.values() != 'W':
                    a_list_with_animals_mooving_to_the_cell.append(animal)
                # how do i refer to list in migration method in Lowland (line 60 in landscape)
                # should there be more methods in landscape before this method can work?



    def procreate(self):
        pass

