
from src.domain.dwarf import Dwarf
from src.domain.mine import Mine
from src.application.build_graph import build_graph
from src.algorithms.max_flow import MaxFlow
from src.algorithms.convex_hull import ConvexHull
from src.algorithms.huffman import compress_file, decompress_file
from src.algorithms.min_cost_flow import MinCostFlow, generate_dist_matrix
from src.application.viz_hull import visualize_convex_hull

from src.application.parser import parse_data

#  Większość dokumentacji jest jeszcze okrojona, poźniej dopisze całość ~ Max
#  To cały czas aktualne btw

# for checking Convex_Hull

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


with open("tests/.ignored/test.txt", "rt") as file:
    
    list_with_dwarves: list = []
    list_with_mines: list = []

    for line in file:
        
        data_type, *words = line.strip().split(", ")
        
        if data_type == "krasnal":

            new_dwarf = Dwarf(tuple(words))
            list_with_dwarves.append(new_dwarf)

        elif data_type == "kopalnia":

            if len(words) != 4:
                print("incorrect data issue")
                continue

            mine_type = words[0]
            mine_capacity = int(words[1])
            mine_position = (float(words[2]), float(words[3]))

            new_mine = Mine(mine_type, mine_capacity, mine_position)

            list_with_mines.append(new_mine)

print(list_with_dwarves)
print(list_with_mines)

my_graph = build_graph(list_with_dwarves, list_with_mines)

problem1 = MaxFlow(my_graph)

zysk = problem1.edmonds_karp("S", "T")

przypisani, nieprzypisani, wolne_miejsca = problem1.get_assignments("S", "T")

dist = generate_dist_matrix(list_with_dwarves, list_with_mines)

print(f"maksymalny zysk: {zysk}")

for i, v in dist.items():
    print(f"Dystans {i}: {v}")

problem2 = MinCostFlow(list_with_dwarves, list_with_mines, przypisani, nieprzypisani, wolne_miejsca, dist)

full_assignment, total_cost = problem2.solve(zysk)

print(f"Całkowity dystans: {total_cost}")
for dwarf, mine in full_assignment.items():
    print(f"  {dwarf} → {mine}")


parse_data("/home/favltr0n/MMJ5/tests/.ignored/test.txt")
