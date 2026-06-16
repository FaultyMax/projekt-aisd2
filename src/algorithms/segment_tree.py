class SegmentTree:
    def __init__(self, voices: list[int]):
        if not voices:
            raise ValueError("Lista głośności nie może być pusta.")

        self.__voices = voices
        self.__n = len(voices)

        # Drzewo przechowuje indeksy największych wartości
        self.__tree = [0] * (4 * self.__n)

        # Budowa drzewa
        self.__build(1, 0, self.__n - 1)

    def __build(self, node: int, start: int, end: int):
        # Liść -> pojedynczy element
        if start == end:
            self.__tree[node] = start
            return

        mid = (start + end) // 2

        # Budowa lewego i prawego poddrzewa
        self.__build(2 * node, start, mid)
        self.__build(2 * node + 1, mid + 1, end)

        # Węzeł przechowuje indeks większej wartości
        self.__tree[node] = self.__louder(
            self.__tree[2 * node],
            self.__tree[2 * node + 1]
        )

    def __louder(self, i: int, j: int) -> int:
        # Przy remisie zwracamy lewy indeks
        if self.__voices[i] >= self.__voices[j]:
            return i
        return j

    def __query(
        self,
        node: int,
        start: int,
        end: int,
        l: int,
        r: int
    ) -> int:

        # Brak przecięcia przedziałów
        if r < start or end < l:
            return -1

        # Aktualny przedział całkowicie w zapytaniu
        if l <= start and end <= r:
            return self.__tree[node]

        mid = (start + end) // 2

        # Rekurencja dla obu połówek
        left_result = self.__query(2 * node, start, mid, l, r)
        right_result = self.__query(2 * node + 1, mid + 1, end, l, r)

        # Obsługa sentinela
        if left_result == -1:
            return right_result

        if right_result == -1:
            return left_result

        # Porównanie wyników obu połówek
        return self.__louder(left_result, right_result)

    def query(self, l: int, r: int) -> int:
        '''Znajduje indeks najgłośniejszego głosu w zadanym przedziale.'''

        if l > r:
            raise ValueError(f"Niepoprawny przedział: l={l} > r={r}.")

        if l < 0 or r >= self.__n:
            raise ValueError(
                f"Przedział [{l}, {r}] wychodzi poza zakres "
                f"[0, {self.__n - 1}]."
            )

        return self.__query(1, 0, self.__n - 1, l, r)

    def loudest_voice(self, q: tuple[int, int]) -> int:
        return self.__voices[self.query(q[0], q[1])]

    def __len__(self) -> int:
        return self.__n

    def __repr__(self) -> str:
        return f"SegmentTree(n={self.__n}, voices={self.__voices})"
