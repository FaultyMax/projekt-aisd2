
from src.domain.dwarf import Dwarf
from src.domain.mine import Mine
from src.application.build_graph import build_graph
from src.algorithms.max_flow import MaxFlow
from src.algorithms.convex_hull import ConvexHull
from src.algorithms.huffman import compress_file, decompress_file
from src.application.viz_hull import visualize_convex_hull


#  Większość dokumentacji jest jeszcze okrojona, poźniej dopisze całość ~ Max


dwarf0 = Dwarf(("miedź",))
dwarf1 = Dwarf(("złoto", "srebro"))
dwarf2 = Dwarf(("miedź", "srebro"))
dwarf3 = Dwarf(("miedź", "topaz"))
mine0 = Mine("miedź", 4, (0, 0))

list_x = [dwarf0, dwarf1, dwarf2, dwarf3]
list_y = [mine0]

my_graph = build_graph(list_x, list_y)

Problem1 = MaxFlow(my_graph)

zysk = Problem1.edmonds_karp("S", "T")

przypisani, nieprzypisani, wolne_miejsca = Problem1.get_assignments("S", "T")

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

visualize_convex_hull(hull_finder)


#  print(przypisani)
#  print(nieprzypisani)
#  print(wolne_miejsca)


with open("tests/input0.txt", "rt") as file:
    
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

#  print(list_with_dwarves)
#  print(list_with_mines)
