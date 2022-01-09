from biosim.animals import Herbivore
from biosim.landscape import Lowland

cell = Lowland(800, 10)

ini_herbs = [{'species': 'Herbivore',
                       'age': 5,
                       'weight': 20}
                      for _ in range(50)]

cell.set_population(ini_herbs)
print(cell.get_num_animals())


herb = Herbivore(2, -10)
print(herb.weight)
