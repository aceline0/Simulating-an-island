from biosim.island import Island
import textwrap

# geogr = """\
#            LLL
#            LLL
#            LLL"""
#
# geogr = textwrap.dedent(geogr)
#
# ini_herbs = [{'loc': (2, 2),
#               'pop': [{'species': 'Herbivore',
#                        'age': 5,
#                        'weight': 20}
#                       for _ in range(50)]}]
# ini_carns = [{'loc': (2, 2),
#               'pop': [{'species': 'Carnivore',
#                        'age': 5,
#                        'weight': 20}
#                       for _ in range(20)]}]


geogr = """\
           WWWWW
           WLLLW
           WLHDW
           WLHDW
           WWWWW
           """
geogr = textwrap.dedent(geogr)
island = Island(geogr)

map = island.map_with_coordinates()
#print(map)
map_with_land = island.map_with_landscape()
#print(map_with_land)

ini_herbs = [{'loc': (2, 2),
              'pop': [{'species': 'Herbivore',
                       'age': 5,
                       'weight': 20}
                      for _ in range(50)]}]
ini_carns = [{'loc': (2, 2),
              'pop': [{'species': 'Carnivore',
                       'age': 5,
                       'weight': 20}
                      for _ in range(20)]}]

island.set_pop_in_location(ini_herbs)
island.set_pop_in_location(ini_carns)
fit = island.fitness_histogram_data_carnivores()
print(fit)




# def map_size(geogr):
#    return [len(geogr.splitlines()), len(geogr.splitlines()[0])]