from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.animals import Herbivore, Carnivore


ini_herbs = [{'species': 'Herbivore',
                       'age': 5,
                       'weight': 20}
                      for _ in range(50)]

# cell.set_population(ini_herbs)
# print(cell.get_num_animals())


landscape = Landscape(800, 10)
landscape_params = {'f_max': 650}
# Landscape.set_parameters_l(landscape_params)
# print(landscape.landscape_params)
landscape.set_population(ini_herbs)
print(landscape.herbivores)
print(landscape.get_num_herbivores())


#
# herb = Herbivore(2, 10)
# herb.gain_fitness()
# print(herb.fitness)
