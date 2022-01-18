"""
The biosim.simulation provides a class which implements the whole simulation of an island.
Each simulation is represented by a BioSim instance. The user can simulate a specified number of years.

The simulation is visualized as the simulation runs, at intervals
that can be chosen. The graphics can also be saved to file at regular
intervals. By calling :meth:`DVSim.make_movie` after a simulation is complete,
individual graphics files can be combined into an animation.
"""

# The material in this file is licensed under the BSD 3-clause license
# https://opensource.org/licenses/BSD-3-Clause
# (C) Copyright 2021 Hans Ekkehard Plesser / NMBU

from biosim.animals import Herbivore, Carnivore
from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.island import Island
from biosim.visualization import Visualization
import random
import matplotlib as plt


class BioSim:
    """
    The BioSim class simulates an island containing four types of landscapes and two species.
    """
    def __init__(self, island_map, ini_pop, seed,
                 vis_years=1, ymax_animals=None, cmax_animals=None, hist_specs=None,
                 img_dir=None, img_base=None, img_fmt='png', img_steps=None,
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

        if ymax_animals is None:
            self.ymax_animals = 8000
        else:
            self.ymax_animals = ymax_animals

        if cmax_animals is None:
            self.cmax_animals = {"Herbivore": 200, "Carnivore": 50}
        else:
            self.cmax_animals = cmax_animals

        if hist_specs is None:
            self.hist_specs = {'weight': {'max': 80, 'delta': 2},
                               'fitness': {'max': 1.0, 'delta': 0.05}}
        else:
            self.hist_specs = hist_specs

        # properties that were not in template:
        self.vis = Visualization(self.island)
        self.add_population(ini_pop)
        self.vis_steps = vis_years

        if img_dir is None:
            pass
        else:
            self.img_dir = img_dir

        self.len_x = self.island.x_axis
        self.len_y = self.island.y_axis
        self._year = 0
        self._final_year = None

    @staticmethod
    def set_animal_parameters(species, params):
        """
        Set parameters for animal species.

        :param species: String, name of animal species
        :param params: Dict with valid parameter specification for species
        """
        if species == "Herbivores":
            Herbivore.set_parameters_a(params)

        if species == "Carnivores":
            Carnivore.set_parameters_a(params)

    @staticmethod
    def set_landscape_parameters(landscape, params):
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

    def simulate(self, num_years, vis_steps=1, img_steps=None):
        """
        Run simulation while visualizing the result.

        :param num_years: number of years to simulate
        :param vis_steps:
        :param img_steps:
        """
        if img_steps is None:
            img_steps = vis_steps

        if img_steps % vis_steps != 0:
            raise ValueError('img_steps must be multiple of vis_years')

        self._final_year = self._year + num_years

        self.vis.set_up(self._final_year, img_steps, self.ymax_animals)
        self.vis.visualize_island(self.island_map)

        while self._year < self._final_year:
            self.island.annual_cycle()
            self._year += 1

            if self._year % vis_steps == 0:
                print("Herbivores: {}, Carnivores: {}, Total: {}, Year: {}"
                      .format(self.island.get_num_herbivores_year(), self.island.get_num_carnivores_year(),
                              self.island.get_num_animals_year(), self.island.cycle))
                self.vis.update_all_plots(self._year,
                                          self.num_herbivores,
                                          self.num_carnivores,
                                          self.distribution_data[0],
                                          self.distribution_data[1],
                                          self.fitness_histogram_data[0],
                                          self.fitness_histogram_data[1],
                                          self.age_histogram_data[0],
                                          self.age_histogram_data[1],
                                          self.weight_historgram_data[0],
                                          self.weight_historgram_data[1])

    def add_population(self, population):
        """
        Add a population to the island.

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
    def num_animals_per_species(self):
        """Number of animals per species in island, as dictionary."""
        num_animals_dict = {"Herbivore": 0, "Carnivore": 0}

        for cell in self.island.island_with_landscape:
            num_animals_dict["Herbivore"] += len(self.island.island_with_landscape[cell].herbivores)
            num_animals_dict["Carnivore"] += len(self.island.island_with_landscape[cell].carnivores)
        return num_animals_dict

    @property
    def distribution_data(self):
        nested_list_herb = []

        for x in range(self.island.get_len_x()):
            nested_list_herb.append([])
            for y in range(self.island.get_len_y() - 1):
                nested_list_herb[x].append(self.island.island_with_landscape[(x + 1, y + 1)].get_num_herbivores())

        nested_list_carns = []

        for x in range(self.island.get_len_x()):
            nested_list_carns.append([])
            for y in range(self.island.get_len_y() - 1):
                nested_list_carns[x].append(self.island.island_with_landscape[(x + 1, y + 1)].get_num_carnivores())

        return nested_list_herb, nested_list_carns

    @property
    def fitness_histogram_data(self):
        """
        Fitness data for visialization.
        :return: list with fitness data for herbivores in one year.
        """
        fitness_herbivores = []
        for cells in self.island.island_with_landscape:
            for herbivore in self.island.island_with_landscape[cells].herbivores:
                fitness_herbivores.append(herbivore.fitness)

        fitness_carnivores = []
        for cells in self.island.island_with_landscape:
            for carnivore in self.island.island_with_landscape[cells].carnivores:
                fitness_carnivores.append(carnivore.fitness)

        return fitness_herbivores, fitness_carnivores

    @property
    def age_histogram_data(self):
        """
        Fitness data for visialization.
        :return: list with fitness data for herbivores in one year.
        """
        age_herbivores = []
        for cells in self.island.island_with_landscape:
            for herbivore in self.island.island_with_landscape[cells].herbivores:
                age_herbivores.append(herbivore.age)

        age_carnivores = []
        for cells in self.island.island_with_landscape:
            for carnivore in self.island.island_with_landscape[cells].carnivores:
                age_carnivores.append(carnivore.age)

        return age_herbivores, age_carnivores

    @property
    def weight_historgram_data(self):
        """
        Fitness data for visialization.
        :return: list with fitness data for herbivores in one year.
        """
        weight_herbivores = []
        for cells in self.island.island_with_landscape:
            for herbivore in self.island.island_with_landscape[cells].herbivores:
                weight_herbivores.append(herbivore.weight)

        weight_carnivores = []
        for cells in self.island.island_with_landscape:
            for carnivore in self.island.island_with_landscape[cells].carnivores:
                weight_carnivores.append(carnivore.weight)

        return weight_herbivores, weight_carnivores

    def make_movie(self, movie_fmt=None):
        """
        Creates MPEG4 movie from visualization images saved.

        .. :note:
            Requires ffmpeg for MP4 and magick for GIF

        The movie is stored as img_base + movie_fmt.
        """

        self.vis.make_movie(movie_fmt)

        # in lecture 07Jan_Part2: one hour and three minutes into the lecture
        # make_movie from graphics (Randvis) can be copied as it is
        # since the code is under MIT license, we have to refer to this as a source
        # 1:07:30 - about taking inspiration from his code and have it as a source

