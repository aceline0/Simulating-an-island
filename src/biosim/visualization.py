from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.animals import Herbivore, Carnivore
from biosim.island import Island
import matplotlib.pyplot as plt
import numpy as np
import random
# in animals: check that newborn can not give birth the same year they are born

class Visualization(self):
    """Visualization class for visualization of the biosim simulation."""

    def visualize_island(self, island_map):
        rgb_value = {'W': (0.0, 0.0, 1.0),  # blue
                     'L': (0.0, 0.6, 0.0),  # dark green
                     'H': (0.5, 1.0, 0.5),  # light green
                     'D': (1.0, 1.0, 0.5)}  # light yellow

        map_rgb = [[rgb_value[column] for column in row]
                   for row in island_map.splitlines()]

        fig = plt.figure()

        ax_im = fig.add_axes([0.1, 0.1, 0.7, 0.8])  # llx, lly, w, h

        ax_im.imshow(map_rgb)

        ax_im.set_xticks(range(len(map_rgb[0])))
        ax_im.set_xticklabels(range(1, 1 + len(map_rgb[0])))
        ax_im.set_yticks(range(len(map_rgb)))
        ax_im.set_yticklabels(range(1, 1 + len(map_rgb)))

        ax_lg = fig.add_axes([0.85, 0.1, 0.1, 0.8])  # llx, lly, w, h
        ax_lg.axis('off')
        for ix, name in enumerate(('Water', 'Lowland',
                                   'Highland', 'Desert')):
            ax_lg.add_patch(plt.Rectangle((0., ix * 0.2), 0.3, 0.1,
                                          edgecolor='none',
                                          facecolor=rgb_value[name[0]]))
            ax_lg.text(0.35, ix * 0.2, name, transform=ax_lg.transAxes)

        plt.show()

    def num_of_animals_by_species(self):
        pass

    def population_map(self):
        pass

    def herbivore_heat_map(self):
        pass

    def carnivore_heat_map(self):
        pass

    def make_histograms(self):
        pass

    def age_histogram(self):
        pass

    def weight_histogram(self):
        pass

    def fitness_histogram(self):
        pass

    def herbivore_histogram(self):
        pass

    def carnivore_histogram(self):
        pass

    # def year(self, years=1, axis_lim_animal_num, color_lim_herb, color_lim_carn, hist_lims):
    #     pass