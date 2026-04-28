
from collections import defaultdict


class DwarvenGraph:
    '''Reprezentuje Graf do podproblemu 1 i 2. 

    Klasa jest wrapperem na dicta. Przechowuje dane w formie listy sąsiedztwa.
    '''

    def __init__(self):
        self.__adjency_list = defaultdict(list)

    @property
    def dict(self) -> defaultdict:
        return self.__adjency_list

    def add_node(self, key):
        self.__adjency_list[key]

    def add_edge(self, key, value, capacity=1):
        if key not in self.__adjency_list:
            self.add_node(key)
        self.__adjency_list[key].append([value, capacity])
        self.__adjency_list[value].append([key, 0])
