
from src.domain.dwarf import Dwarf
from src.domain.mine import Mine
from src.application.build_graph import build_graph
from src.algorithms.max_flow import MaxFlow
from src.algorithms.convex_hull import ConvexHull

#  Większość dokumentacji jest jeszcze okrojona, poźniej dopisze całość ~ Max


dwarf0 = Dwarf(("miedź",))
dwarf1 = Dwarf(("złoto", "srebro"))
dwarf2 = Dwarf(("miedź", "srebro"))
dwarf3 = Dwarf(("miedź", "topaz"))
mine0 = Mine("miedź", 4, (0, 0))

x = [dwarf0, dwarf1, dwarf2, dwarf3]
y = [mine0]

my_graph = build_graph(x, y)

Problem1 = MaxFlow(my_graph)

zysk = Problem1.edmonds_karp("S", "T")

przypisani, nieprzypisani, wolne_miejsca = Problem1.get_assignments("S", "T")

print(przypisani)
print(nieprzypisani)
print(wolne_miejsca)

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
