from biosim.landscape import Lowland, Highland, Desert, Water

# letter is a class instance, then match with x and y, two for loops (one for rows, one for columns)
class Island:
    """..."""
    def __init__(self, geogr):
        self.geogr = geogr



    def annual_cycle(self):
        """Update all landscape by one cycle"""
        # for loop
        # call on aging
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
        for animal in migrating_herbivores:
            if random_neighbour_cell.values() != 'W':
                a_list_with_animals_mooving_to_the_cell.append(animal)
    # how do i refer to list in migration method in Lowland (line 60 in landscape)
    # should there be more methods in landscape before this method can work?



    def procreate(self):
        pass

