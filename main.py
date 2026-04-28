
from src.domain.dwarf import Dwarf
from src.domain.mine import Mine
from src.algorithms.graph_structure import DwarvenGraph
from src.algorithms.max_flow import MaxFlow
from src.algorithms.convex_hull import ConvexHull

#  Większość dokumentacji jest jeszcze okrojona, poźniej dopisze całość ~ Max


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

print()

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
