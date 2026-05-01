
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

list_x = [dwarf0, dwarf1, dwarf2, dwarf3]
list_y = [mine0]

my_graph = build_graph(list_x, list_y)

Problem1 = MaxFlow(my_graph)

zysk = Problem1.edmonds_karp("S", "T")

przypisani, nieprzypisani, wolne_miejsca = Problem1.get_assignments("S", "T")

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

print(list_with_dwarves)
print(list_with_mines)
