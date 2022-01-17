from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.animals import Herbivore, Carnivore
from biosim.island import Island
import matplotlib.pyplot as plt
import numpy as np
import random

# from randvis project (graphics.py)
# update this to the directory and file-name beginning
# for the graphics files
#_DEFAULT_GRAPHICS_DIR = os.path.join('../..', 'data')
#_DEFAULT_GRAPHICS_NAME = 'dv'
#_DEFAULT_IMG_FORMAT = 'png'
#_DEFAULT_MOVIE_FORMAT = 'mp4'   # alternatives: mp4, gif

class Visualization:
    """Visualization class for visualization of the biosim simulation."""
    def __init__(self, island_map, img_dir=None, img_name=None, img_fmt=None):
        self.island_map = island_map

        self.herbivores = []
        self.carnivores = []
        self.years = []

        # General, used for all figures
        self._window = None
        self._grids = None

        # Island map
        self._map_figure = None
        self._map_axis = None

        # Year count
        self._year_count = None
        self._year_txt = None

        # Animal Count
        self._animal_count_figure = None
        self._herbivore_count = None
        self._carnivore_count = None
        self._animal_count_x_axis = None
        self._animal_count_y_axis = None

        # Heatmap herbivores
        self._heatmap_figure_herb = None
        self._heatmap_axis_herb = None
        self._heatmap_legend_herb = None

        # Heatmap carnivores
        self._heatmap_figure_carn = None
        self._heatmap_axis_carn = None
        self._heatmap_legend_carn = None

        # Fitness histogram
        self._fitness_figure = None
        self._fitness_herbivores = None
        self._fitness_carnivores = None

        # Age Histogram
        self._age_figure = None
        self._age_herbivores = None
        self._age_carnivores = None

        # Weight histogram
        self._weight_figure = None
        self._weight_herbivores = None
        self._weight_carnivores = None

    def set_up(self):

        if self._window is None:
            self._window = plt.figure(constrained_layout=True, figsize=(9, 7))
            self._grids = self._window.add_gridspec(8, 12)

        if self._map_figure is None:
            self._map_figure = self._window.add_subplot(3, 3, 1)
            self._map_figure.axis("off")
            self._map_figure.set_title("Island")
            self._map_figure.set_ylim(0, 21)
            self._map_figure.set_xlim(0, 21)

        if self._year_count is None:
            axt = self._window.add_axes([0.4, 0.8, 0.2, 0.2])  # llx, lly, w, h
            axt.axis('off')  # turn off coordinate system

            template = 'Count: {:5d}'
            self._year_txt = axt.text(0.5, 0.5, template.format(0),
                           horizontalalignment='center',
                           verticalalignment='center',
                           transform=axt.transAxes)  # relative coordinates

            plt.pause(0.01)  # pause required to make figure visible

        if self._animal_count_figure is None:
            self._animal_count_figure = self._window.add_subplot(3, 3, 3)
            self._animal_count_figure.set_title("Animal Count")

            self._animal_count_figure.set_ylabel("Number of animals")
            self._animal_count_figure.set_xlabel("Years simulated")

        ############################################################
        if self._heatmap_figure_herb is None:
            self._heatmap_figure_herb = self._window.add_subplot(3, 3, 4)
            self.image_axes = None
        if self._heatmap_axis_herb is None:
            self._heatmap_axis_herb = self._window.add_subplot(3, 3, 4)

        if self._heatmap_figure_carn is None:
            self._heatmap_figure_carn = self._window.add_subplot(3, 3, 6)
            self.image_axes = None

        if self._fitness_figure is None:
            self._fitness_figure = self._window.add_subplot(3, 3, 7)
            self._fitness_herbivores = None
            self._fitness_carnivores = None

        if self._age_figure is None:
            self._age_figure = self._window.add_subplot(3, 3, 8)

        if self._weight_figure is None:
            self._weight_figure = self._window.add_subplot(3, 3, 9)
    # from randvis:
    def _update_heat_maps(self, sys_map):
        """Update the heat maps."""
        if self.image_axes is not None:
            self.image_axes.set_data(sys_map)
        else:
            self.image_axes = self._heatmap_axis_herb.imshow(sys_map,
                                                  interpolation='nearest',
                                                  vmin=-0.25, vmax=0.25)
            plt.colorbar(self.image_axes, ax=self._heatmap_axis_herb,
                         orientation='horizontal')

    def _update_histogram_fitness(self):
        pass

    def _update_histogram_age(self):
        pass

    def _update_histogram_weight(self):
        pass

    def visualize_island(self, map):
        rgb_value = {'W': (0.0, 0.0, 1.0),  # blue
                     'L': (0.0, 0.6, 0.0),  # dark green
                     'H': (0.5, 1.0, 0.5),  # light green
                     'D': (1.0, 1.0, 0.5)}  # light yellow

        map_rgb = [[rgb_value[column] for column in row]
                   for row in map.splitlines()]

        self._map_figure.imshow(map_rgb)

        ax_lg = self._window.add_axes([0.39, 0.7, 0.05, 0.2])  # llx, lly, w, h
        ax_lg.axis('off')
        for ix, name in enumerate(('Water', 'Lowland',
                                   'Highland', 'Desert')):
            ax_lg.add_patch(plt.Rectangle((0., ix * 0.2), 0.3, 0.1,
                                          edgecolor='none',
                                          facecolor=rgb_value[name[0]]))
            ax_lg.text(0.35, ix * 0.2, name, transform=ax_lg.transAxes)

    def year_count_update(self):
        self._year_txt.set_text(f"Year: {island_year}")

    def animal_count_graph(self, herbivores, carnivores, years):
        """Total number of animals by species shown in a line graph with one line for each species.
        :param: herbivores
        :param: carnivores
        :param: years
        """

        self.herbivores.append(herbivores)
        self.carnivores.append(carnivores)
        self.years.append(years)

        self._herbivore_count = self._animal_count_figure.plot(self.years, self.herbivores)
        self._carnivore_count = self._animal_count_figure.plot(self.years, self.carnivores)

    def population_map(self):
        pass

    def herbivore_heat_map(self):
        pass

    def carnivore_heat_map(self):
        pass

    def fitness_histogram(self, herbivore_fitness, carnivore_fitness):
        pass

    def age_histogram(self, herbivore_age, carnivore_age):
        pass

    def weight_histogram(self, herbivore_weight, carnivore_weight):
    # weight_histogram = self.weight_figure
    #     return weight_histogram
        pass

    def herbivore_histogram(self):
        pass

    def carnivore_histogram(self):
        pass

    # def year(self, years=1, axis_lim_animal_num, color_lim_herb, color_lim_carn, hist_lims):
    #     pass

    def make_movie(self, movie_fmt=None):
        """
                Creates MPEG4 movie from visualization images saved.

                .. :note:
                    Requires ffmpeg for MP4 and magick for GIF

                The movie is stored as img_base + movie_fmt
                """

        if self._img_base is None:
            raise RuntimeError("No filename defined.")

        if movie_fmt is None:
            movie_fmt = _DEFAULT_MOVIE_FORMAT

        if movie_fmt == 'mp4':
            try:
                # Parameters chosen according to http://trac.ffmpeg.org/wiki/Encode/H.264,
                # section "Compatibility"
                subprocess.check_call([_FFMPEG_BINARY,
                                       '-i', '{}_%05d.png'.format(self._img_base),
                                       '-y',
                                       '-profile:v', 'baseline',
                                       '-level', '3.0',
                                       '-pix_fmt', 'yuv420p',
                                       '{}.{}'.format(self._img_base, movie_fmt)])
            except subprocess.CalledProcessError as err:
                raise RuntimeError('ERROR: ffmpeg failed with: {}'.format(err))
        elif movie_fmt == 'gif':
            try:
                subprocess.check_call([_MAGICK_BINARY,
                                       '-delay', '1',
                                       '-loop', '0',
                                       '{}_*.png'.format(self._img_base),
                                       '{}.{}'.format(self._img_base, movie_fmt)])
            except subprocess.CalledProcessError as err:
                raise RuntimeError('ERROR: convert failed with: {}'.format(err))
        else:
            raise ValueError('Unknown movie format: ' + movie_fmt)