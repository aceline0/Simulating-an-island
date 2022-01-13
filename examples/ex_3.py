from biosim.landscape import Lowland, Highland, Desert, Water
from biosim.animals import Herbivore, Carnivore

lowland = Lowland()

ini_herbs = [{'species': 'Herbivore', 'age': 5, 'weight': 20} for _ in range(150)]

ini_carns = [{'species': 'Carnivore', 'age': 5, 'weight': 20} for _ in range(40)]

lowland.set_population(ini_herbs)
lowland.set_population(ini_carns)

#print(lowland.get_num_herbivores())
#lowland.carnivore_feeding()
#print(lowland.get_num_herbivores())

population = [{"species": "Herbivore", "age": 1, "weight": 30.0},
              {"species": "Herbivore", "age": 2, "weight": 20.0},
              {"species": "Herbivore", "age": 3, "weight": 10.0},
              {"species": "Carnivore", "age": 1, "weight": 30.0},
              {"species": "Carnivore", "age": 2, "weight": 20.0},
              {"species": "Carnivore", "age": 3, "weight": 10.0}]
lowland.set_population(population)

print(lowland.herbivores[0].weight)
lowland.herbivore_feeding()
print(lowland.herbivores[0].weight)




