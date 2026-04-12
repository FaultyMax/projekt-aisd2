from collections import deque

class Dwarf:

    dwarf_counter = 0

    def __init__(self, minerals: tuple):

        self.__minerals = minerals
        self.__id = Dwarf.dwarf_counter
        Dwarf.dwarf_counter += 1

    # elegant Getter
    @property
    def id(self) -> int:
        return self.__id

class Mine:

    mine_counter = 0

    def __init__(self, mine_type: str, capacity: int, position: tuple[float, float]):

        self.__mine_type = mine_type
        self.__capacity = capacity
        self.__position = position
        self.__id = Mine.mine_counter
        Mine.mine_counter += 1

    @property
    def id(self) -> int:
        return self.__id


my_mine = Mine("Złoto", 5, (0, 3.5))

'''
dwarf1 = Dwarf(("diamonds","silver"))
dwarf2 = Dwarf(("diamonds","gold"))
print(dwarf2.id)
'''


'''

graph = dict()

def BFS(graph,start, dest):
    
    queue = deque()
    visited = {start}
    
    parent = {start: None}
    
    queue.append(start)
    
    while queue:
        node = queue.popleft()
        
        if node == dest:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]
            
        
        edges = graph.get(node, [])
        for edge,weight in edges:
            if edge not in visited:
                visited.add(edge)
                parent[edge] = node
                queue.append(edge)
                
    return None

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


residual = dict(graph)

print(graph)


print(BFS(graph,"S","T"))
'''