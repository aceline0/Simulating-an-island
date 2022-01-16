from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.animals import Herbivore, Carnivore
from biosim.island import Island
import matplotlib.pyplot as plt
import numpy as np
import random

# from randvis project (graphics.py)
# update this to the directory and file-name beginning
# for the graphics files
_DEFAULT_GRAPHICS_DIR = os.path.join('../..', 'data')
_DEFAULT_GRAPHICS_NAME = 'dv'
_DEFAULT_IMG_FORMAT = 'png'
_DEFAULT_MOVIE_FORMAT = 'mp4'   # alternatives: mp4, gif

class Visualization:
    """Visualization class for visualization of the biosim simulation."""
    def __init__(self, island_map, vis_years=1, img_dir=None, img_name=None, img_fmt=None):
        # not in graphics.py
        self.island_map = island_map
        self.vis_years = vis_years

        # from graphics.py
        if img_name is None:
            img_name = _DEFAULT_GRAPHICS_NAME

        if img_dir is not None:
            self._img_base = os.path.join(img_dir, img_name)
        else:
            self._img_base = None

        self._img_fmt = img_fmt if img_fmt is not None else _DEFAULT_IMG_FORMAT

        self._img_ctr = 0
        self._img_step = 1

        # General, used for all figures
        self.figure = None

        # Island map
        self.map_figure = None
        self.map_axis = None

        # Year count
        self.year_count = None

        # Animal Count
        self.animal_count_figure = None
        self.herbivore_count = None
        self.carnivore_count = None
        self.animal_count_x_axis = None
        self.animal_count_y_axis = None

        # Heatmap herbivores
        self.heatmap_figure_herb = None
        self.heatmap_axis_herb = None
        self.heatmap_legend_herb = None

        # Heatmap carnivores
        self.heatmap_figure_carn = None
        self.heatmap_axis_carn = None
        self.heatmap_legend_carn = None

        # Fitness histogram
        self.fitness_figure = None
        self.fitness_herbivores = None
        self.fitness_carnivores = None

        # Age Histogram
        self.age_figure = None
        self.age_herbivores = None
        self.age_carnivores = None

        # Weight histogram
        self.weight_figure = None
        self.weight_herbivores = None
        self.weight_carnivores = None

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

    def visualize_island(self):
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

        plt.show()

    def set_up(self, final_year, img_year):
        self.img_year = img_year

        # create new figure window
        if self.figure is None:
            self.figure = plt.figure()

        # Add left subplot for images created with imshow().
        # We cannot create the actual ImageAxis object before we know
        # the size of the image, so we delay its creation.

        if self.

        if self.heatmap_axis_herb is None:
            self.heatmap_axis_herb = self.figure.add_subplot(1, 2, 1)
            self.image_axes = None



        # Add right subplot for line graph of mean.
        if self.heatmap_axis_carn is None:
            self.heatmap_axis_carn = self.figure.add_subplot(1, 2, 2)
            self.image_axes = None

        # needs updating on subsequent calls to simulate()
        # add 1 so we can show values for time zero and time final_step
        self.mean_axe.set_xlim(0, final_step + 1)

        if self.mean_line is None:
            mean_plot = self.mean_axe.plot(np.arange(0, final_step + 1),
                                           np.full(final_step + 1, np.nan))
            self.mean_line = mean_plot[0]
        else:
            x_data, y_data = self.mean_line.get_data()
            x_new = np.arange(x_data[-1] + 1, final_step + 1)
            if len(x_new) > 0:
                y_new = np.full(x_new.shape, np.nan)
                self.mean_line.set_data(np.hstack((x_data, x_new)),
                                        np.hstack((y_data, y_new)))

    def update(self):
        """Updates graphics with current data and save to file if necessary.

        :param step: vis_years?
        :param
        """


    def animal_count_graph(self, herbivores, carnivores, years):
        """Total number of animals by species shown in a line graph with one line for each species.
        :param:
        :param:
        """

    def population_map(self):
        pass

    def herbivore_heat_map(self):
        coordinate =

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