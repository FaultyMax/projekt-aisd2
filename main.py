from collections import deque
from collections import defaultdict
from math import atan2
import functools

#  Większość dokumentacji jest jeszcze okrojona, poźniej dopisze całość ~ Max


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


class MaxFlow:
    ''' SOON '''

    def __init__(self, graph: DwarvenGraph):
        self.graph = graph

    def bfs_search(self, source, sink):
        ''' LATER '''

        queue = deque([source])
        visited = {source}
        ancestor = {source: None}

        while queue:  # not sure if this makes sense, haven't tested it, will later

            u = queue.popleft()

            for v, capacity in self.graph.dict[u]:
                if v not in visited and capacity > 0:
                    visited.add(v)
                    ancestor[v] = u
                    if v == sink:
                        return ancestor
                    queue.append(v)
        return None

    def edmonds_karp(self, source, sink):
        ''' I know documentation is important but give me a break '''

        max_flow = 0

        while True:

            ancestor = self.bfs_search(source, sink)
            if ancestor is None:
                break

            bottleneck = float('inf')
            v = sink
            while v != source:
                index = ancestor[v]
                _, cap, flow = self.graph.dict[index]  # flow doesn't exist xd
                #  yeah I'm doing the rest some other time
        return max_flow


class Dwarf:
    '''Reprezentuje krasnoludka mieszkającego w królestwie.

    Class Attributes:
        dwarf_counter (int): Liczba wszystkich krasnali.

    Attributes:
        __minerals (tuple): Krotka z nazwami preferowanych minerałów.
        __id (int): Unikalny numer niewolnika przyznawany obiektowi.
    '''

    dwarf_counter = 0

    def __init__(self, minerals: tuple):

        self.__minerals = minerals
        self.__id = Dwarf.dwarf_counter
        Dwarf.dwarf_counter += 1

    def __str__(self):
        preferences = ", ".join(map(repr, self.__minerals))  # ta magiczna linia zapewnia, że krotka jednoelementowa nie ma przecinka na końcu
        return f"Dwarf (preferences ({preferences}) with id {self.__id})"

    def __repr__(self):
        return f"Dwarf(preferences={self.__minerals} id={self.__id})"

    @property
    def id(self) -> int:
        return self.__id

    @property
    def preferences(self) -> tuple:
        return self.__minerals


class Convex_Hull:
    
    def __init__(self, mines: list[Mine, ...]):
        self.__mines = mines
        self.p0 = min(mines, key = lambda y, x: y.__position[1] else x.__position[0])
        

        
        



class Mine:
    '''Reprezentuje kopalnie znajdującą się w królestwie.

    Class Attributes:
        mine_counter (int): Liczba wszystkich wykopalisk.

    Attributes:
        __mine_type (str): Nazwa surowca wydobywanego w kopalni.
        __capacity (int): Liczba określająca ile krasnali może pracować w kopalni.
        __position (tuple[float, float]): Para x, y reprezentująca punkt na płaszczyźnie.
        __id (int): Unikalny numer przyznawany obiektowi.
    '''

    mine_counter = 0

    def __init__(self, mine_type: str, capacity: int, position: tuple[float, float]):

        self.__mine_type = mine_type
        self.__capacity = capacity
        self.__position = position
        self.__id = Mine.mine_counter
        Mine.mine_counter += 1

    def __str__(self):
        return f"Mine (type {self.__mine_type} with capacity {self.__capacity} located in {self.__position} with id {self.__id})"

    def __repr__(self):
        return f"Mine(type={self.__mine_type}, capacity={self.__capacity}, position={self.__position}, id={self.__id})"

    @property
    def id(self) -> int:
        return self.__id

    @property
    def mine_type(self) -> str:
        return self.__mine_type

    @property
    def capacity(self) -> int:
        return self.__capacity


def build_graph(graph: DwarvenGraph, dwarves, mines):
    ''' '''

    graph.add_node("S")  # source
    graph.add_node("T")  # sink

    for dwarf in dwarves:
        graph.add_edge("S", dwarf)

    for dwarf in dwarves:
        for mine in mines:
            if mine.mine_type in dwarf.preferences:
                graph.add_edge(dwarf, mine)

    for mine in mines:
        graph.add_edge(mine, "T", mine.capacity)


dwarf0 = Dwarf(("złoto",))
dwarf1 = Dwarf(("złoto", "srebro"))
dwarf2 = Dwarf(("miedź", "srebro"))
mine0 = Mine("miedź", 4, (0, 0))

x = [dwarf0, dwarf1, dwarf2]
y = [mine0]

my_graph = DwarvenGraph()

build_graph(my_graph, x, y)

Problem1 = MaxFlow(my_graph)

help(str)

'''

ignore all of this for now

with open("dane0.txt","rt") as f:
    
    V = int(f.readline())
    
    for line in f:
        
        line = line.strip()
        
        if not line:
            continue
        
        l,r,w = line.split()
        
        w = int(w)
        
        if graph.get(l) == None:
            graph[l] = [(r,w)]
        else:
            graph.get(l).append((r,w))


'''
