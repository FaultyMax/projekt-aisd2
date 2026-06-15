from collections import defaultdict, deque
from math import inf


class OptimalAssignment:
    '''Rozwiązuje podproblemy 1 i 2 w jednym przebiegu.

    Etap 1: Successive Shortest Paths (SPFA) na grafie z ograniczeniem
            specjalizacji -- uruchomiony do wyczerpania ścieżek
            augmentujących daje JEDNOCZEŚNIE F* (maks. przepływ) oraz
            minimalny koszt dla tego przepływu. Dzięki nieujemnym kosztom
            (dist >= 0) nie trzeba osobno wywoływać Edmonds-Karpa.

    Faza 2: min-cost assignment dla krasnoludków bez przydziału (D_free)
            do wolnych miejsc (K_free), bez ograniczenia na typ minerału.

    Attributes:
        dwarves: lista krasnoludków
        mines:   lista kopalń
        dist:    { (dwarf, mine): float } macierz odległości
    '''

    def __init__(self, dwarves, mines, dist_matrix):
        self.dwarves = dwarves
        self.mines = mines
        self.dist = dist_matrix
        self.__adj = defaultdict(list)

    # ------------------------------------------------------------------
    # Budowanie grafów
    # ------------------------------------------------------------------

    def __add_edge(self, u, v, cap, cost):
        '''Dodaje krawędź prostą i wsteczną.

        Format krawędzi: [cel, przepustowość, koszt, wsteczna]
        '''
        forward = [v, cap, cost, None]
        backward = [u, 0, -cost, None]
        forward[3] = backward
        backward[3] = forward
        self.__adj[u].append(forward)
        self.__adj[v].append(backward)

    def __build_phase1_graph(self):
        '''Pełny graf z ograniczeniem specjalizacji (podproblem 1 + 2, Faza A).'''
        self.__adj = defaultdict(list)

        for d in self.dwarves:
            self.__add_edge("S", d, 1, 0)

        for d in self.dwarves:
            for m in self.mines:
                if m.mine_type in d.preferences:
                    self.__add_edge(d, m, 1, self.dist[(d, m)])

        for m in self.mines:
            self.__add_edge(m, "T", m.capacity, 0)

    def __build_phase2_graph(self, unassigned, free_slots):
        '''Mały graf dla D_free -> K_free, bez ograniczenia na typ.'''
        self.__adj = defaultdict(list)

        for d in unassigned:
            self.__add_edge("S", d, 1, 0)

        for d in unassigned:
            for m, slots in free_slots.items():
                if slots > 0:
                    self.__add_edge(d, m, 1, self.dist[(d, m)])

        for m, slots in free_slots.items():
            if slots > 0:
                self.__add_edge(m, "T", slots, 0)

    # ------------------------------------------------------------------
    # SPFA -- Bellman-Ford na kolejce z optymalizacją SLF
    # ------------------------------------------------------------------

    def __spfa(self, source, sink):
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
                        if queue and dist_to[v] < dist_to[queue[0]]:
                            queue.appendleft(v)
                        else:
                            queue.append(v)
                        in_queue[v] = True

        if dist_to[sink] == inf:
            return None, inf
        return ancestor, dist_to[sink]

    # ------------------------------------------------------------------
    # Successive Shortest Paths
    # ------------------------------------------------------------------

    def __successive_shortest_paths(self, source, sink, max_flow=None):
        '''Wysyła przepływ najtańszymi ścieżkami.

        Jeśli max_flow=None -- wysyła maksymalny możliwy przepływ.
        Przy nieujemnych kosztach to jest jednoczesnie max-flow i min-cost.

        Returns:
            (total_flow, total_cost)
        '''
        total_cost = 0
        total_flow = 0

        while max_flow is None or total_flow < max_flow:
            ancestor, path_cost = self.__spfa(source, sink)
            if ancestor is None:
                break

            bottleneck = inf if max_flow is None else max_flow - total_flow
            v = sink
            while v != source:
                edge = ancestor[v]
                bottleneck = min(bottleneck, edge[1])
                v = edge[3][0]

            v = sink
            while v != source:
                edge = ancestor[v]
                edge[1] -= bottleneck
                edge[3][1] += bottleneck
                v = edge[3][0]

            total_cost += bottleneck * path_cost
            total_flow += bottleneck

        return int(total_flow), total_cost

    # ------------------------------------------------------------------
    # Odczyt wyników
    # ------------------------------------------------------------------

    def __read_assignments(self):
        '''Zwraca (assigned, unassigned) dla aktualnego grafu po SSP.'''
        assigned = {}
        unassigned = []

        for edge in self.__adj["S"]:
            dwarf, cap, _, _ = edge
            if cap == 0:
                for inner_edge in self.__adj[dwarf]:
                    mine, inner_cap, _, _ = inner_edge
                    if mine != "S" and inner_cap == 0:
                        assigned[dwarf] = mine
                        break
            else:
                unassigned.append(dwarf)

        return assigned, unassigned

    def __read_free_slots(self):
        '''Zwraca { kopalnia: liczba_wolnych_miejsc } po Fazie 1.'''
        free_slots = {}
        for m in self.mines:
            for edge in self.__adj[m]:
                if edge[0] == "T":
                    if edge[1] > 0:
                        free_slots[m] = edge[1]
                    break
        return free_slots

    # ------------------------------------------------------------------
    # Publiczny interfejs
    # ------------------------------------------------------------------

    def solve(self) -> tuple[dict, float, int]:
        '''Rozwiązuje podproblemy 1 i 2 jednym przebiegiem.

        Returns:
            (full_assignment, total_cost, F_star)
                full_assignment -- { dwarf: mine } dla WSZYSTKICH krasnoludków
                total_cost      -- sumaryczna odległość
                F_star          -- maks. liczba optymalnych przydziałów (podproblem 1)
        '''
        # Faza 1 -- max-flow + min-cost w jednym SSP (SPFA)
        self.__build_phase1_graph()
        F_star, cost_phase1 = self.__successive_shortest_paths("S", "T")
        assigned, unassigned = self.__read_assignments()
        free_slots = self.__read_free_slots()

        total_cost = cost_phase1

        # Faza 2 -- D_free -> K_free, bez ograniczenia na typ
        if unassigned:
            self.__build_phase2_graph(unassigned, free_slots)
            _, cost_phase2 = self.__successive_shortest_paths("S", "T")
            phase2_assigned, _ = self.__read_assignments()
            assigned.update(phase2_assigned)
            total_cost += cost_phase2

        return assigned, round(total_cost, 3), F_star
