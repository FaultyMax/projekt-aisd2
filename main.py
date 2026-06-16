
from src.domain.dwarf import Dwarf
from src.domain.mine import Mine
from src.application.build_graph import build_graph
from src.algorithms.max_flow import MaxFlow
from src.algorithms.optimal_assignment import OptimalAssignment
from src.algorithms.convex_hull import ConvexHull
from src.algorithms.huffman import compress_file, decompress_file
from src.algorithms.min_cost_flow import MinCostFlow, generate_dist_matrix
from src.application.viz_hull import visualize_convex_hull

from src.application.parser import parse_data

#  Większość dokumentacji jest jeszcze okrojona, poźniej dopisze całość ~ Max
#  To cały czas aktualne btw

# for checking Convex_Hull


'''

mines_list = [
    Mine("złoto", 5, (0, 0)),
    Mine("srebro", 3, (1, 0)),
    Mine("miedź", 2, (2, 0)),
    Mine("żelazo", 10, (2, 1)),
    Mine("węgiel", 1, (4, 2)),
    Mine("węgiel", 1, (3, 4)),
    Mine("węgiel", 1, (1, 3)),
    Mine("węgiel", 1, (5, 1)),
    Mine("węgiel", 1, (3, 0)),
    Mine("węgiel", 1, (2, 2))
]

hull_finder = ConvexHull(mines_list)
print("Kopalnie na krawędzi królestwa:")
for m in hull_finder.hull:
    print(f"- {m.mine_type} w lokalizacji {m.position}")

#  visualize_convex_hull(hull_finder)

'''

list_with_dwarves, list_with_mines, voices = parse_data("/home/favltr0n/MMJ5/tests/test4.txt")

#  my_graph = build_graph(list_with_dwarves, list_with_mines)

#  problem1 = MaxFlow(my_graph)

#  zysk = problem1.edmonds_karp("S", "T")

#  przypisani, nieprzypisani, wolne_miejsca = problem1.get_assignments("S", "T")

dist = generate_dist_matrix(list_with_dwarves, list_with_mines)

problemI_II = OptimalAssignment(list_with_dwarves, list_with_mines, dist)

assigned, total_cost, F_star = problemI_II.solve()

assigned_idx = {key.id: value.id for key, value in assigned.items()}

result_string = ' '.join(f"{dwarf.id}-{mine.id}" for dwarf, mine in assigned.items())

print(result_string)
print(total_cost)
print(F_star)