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


geogr = """\
           LOL
           LÅL
           LÆL"""
island = Island(geogr)

map = island.create_coordinates_for_map(geogr)
print(map)


# geogr = textwrap.dedent(geogr)
# lines = geogr.splitlines()
# print('the splitted geogr: ', lines)
# print(len(lines))
# border = lines[0] + lines[-1]
# print(border)
#
#
#
# island_geography = {}
# for i in range(len(lines)):
#     for j in range(len(lines[i])):
#         island_geography[(i + 1, j + 1)] = [character for character in lines[i]][j]
#
# print(island_geography)