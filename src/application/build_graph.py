
from src.algorithms.graph_structure import DwarvenGraph


def build_graph(dwarves, mines):
    ''' '''

    graph = DwarvenGraph()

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

    return graph
