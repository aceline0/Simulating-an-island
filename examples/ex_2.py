from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.animals import Herbivore, Carnivore

# carn = Carnivore(2, 2, 0.375)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
# dies = carn.dies()
# print(dies)
#
#
# herb1 = Herbivore(1, 10)
# herb2 = Herbivore(2, 20)
# herb3 = Herbivore(3, 30)
# herb4 = Herbivore(10, 50)
#
# herbs = [herb1, herb2, herb3, herb4]

# herb4.set_parameters_a({"DeltaPhiMax": 0}) # should raise error
# herb4.set_parameters_a({"DeltaPhiMax": -1}) # raises error, bbut wrong one unless second for loop is commentedo out





# for herb in herbs:
#     fitness = herb.calculate_fitness()
#     print(fitness)
# print(herb4.fitness)

# ------------------------------- landscape ------------------------------- #

# cell = Lowland()
# population = [{'species': 'Herbivore', 'age': 8, 'weight': 31.0}]
# p = cell.set_population(population)
# print(p)
# print(cell.landscape_parameters)
# print(cell.landscape_parameters.values())

cell = Lowland()

population = [{"species": "Herbivore", "age": 1, "weight": 30.0},
              {"species": "Herbivore", "age": 2, "weight": 20.0},
              {"species": "Herbivore", "age": 3, "weight": 10.0},
              {"species": "Carnivore", "age": 1, "weight": 30.0},
              {"species": "Carnivore", "age": 2, "weight": 20.0},
              {"species": "Carnivore", "age": 3, "weight": 10.0}]
cell.set_population(population)
# cell.aging()
age = cell.herbivores[0].age
print(age)
weight_before = cell.herbivores[0].weight
print(weight_before)


# with population2 the animals weight too little to give birth but they still do...
population2 = [{"species": "Herbivore", "age": 1, "weight": 1},
              {"species": "Herbivore", "age": 2, "weight": 1},
              {"species": "Herbivore", "age": 3, "weight": 1},
              {"species": "Carnivore", "age": 1, "weight": 1},
              {"species": "Carnivore", "age": 2, "weight": 1},
              {"species": "Carnivore", "age": 3, "weight": 1}]

cell.set_population(population2)
number_of_herbivores = cell.get_num_herbivores()
number_of_carnivores = cell.get_num_carnivores()
print(number_of_herbivores, number_of_carnivores)

cell.giving_birth()
new_number_of_herbivores = cell.get_num_herbivores()
new_number_of_carnivores = cell.get_num_carnivores()
print(new_number_of_herbivores, new_number_of_carnivores)



















# --------------- notes from Tuesday --------------- #
# plot amount of herb and carn for 200
# too many animals born: forgot constrictions in birth?
# too much food? or born with too much weight
# fitness calculation wrong
# if .. is one, use the age, set certain age fitnessage_half=one -->


# set retrun that you choose
# mocker.patch, defien return value you want to use, wrtie mocker
# fixture

# to prevent animals from migrating twice
# try to make another list that you appende to somthne later

# the probability to kill: random number < prob
# is the apetite under control?
# do you leave that loop soon enought when carn has eaten what it wants

# challenge with dictianary in list for animals


# overheard from sanjay:
# (1, 1) is (0, 0) in python