"""
Template for BioSim class.
"""

# The material in this file is licensed under the BSD 3-clause license
# https://opensource.org/licenses/BSD-3-Clause
# (C) Copyright 2021 Hans Ekkehard Plesser / NMBU

from biosim.animals import Herbivore, Carnivore
from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.island import Island
from biosim.visualization import Visualization
import random

class BioSim:
    def __init__(self, island_map, ini_pop, seed,
                 vis_years=1, ymax_animals=None, cmax_animals=None, hist_specs=None,
                 img_dir=None, img_base=None, img_fmt='png', img_years=None,
                 log_file=None):

        """
        :param island_map: Multi-line string specifying island geography
        :param ini_pop: List of dictionaries specifying initial population
        :param seed: Integer used as random number seed
        :param ymax_animals: Number specifying y-axis limit for graph showing animal numbers
        :param cmax_animals: Dict specifying color-code limits for animal densities
        :param hist_specs: Specifications for histograms, see below
        :param vis_years: years between visualization updates (if 0, disable graphics)
        :param img_dir: String with path to directory for figures
        :param img_base: String with beginning of file name for figures
        :param img_fmt: String with file type for figures, e.g. 'png'
        :param img_years: years between visualizations saved to files (default: vis_years)
        :param log_file: If given, write animal counts to this file

        If ymax_animals is None, the y-axis limit should be adjusted automatically.
        If cmax_animals is None, sensible, fixed default values should be used.
        cmax_animals is a dict mapping species names to numbers, e.g.,
           {'Herbivore': 50, 'Carnivore': 20}

        hist_specs is a dictionary with one entry per property for which a histogram shall be shown.
        For each property, a dictionary providing the maximum value and the bin width must be
        given, e.g.,
            {'weight': {'max': 80, 'delta': 2}, 'fitness': {'max': 1.0, 'delta': 0.05}}
        Permitted properties are 'weight', 'age', 'fitness'.

        If img_dir is None, no figures are written to file. Filenames are formed as

            f'{os.path.join(img_dir, img_base}_{img_number:05d}.{img_fmt}'

        where img_number are consecutive image numbers starting from 0.

        img_dir and img_base must either be both None or both strings.
        """
        self.island_map = island_map
        self.island = Island(self.island_map)
        random.seed(seed)
        self.ymax_animals = ymax_animals
        self.cmax_animals = cmax_animals
        self.hist_specs = hist_specs

        # properties that were not added in template:
        self.vis = Visualization(self.island)
        self.add_population(ini_pop)
        self.vis_years = vis_years

        if ymax_animals is None:
            self.ymax_animals = 40000
        else:
            self.ymax_animals = ymax_animals

        if cmax_animals is None:
            self.cmax_animals = {200}
        else:
            self.cmax_animals = cmax_animals

        if hist_specs is None:
            self.hist_specs = {'weight': {'max': 80, 'delta': 2},
                               'fitness': {'max': 1.0, 'delta': 0.05}}
        else:
           self.hist_specs = hist_specs

        if img_dir is None:
            pass
        else:
            self.img_dir = img_dir


        self._year = 0
        self._final_year = None

    def set_animal_parameters(self, species, params):
        """
        Set parameters for animal species.

        :param species: String, name of animal species
        :param params: Dict with valid parameter specification for species
        """
        if species == "Herbivores":
            Herbivore.set_parameters_a(params)

        if species == "Carnivores":
            Carnivore.set_parameters_a(params)

    def set_landscape_parameters(self, landscape, params):
        """
        Set parameters for landscape type.

        :param landscape: String, code letter for landscape
        :param params: Dict with valid parameter specification for landscape
        """
        if landscape == "L":
            Lowland.set_parameters_l(params)
        if landscape == "H":
            Highland.set_parameters_l(params)
        if landscape == "D":
            Desert.set_parameters_l(params)
        if landscape == "W":
            Water.set_parameters_l(params)

    def simulate(self, num_years, vis_years=1, img_years=None):
        """
        Run simulation while visualizing the result.

        :param num_years: number of years to simulate
        """
        self.vis.set_up()
        self.vis.visualize_island(self.island_map)

        for _ in range(num_years):
            print("Herbivores: {}, Carnivores: {}, Total: {}, Year: {}"
                  .format(self.island.get_num_herbivores_year(), self.island.get_num_carnivores_year(),
                          self.island.get_num_animals_year(), self.island.count_cycles()))
            self.vis.herbivore_heat_map(self.num_herbivores_per_cell)
            self.island.annual_cycle()

    def add_population(self, population):
        """
        Add a population to the island

        :param population: List of dictionaries specifying population
        """
        self.island.set_pop_in_location(population)

    @property
    def year(self):
        """Last year simulated."""
        return self.island.cycle

    @property
    def num_animals(self):
        """Total number of animals on island."""
        return self.island.get_num_animals_year()

    @property
    def num_herbivores(self):
        """Total number of animals on island."""
        return self.island.get_num_herbivores_year()

    @property
    def num_carnivores(self):
        """Total number of animals on island."""
        return self.island.get_num_carnivores_year()

    @property
    def num_herbivores_per_cell(self):
        num_herbivores_nested = []

        for x in range(self.length_x):
            num_herbivores_nested.append([])
            for y in range(self.length_y):
                num_herbivores_nested[x].append(self.island.island_with_landscape[(x + 1, y + 1)].get_num_herbivores())

        return num_herbivores_nested

    @property
    def num_animals_per_species(self):
        """Number of animals per species in island, as dictionary."""
        num_animals_dict = {"Herbivore": 0, "Carnivore": 0} # is there a more general way to do this, f.ex. with if statemants?

        for cell in self.island.map_with_landscape():
            num_animals_dict["Herbivore"] += self.island[cell].get_num_herbivores_year()
            num_animals_dict["Carnivore"] += self.island[cell].get_num_carnivores_year()
        return num_animals_dict

    def make_movie(self, movie_fmt=None):
        """Create MPEG4 movie from visualization images saved."""
        # in lecture 07Jan_Part2: one hour and three minutes into the lecture
        # make_movie from graphics (Randvis) can be copied as it is
        # since the code is under MIT license, we have to refer to this as a source
        # 1:07:30 - about taking inspiration from his code and have it as a source