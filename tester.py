
import generator_danych
from src.application.parser import parse_data
from src.application.build_graph import build_graph
from src.domain.dwarf import Dwarf
from src.domain.mine import Mine
from src.algorithms.max_flow import MaxFlow
from src.algorithms.min_cost_flow import MinCostFlow, generate_dist_matrix
from src.algorithms.convex_hull import ConvexHull
from src.algorithms.huffman import compress_file, decompress_file
from src.application.viz_hull import visualize_convex_hull

import time


def measure_time(func, *args, **kwargs):
    """Mierzy czas wykonania dowolnej funkcji z dowolnymi argumentami"""
    start = time.perf_counter()
    result = func(*args, **kwargs)
    elapsed = time.perf_counter() - start
    print(f"⏱️ {func.__name__}: {elapsed:.4f}s")
    return result, elapsed


list_with_dwarves, list_with_mines, voices = parse_data("/home/favltr0n/MMJ5/tests//test.txt")

my_graph = build_graph(list_with_dwarves, list_with_mines)

problem1 = MaxFlow(my_graph)

result, elapsed = measure_time(problem1.edmonds_karp, "S", "T")
