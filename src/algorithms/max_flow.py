
from src.algorithms.graph_structure import DwarvenGraph
from collections import deque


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
