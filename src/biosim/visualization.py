from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.animals import Herbivore, Carnivore
from biosim.island import Island
import matplotlib.pyplot as plt
import numpy as np
import random
import os

_FFMPEG_BINARY = 'ffmpeg'
_MAGICK_BINARY = 'magick'

_DEFAULT_GRAPHICS_DIR = os.path.join('../..', 'data')
_DEFAULT_GRAPHICS_NAME = 'dv'
_DEFAULT_IMG_FORMAT = 'png'
_DEFAULT_MOVIE_FORMAT = 'mp4'

class Visualization:
    """Visualization class for visualization of the biosim simulation."""
    def __init__(self, island_map, img_dir=None, img_name=None, img_fmt=None):

        self.island_map = island_map

        if img_name is None:
            img_name = _DEFAULT_GRAPHICS_NAME

        if img_dir is not None:
            self._img_base = os.path.join(img_dir, img_name)
        else:
            self._img_base = None

        self._img_fmt = img_fmt if img_fmt is not None else _DEFAULT_IMG_FORMAT

        # The following will be initialized by _setup_graphics
        self._window = None
        self._grids = None

        # Island map
        self._map_figure = None
        self._map_axis = None
        self._map_legend = None

        # Year count
        self._year_count = None

        # Animal Count
        self._animal_count_figure = None
        self.herbivores = []
        self.carnivores = []
        self.years = []
        self._herbivore_line = None
        self._carnivore_line = None
        self._animal_count_x_axis = None
        self._animal_count_y_axis = None

        # Heatmap herbivores
        self._heatmap_figure_herb = None
        self._heatmap_legend_herb = None
        self._herbivore_distribution = None
        self._heatmap_axis_herb = None

        # Heatmap carnivores
        self._heatmap_figure_carn = None
        self._heatmap_legend_carn = None
        self._carnivore_distribution = None
        self._heatmap_axis_carn = None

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

    def set_up(self, final_year, img_step, ymax_animals):

        self._img_step = img_step

        if self._window is None:
            self._window = plt.figure(constrained_layout=True, figsize=(10, 7))
            self._grids = self._window.add_gridspec(9, 9)

        if self._map_figure is None:
            self._map_figure = self._window.add_subplot(self._grids[:3, :3])
            self._map_figure.set_title("Island")

        if self._year_count is None:
            axt = self._window.add_axes([0.4, 0.8, 0.2, 0.2])  # llx, lly, w, h
            axt.axis('off')  # turn off coordinate system

            template = 'Year: {:5d}'
            self._year_count = axt.text(0.5, 0.5, template.format(0),
                           horizontalalignment='center',
                           verticalalignment='center',
                           transform=axt.transAxes)  # relative coordinates

            plt.pause(0.01)  # pause required to make figure visible

        if self._animal_count_figure is None:
            self._animal_count_figure = self._window.add_subplot(self._grids[0:6, 6:])
            self._animal_count_figure.set_title("Animal Count")
            self._animal_count_figure.set_ylabel("Number of animals")
            self._animal_count_figure.set_xlabel("Years simulated")

        self._animal_count_figure.set_ylim(0, ymax_animals + 100)
        self._animal_count_figure.set_xlim(0, final_year + 1)

        if self._herbivore_line is None:
            herbivore_plot = self._animal_count_figure.plot(np.arange(0, final_year + 1),
                                                            np.full(final_year + 1, np.nan),
                                                            label="Herbivore",
                                                            color="purple")
            self._herbivore_line = herbivore_plot[0]
        else:
            x_data, y_data = self._herbivore_line.get_data()
            x_new = np.arange(x_data[-1] + 1, final_year + 1)
            if len(x_new) > 0:
                y_new = np.full(x_new.shape, np.nan)
                self._herbivore_line.set_data(np.hstack((x_data, x_new)),
                                              np.hstack((y_data, y_new)))

        if self._carnivore_line is None:
            carnivore_plot = self._animal_count_figure.plot(np.arange(0, final_year + 1),
                                                            np.full(final_year + 1, np.nan),
                                                            label="Carnivore",
                                                            color="green")
            self._carnivore_line = carnivore_plot[0]
        else:
            x_data, y_data = self._carnivore_line.get_data()
            x_new = np.arange(x_data[-1] + 1, final_year + 1)
            if len(x_new) > 0:
                y_new = np.full(x_new.shape, np.nan)
                self._carnivore_line.set_data(np.hstack((x_data, x_new)),
                                              np.hstack((y_data, y_new)))

        ############################################################
        if self._heatmap_figure_herb is None:
            self._heatmap_figure_herb = self._window.add_subplot(self._grids[3:6, :3])
            self._heatmap_figure_herb.set_title("Herbivore distribution")

            #self._heatmap_figure_herb.axis("off")

        if self._heatmap_figure_carn is None:
            self._heatmap_figure_carn = self._window.add_subplot(self._grids[3:6, 3:6])
            self._heatmap_figure_carn.set_title("Carnivore distribution")
            #self._heatmap_figure_carn.axis("off")

        if self._fitness_figure is None:
            self._fitness_figure = self._window.add_subplot(self._grids[6:, 0:3])
            self._fitness_figure.title.set_text("Fitness")
            self._fitness_figure.set_ylim(0, 2000)
            self._fitness_figure.set_xlim(0, 1)
            self._fitness_herbivores = None
            self._fitness_carnivores = None

        if self._age_figure is None:
            self._age_figure = self._window.add_subplot(self._grids[6:, 3:6])
            self._age_figure.set_title("Age")
            self._age_figure.set_ylim(0, 2000)
            self._age_figure.set_xlim(0, 60)
            self._age_herbivores = None
            self._age_carnivores = None

        if self._weight_figure is None:
            self._weight_figure = self._window.add_subplot(self._grids[6:, 6:])
            self._weight_figure.set_title("Weight")
            self._weight_figure.set_ylim(0, 1000)
            self._weight_figure.set_xlim(0, 60)
            self._weight_herbivores = None
            self._weight_carnivores = None

    def update_all_plots(self, year,
                         herbivores, carnivores,
                         herbivore_distribution, carnivore_distribution,
                         fitness_herbivores, fitness_carnivores,
                         age_herbivores, age_carnivores,
                         weight_herbivores, weight_carnivores):

        self._update_year_count(year)
        self._update_animal_count(herbivores, carnivores, year)
        self._update_herbivore_heat_map(herbivore_distribution)
        self._update_carnivore_heat_map(carnivore_distribution)
        self._update_histogram_fitness(fitness_herbivores, fitness_carnivores)
        self._update_histogram_age(age_herbivores, age_carnivores)
        self._update_histogram_weight(weight_herbivores, weight_carnivores)
        plt.pause(1e-6)

        self._window.canvas.flush_events()

    def visualize_island(self, map):
        color_codes = {'W': (0.0, 0.0, 1.0),  # blue
                       'L': (0.0, 0.6, 0.0),  # dark green
                       'H': (0.5, 1.0, 0.5),  # light green
                       'D': (1.0, 1.0, 0.5)}  # light yellow

        map_with_colors = [[color_codes[column] for column in row]
                   for row in map.splitlines()]

        self._map_figure.imshow(map_with_colors)

        self._map_legend = self._window.add_axes([0.39, 0.7, 0.05, 0.2])  # llx, lly, w, h
        self._map_legend.axis('off')

        for ix, name in enumerate(('Water', 'Lowland',
                                   'Highland', 'Desert')):
            self._map_legend.add_patch(plt.Rectangle((0., ix * 0.2), 0.3, 0.1,
                                          edgecolor='none',
                                          facecolor=color_codes[name[0]]))
            self._map_legend.text(0.35, ix * 0.2, name, transform=self._map_legend.transAxes)

    def _update_year_count(self, year):
        self._year_count.set_text(f"Year: {year}")

    def _update_animal_count(self, herbivores, carnivores, years):
        """Total number of animals by species shown in a line graph with one line for each species.
        :param: herbivores
        :param: carnivores
        :param: years
        """
        y_data_herbivores = self._herbivore_line.get_ydata()
        y_data_herbivores[years] = herbivores
        self._herbivore_line.set_ydata(y_data_herbivores)

        y_data_carnivores = self._carnivore_line.get_ydata()
        y_data_carnivores[years] = carnivores
        self._carnivore_line.set_ydata(y_data_carnivores)

    def _update_herbivore_heat_map(self, herbivore_distribution):
        # self._heatmap_figure_herb.set_xticks(range(len(herbivore_distribution)))
        # labels_x = [i + 1 if (i == 0 or i % 5 == 4) else None for i in range(len(herbivore_distribution))]
        # self._heatmap_figure_herb.set_xticklabels(labels_x)
        #
        # self._heatmap_figure_herb.set_yticks(range(len(herbivore_distribution)))
        # labels_y = [i + 1 if (i == 0 or i % 5 == 4) else None for i in range(len(herbivore_distribution))]
        # self._heatmap_figure_herb.set_yticklabels(labels_y)

        if self._herbivore_distribution is not None:
            self._herbivore_distribution.set_data(np.array(herbivore_distribution))
        else:
            self._herbivore_distribution = self._heatmap_figure_herb.imshow(herbivore_distribution,
                                                                            interpolation='nearest',
                                                                            vmin=0,
                                                                            vmax=200)

            plt.colorbar(self._herbivore_distribution, ax=self._heatmap_figure_herb,
                         orientation='vertical')

    def _update_carnivore_heat_map(self, carnivore_distribution):
        # self._heatmap_figure_carn.set_xticks(range(len(carnivore_distribution)))
        # labels_x = [i + 1 if (i == 0 or i % 5 == 4) else None for i in range(len(carnivore_distribution))]
        # self._heatmap_figure_herb.set_xticklabels(labels_x)
        #
        # self._heatmap_figure_carn.set_yticks(range(len(carnivore_distribution)))
        # labels_y = [i + 1 if (i == 0 or i % 5 == 4) else None for i in range(len(carnivore_distribution))]
        # self._heatmap_figure_carn.set_yticklabels(labels_y)

        if self._carnivore_distribution is not None:
            self._carnivore_distribution.set_data(carnivore_distribution)
        else:
            self._carnivore_distribution = self._heatmap_figure_carn.imshow(carnivore_distribution,
                                                                            interpolation='nearest',
                                                                            vmin=0,
                                                                            vmax=50)
            plt.colorbar(self._carnivore_distribution, ax=self._heatmap_figure_carn,
                         orientation='vertical')

    def _update_histogram_fitness(self, herbivore_fitness, carnivore_fitness):
        self._fitness_figure.cla()

        self._fitness_herbivores = self._fitness_figure.hist(herbivore_fitness,
                                                             histtype='step',
                                                             color='g',
                                                             label='Herbivore',
                                                             bins=25,
                                                             range=(0, 1))
        self._fitness_carnivores = self._fitness_figure.hist(carnivore_fitness,
                                                             histtype='step',
                                                             color='r',
                                                             label='Carnivore',
                                                             bins=25,
                                                             range=(0, 1))

    def _update_histogram_age(self, herbivore_age, carnivore_age):
        self._age_figure.cla()

        self._age_herbivores = self._age_figure.hist(herbivore_age,
                                                             histtype='step',
                                                             color='g',
                                                             label='Herbivore',
                                                             bins=25,
                                                             range=(0, 60))
        self._age_carnivores = self._age_figure.hist(carnivore_age,
                                                             histtype='step',
                                                             color='r',
                                                             label='Carnivore',
                                                             bins=25,
                                                             range=(0, 60))

    def _update_histogram_weight(self, herbivore_weight, carnivore_weight):
        self._weight_figure.cla()

        self._weight_herbivores = self._weight_figure.hist(herbivore_weight,
                                                     histtype='step',
                                                     color='g',
                                                     label='Herbivore',
                                                     bins=25,
                                                     range=(0, 60))
        self._weight_herbivores = self._weight_figure.hist(carnivore_weight,
                                                     histtype='step',
                                                     color='r',
                                                     label='Carnivore',
                                                     bins=25,
                                                     range=(0, 60))

    def make_movie(self, movie_fmt=None):  #
        """
        Creates MPEG4 movie from visualization images saved.

        .. :note:
            Requires ffmpeg for MP4 and magick for GIF

        The movie is stored as img_base + movie_fmt
        """

        if self._img_base is None:
            #raise RuntimeError("No filename defined.")
            pass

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

    def _save_graphics(self, step):
        """Saves graphics to file if file name given."""

        if self._img_base is None or step % self._img_step != 0:
            return

        plt.savefig('{base}_{num:05d}.{type}'.format(base=self._img_base,
                                                     num=self._img_ctr,
                                                     type=self._img_fmt))
        self._img_ctr += 1


