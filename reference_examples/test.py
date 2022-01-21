from biosim.island import Island
import textwrap

if __name__ == '__main__':

    geogr = """\
                   WWWWWW
                   WLLLLW
                   WLLLLW
                   WLLLLW
                   WWWWWW"""
    geogr = textwrap.dedent(geogr)

    ini_herbs = [{'loc': (3, 3),
                      'pop': [{'species': 'Herbivore',
                               'age': 5,
                               'weight': 20}
                              for _ in range(40)]}]
    ini_carns = [{'loc': (3, 3),
                  'pop': [{'species': 'Carnivore',
                           'age': 5,
                           'weight': 20}
                          for _ in range(40)]}]

    island = Island(geogr)
    island.set_pop_in_location(ini_herbs)
    island.set_pop_in_location(ini_carns)
    for _ in range(40):
        island.annual_cycle()