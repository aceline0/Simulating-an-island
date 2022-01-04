class Lowland(object):

    parameters = {"f_max": 800}

    def __init__(self, fodder, animals):
        self.fodder = 0
        self.animals = []

    def growth_of_fodder(self): # New fodder for every year
        self.fodder = self.parameters["f_max"]
