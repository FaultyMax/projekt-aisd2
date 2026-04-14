from collections import deque
from collections import defaultdict


class DwarvenGraph:
    ''' SOON '''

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

    def bfs_search(self, source, sink):
        ''' LATER '''

        queue = deque([source])
        visited = {source}
        ancestor = {source: None}

        while queue:  # not sure if this makes sense, haven't tested it, will later

            u = queue.popleft()

            for v, capacity in self.__adjency_list[u]:
                if v not in visited and capacity > 0:
                    visited.add(v)
                    ancestor[v] = u
                    if v == sink:
                        return ancestor
                    queue.append(v)
        return None


class Dwarf:

    dwarf_counter = 0

    def __init__(self, minerals: tuple):

        self.__minerals = minerals
        self.__id = Dwarf.dwarf_counter
        Dwarf.dwarf_counter += 1

    def __str__(self):
        preferences = ", ".join(map(repr, self.__minerals))  # this magic line just ensures that Singletons dont end with a comma
        return f"Dwarf (preferences ({preferences}) with id {self.__id})"

    def __repr__(self):
        return f"Dwarf(preferences={self.__minerals} id={self.__id})"

    @property
    def id(self) -> int:
        return self.__id

    @property
    def preferences(self) -> tuple:
        return self.__minerals


class Mine:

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

    print(graph.dict)


dwarf0 = Dwarf(("złoto",))
dwarf1 = Dwarf(("złoto", "srebro"))
dwarf2 = Dwarf(("miedź", "srebro"))
mine0 = Mine("miedź", 4, (0, 0))

x = [dwarf0, dwarf1, dwarf2]
y = [mine0]

my_graph = DwarvenGraph()

build_graph(my_graph, x, y)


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