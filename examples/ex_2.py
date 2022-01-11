from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.animals import Herbivore, Carnivore

herb1 = Herbivore(1, 10)
herb2 = Herbivore(2, 20)
herb3 = Herbivore(3, 30)
herbs = [herb1, herb2, herb3]

for herb in herbs:
    fitness = herb.calculate_fitness()
    # print(fitness)




cell = Lowland()
population = [{'age': 1, 'weight': 10.0},
              {'age': 2, 'weight': 20.0},
              {'age': 3, 'weight': 30.0}]

cell.set_population(population)


cell.herbivore_feeding()
# print(cell.herbivore_feeding().herbivores_sorted_after_fitness)
print(cell.herbivore_feeding())

print(population[0].values())
print(population[1].values())
print(population[2].values())












# herbivores_sorted_after_fitness = [Herbivore(2, 30), Herbivore(1, 20)]
# fodder = Lowland.herbivore_feeding(herbivores_sorted_after_fitness)
# print(fodder)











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