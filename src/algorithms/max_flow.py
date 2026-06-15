
from src.algorithms.graph_structure import DwarvenGraph
from collections import deque


class MaxFlow:
    '''Rozwiązuje podproblem 1: optymalny przydział krasnoludów do kopalni. 

    Używa algorytmu Edmondsa-Karpa do szukania ścieżki.
    '''

    def __init__(self, graph: DwarvenGraph):
        self.graph = graph

    def __bfs_search(self, source, sink) -> dict | None:
        '''Implementacja algorytmu przeszukiwania wszerz.'''

        queue = deque([source])
        visited = {source}
        ancestor = {source: None}

        while queue:

            u = queue.popleft()

            for edge in self.graph.dict[u]:
                v, cap, _ = edge
                if v not in visited and cap > 0:
                    visited.add(v)
                    ancestor[v] = edge  # Pamiętamy krawędź
                    if v == sink:
                        return ancestor
                    queue.append(v)
        return None

    def edmonds_karp(self, source: str, sink: str) -> int:
        '''Szuka przepływu w sieci przy użyciu algorytmu Edmondsa-Karpa. 

        Czyli algorytm Forda-Fulkersona który szuka BFSem.
        '''

        max_flow = 0

        while True:

            ancestor = self.__bfs_search(source, sink)
            if ancestor is None:
                break

            bottleneck = float('inf')
            v = sink
            while v != source:
                edge = ancestor[v]
                bottleneck = min(bottleneck, edge[1])
                v = edge[2][0]  # cofaj się przez krawędź wsteczną

            v = sink
            while v != source:
                edge = ancestor[v]
                edge[1] -= bottleneck  # krawędź prosta: zmniejszamy capacity
                edge[2][1] += bottleneck  # krawędź wsteczna: zwiększamy capacity
                v = edge[2][0]

            max_flow += int(bottleneck)

        return max_flow

    def get_assignments(self, source, sink):
        '''Zwraca przydział krasnoludów przy odpowiednich miejscach, tych którzy miejsca nie mają oraz kopalnie z wolnymi miejscami.'''

        assigned = {}
        unassigned = []
        free_slots = []

        for edge in self.graph.dict[source]:
            dwarf, cap, _ = edge
            if cap == 0:
                for inner_edge in self.graph.dict[dwarf]:
                    mine, inner_cap, _ = inner_edge
                    if mine != source and inner_cap == 0:
                        assigned[dwarf] = mine
                        break
            else:
                unassigned.append(dwarf)

        for edge in self.graph.dict[sink]:
            mine = edge[0]
            if mine == source:
                continue

            free_count = edge[2][1]
            for _ in range(free_count):
                free_slots.append(mine)

        return assigned, unassigned, free_slots
