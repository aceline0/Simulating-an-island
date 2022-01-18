"""
Demo of how to create an island map with legend.
"""
import random

import matplotlib.pyplot as plt
#import numpy as np
#import textwrap
from biosim.animals import Herbivore, Carnivore
from biosim.landscape import Lowland, Highland, Desert, Water

# seed = 12345678
# random.seed(seed)

ini_herbs = [{'species': 'Herbivore', 'age': 5, 'weight': 20} for _ in range(50)]

ini_carns = [{'species': 'Carnivore', 'age': 5, 'weight': 20} for _ in range(20)]

lowland = Lowland()
lowland.set_population(ini_herbs)
num_herbivores = []
num_carnivores = []

for i in range(50): # should say 50
    num_herbivores.append(lowland.get_num_herbivores())
    num_carnivores.append(lowland.get_num_carnivores())
    lowland.herbivore_feeding()
    lowland.giving_birth()
    lowland.aging()
    lowland.weight_loss()
    lowland.death()

lowland.set_population(ini_carns)

for i in range(150):
    num_herbivores.append(lowland.get_num_herbivores())
    num_carnivores.append(lowland.get_num_carnivores())
    lowland.herbivore_feeding()
    lowland.carnivore_feeding()
    lowland.giving_birth()
    lowland.aging()
    lowland.weight_loss()
    lowland.death()

print(num_herbivores)
print(num_carnivores)

plt.figure(1)
plt.title("Plot Antall dyr")
plt.plot(num_herbivores,  label='Herbivores')
plt.plot(num_carnivores,  label='Carnivores')
# plt.plot(antall_totalt,  label='Totalt amount of animals')
plt.xlabel('År')
plt.ylabel('Antall dyr')
plt.legend(loc='lower right')
plt.rcParams["_window.figsize"] = 15, 10
plt.grid()
plt.show()



