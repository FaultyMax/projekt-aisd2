# min_cost_flow.py
from collections import defaultdict, deque
from math import inf, dist
from src.domain.dwarf import Dwarf
from src.domain.mine import Mine


def generate_dist_matrix(dwarves: list[Dwarf], mines: list[Mine]) -> dict:
    '''Generuje macierz odległości krasnolud → kopalnia na podstawie pozycji.
    
    Oblicza odległość euklidesową między punktami (x, y).

    Returns:
        { (dwarf, mine): float }
    '''
    return {
        (d, m): round(dist(d.position, m.position), 2)
        for d in dwarves
        for m in mines
    }


class MinCostFlow:
    '''Rozwiązuje podproblem 2: minimalizacja sumarycznej odległości.

    Używa algorytmu Successive Shortest Paths z SPFA (Bellman-Ford na kolejce).

    Attributes:
        dwarves:    lista wszystkich krasnoludków
        mines:      lista wszystkich kopalń
        assigned:   { krasnolud: kopalnia } z Fazy 1
        unassigned: [ krasnolud ] bez optymalnego przydziału
        free_slots: [ kopalnia ] wolne miejsca (z powtórzeniami)
        dist:       { (krasnolud, kopalnia): float } macierz odległości
    '''

    def __init__(self, dwarves, mines, assigned, unassigned, free_slots, dist):
        self.dwarves = dwarves
        self.mines = mines
        self.assigned = assigned
        self.unassigned = unassigned
        self.free_slots = free_slots
        self.dist = dist
        self.__adj = defaultdict(list)

    # -------------------------------------------------------------------------
    # Budowanie grafu
    # -------------------------------------------------------------------------

    def __add_edge(self, u, v, cap, cost):
        '''Dodaje krawędź prostą i wsteczną do grafu z kosztami.
        
        Format krawędzi: [cel, przepustowość, koszt, wsteczna]
        '''
        forward = [v, cap,  cost,  None]
        backward = [u, 0,   -cost,  None]
        forward[3] = backward
        backward[3] = forward
        self.__adj[u].append(forward)
        self.__adj[v].append(backward)

    def __build_phase3_graph(self):
        '''Buduje pełny graf z kosztami dla MCMF (Faza 3).
        
        Krawędzie krasnolud→kopalnia mają koszt = dist(d, k).
        Tylko krawędzie zgodne ze specjalizacją.
        '''
        self.__adj.clear()

        for d in self.dwarves:
            self.__add_edge("S", d, 1, 0)

        for d in self.dwarves:
            for m in self.mines:
                if m.mine_type in d.preferences:
                    cost = self.dist[(d, m)]
                    self.__add_edge(d, m, 1, cost)

        for m in self.mines:
            self.__add_edge(m, "T", m.capacity, 0)

    def __build_phase2_graph(self):
        '''Buduje mały graf dla nieprzydzielonych krasnoludków (Faza 2).
        
        Brak ograniczeń na typ minerału — każdy może iść wszędzie.
        '''
        self.__adj.clear()

        free_per_mine = defaultdict(int)
        for m in self.free_slots:
            free_per_mine[m] += 1

        for d in self.unassigned:
            self.__add_edge("S", d, 1, 0)

        for d in self.unassigned:
            for m, slots in free_per_mine.items():
                cost = self.dist[(d, m)]
                self.__add_edge(d, m, 1, cost)

        for m, slots in free_per_mine.items():
            self.__add_edge(m, "T", slots, 0)

    # -------------------------------------------------------------------------
    # SPFA — Bellman-Ford na kolejce z optymalizacją SLF
    # -------------------------------------------------------------------------

    def __spfa(self, source, sink) -> tuple[dict | None, float]:
        '''Szuka najtańszej ścieżki augmentującej od source do sink.

        Returns:
            (ancestor, koszt_ścieżki) lub (None, inf) jeśli brak ścieżki
        '''
        dist_to = defaultdict(lambda: inf)
        in_queue = defaultdict(bool)
        ancestor = {}

        dist_to[source] = 0
        queue = deque([source])
        in_queue[source] = True

        while queue:
            u = queue.popleft()
            in_queue[u] = False

            for edge in self.__adj[u]:
                v, cap, cost, _ = edge
                if cap > 0 and dist_to[u] + cost < dist_to[v]:
                    dist_to[v] = dist_to[u] + cost
                    ancestor[v] = edge
                    if not in_queue[v]:
                        # SLF: jeśli nowy koszt lepszy niż front kolejki — wstaw na początek
                        if queue and dist_to[v] < dist_to[queue[0]]:
                            queue.appendleft(v)
                        else:
                            queue.append(v)
                        in_queue[v] = True

        if dist_to[sink] == inf:
            return None, inf
        return ancestor, dist_to[sink]

    # -------------------------------------------------------------------------
    # Successive Shortest Paths
    # -------------------------------------------------------------------------

    def __successive_shortest_paths(self, source, sink, required_flow) -> tuple[float, int]:
        '''Główna pętla MCMF — wysyła required_flow jednostek najtańszymi ścieżkami.

        Returns:
            (total_cost, actual_flow)
        '''
        total_cost = 0
        actual_flow = 0

        while actual_flow < required_flow:
            ancestor, path_cost = self.__spfa(source, sink)
            if ancestor is None:
                break

            # wąskie gardło — max ile możemy wysłać tą ścieżką
            bottleneck = required_flow - actual_flow
            v = sink
            while v != source:
                edge = ancestor[v]
                bottleneck = min(bottleneck, edge[1])
                v = edge[3][0]

            # aktualizuj przepływ
            v = sink
            while v != source:
                edge = ancestor[v]
                edge[1] -= bottleneck    # krawędź prosta: zmniejsz cap
                edge[3][1] += bottleneck    # krawędź wsteczna: zwiększ cap
                v = edge[3][0]

            total_cost += bottleneck * path_cost
            actual_flow += bottleneck

        return total_cost, actual_flow

    # -------------------------------------------------------------------------
    # Odczyt przydziałów z grafu po MCMF
    # -------------------------------------------------------------------------

    def __read_assignments(self) -> dict:
        '''Odczytuje przydziały z grafu residualnego po zakończeniu MCMF.'''
        assigned = {}
        for edge in self.__adj["S"]:
            dwarf, cap, _, _ = edge
            if cap == 0:
                for inner_edge in self.__adj[dwarf]:
                    mine, inner_cap, _, _ = inner_edge
                    if mine != "S" and inner_cap == 0:
                        assigned[dwarf] = mine
                        break
        return assigned

    # -------------------------------------------------------------------------
    # Publiczny interfejs
    # -------------------------------------------------------------------------

    def solve_phase3(self, F_star) -> tuple[dict, float]:
        '''MCMF dla optymalnych przydziałów — minimalizuje dystans przy zachowaniu F*.

        Returns:
            (assigned, total_cost)
        '''
        self.__build_phase3_graph()
        total_cost, _ = self.__successive_shortest_paths("S", "T", F_star)
        return self.__read_assignments(), total_cost

    def solve_phase2(self) -> tuple[dict, float]:
        '''Min-cost assignment dla nieprzydzielonych krasnoludków.

        Brak ograniczeń na typ — minimalizuje tylko dystans.

        Returns:
            (assigned, total_cost)
        '''
        if not self.unassigned:
            return {}, 0.0

        self.__build_phase2_graph()
        total_cost, _ = self.__successive_shortest_paths("S", "T", len(self.unassigned))
        return self.__read_assignments(), total_cost

    def solve(self, F_star) -> tuple[dict, float]:
        '''Rozwiązuje pełny podproblem 2.

        Returns:
            (full_assignment, total_cost)
        '''
        phase3_assigned, phase3_cost = self.solve_phase3(F_star)
        phase2_assigned, phase2_cost = self.solve_phase2()

        return {**phase3_assigned, **phase2_assigned}, phase3_cost + phase2_cost
