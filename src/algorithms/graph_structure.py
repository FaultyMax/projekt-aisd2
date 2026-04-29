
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

        # Pomysł jest taki: każda krawędź to [cel, przepustowość, referencja_na_wsteczną]

        forward = [value, capacity, None]
        backward = [key, 0, None]
        forward[2] = backward
        backward[2] = forward

        self.__adjency_list[key].append(forward)
        self.__adjency_list[value].append(backward)

    def list_items(self):

        for node, neighbours in self.__adjency_list.items():
            print(node, "->", neighbours)
