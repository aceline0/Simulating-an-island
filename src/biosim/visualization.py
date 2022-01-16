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
    def __init__(self, island_map, vis_years=1, img_dir=None, img_name=None, img_fmt=None):
        # not in graphics.py
        self.island_map = island_map
        self.vis_years = vis_years

        # from graphics.py
        # if img_name is None:
        #     img_name = _DEFAULT_GRAPHICS_NAME
        #
        # if img_dir is not None:
        #     self._img_base = os.path.join(img_dir, img_name)
        # else:
        #     self._img_base = None

        #self._img_fmt = img_fmt if img_fmt is not None else _DEFAULT_IMG_FORMAT

        self._img_ctr = 0
        self._img_step = 1

        self.herbivores = []
        self.carnivores = []
        self.years = []

        # General, used for all figures
        self._figure = None

        # Island map
        self._map_figure = None
        self._map_axis = None

        # Year count
        self._year_count = None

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

    def update(self, year, geogr, sys_mean): #
        """
        Updates graphics with current data and save to file if necessary.

        :param step: current time step
        :param sys_map: current system status (2d array)
        :param sys_mean: current mean value of system
        """

        self._update_system_map(sys_map)
        self._update_mean_graph(step, sys_mean)
        self._fig.canvas.flush_events()  # ensure every thing is drawn
        plt.pause(1e-6)  # pause required to pass control to GUI

    def year_count_update(self):
        pass

    def set_up(self):
        # create new _figure window
        if self._figure is None:
            self._figure = plt.figure()

        if self._map_figure is None:
            self._map_figure = self._figure.add_subplot(3, 3, 1)
            #self._map_figure.title("Island")

        if self._animal_count_figure is None:
            self._animal_count_figure = self._figure.add_subplot(3, 3, 3)

        if self._heatmap_figure_herb is None:
            self._heatmap_figure_herb = self._figure.add_subplot(3, 3, 4)
            self.image_axes = None

        if self._heatmap_figure_carn is None:
            self._heatmap_figure_carn = self._figure.add_subplot(3, 3, 6)
            self.image_axes = None

        if self._fitness_figure is None:
            self._fitness_figure = self._figure.add_subplot(3, 3, 7)

        if self._age_figure is None:
            self._age_figure = self._figure.add_subplot(3, 3, 8)

        if self._weight_figure is None:
            self._weight_figure = self._figure.add_subplot(3, 3, 9)

    def visualize_island(self, map):
        rgb_value = {'W': (0.0, 0.0, 1.0),  # blue
                     'L': (0.0, 0.6, 0.0),  # dark green
                     'H': (0.5, 1.0, 0.5),  # light green
                     'D': (1.0, 1.0, 0.5)}  # light yellow

        map_rgb = [[rgb_value[column] for column in row]
                   for row in self.island_map.splitlines()]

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

        return plt.show()

    def animal_count_graph(self, herbivores, carnivores, years):
        """Total number of animals by species shown in a line graph with one line for each species.
        :param:
        :param:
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

    def make_histograms(self):
        pass

    def fitness_histogram(self, herbivore_fitness, carnivore_fitness):
        pass

    def age_histogram(self, herbivore_age, carnivore_age):
        pass

    def weight_histogram(self, herbivore_weight, carnivore_weight):
    # weight_histogram = self.weight_figure
    #     return weight_histogram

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