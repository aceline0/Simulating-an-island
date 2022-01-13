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
#
#
# island = Island()




geogr = """\
           LOL
           LÅL
           LÆL"""

geogr = textwrap.dedent(geogr)
print(geogr)
splitted = geogr.splitlines()
print(splitted)
print(len(splitted))


def map_size(geogr):
    # lenght_geogr = len(geogr.splitlines())
    # width_geogr = len(geogr.splitlines()[0])
    return [len(geogr.splitlines()), len(geogr.splitlines()[0])]

test = map_size(geogr)
print(test)

# lenght_geogr = len(geogr.splitlines())
# width_geogr = len(geogr.splitlines()[0])
# print(lenght_geogr, width_geogr)
