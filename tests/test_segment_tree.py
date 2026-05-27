import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.algorithms.segment_tree import SegmentTree


def test(name, got, expected):
    status = "✅" if got == expected else "❌"
    print(f"  {status} {name}: got {got}, expected {expected}")


def run_tests():

    print("=== Testy podstawowe ===")

    st = SegmentTree([3, 1, 7, 2, 5, 4])

    test("cały przedział",       st.query(0, 5), 2)   # głośność 7
    test("tylko jeden element",  st.query(0, 0), 0)   # głośność 3
    test("lewy koniec",          st.query(0, 2), 2)   # głośność 7
    test("prawy koniec",         st.query(3, 5), 4)   # głośność 5
    test("środek",               st.query(1, 3), 2)   # głośność 7
    test("dwa elementy",         st.query(3, 4), 4)   # głośność 5 > 2

    print("\n=== Testy głośności ===")

    test("loudest_voice całość", st.loudest_voice(0, 5), 7)
    test("loudest_voice prawy",  st.loudest_voice(3, 5), 5)

    print("\n=== Jeden element ===")

    st_one = SegmentTree([42])
    test("n=1 query",         st_one.query(0, 0), 0)
    test("n=1 loudest_voice", st_one.loudest_voice(0, 0), 42)

    print("\n=== Remis (równe głośności) ===")

    st_tie = SegmentTree([5, 5, 5])
    test("remis – lewy wygrywa", st_tie.query(0, 2), 0)

    print("\n=== Maksimum na brzegach ===")

    st_edges = SegmentTree([9, 1, 1, 1, 8])
    test("max na lewym brzegu",  st_edges.query(0, 4), 0)   # głośność 9
    test("max na prawym brzegu", st_edges.query(1, 4), 4)   # głośność 8

    print("\n=== Większa tablica ===")

    import random
    random.seed(137)
    voices = [random.randint(0, 1000) for _ in range(500)]
    st_big = SegmentTree(voices)

    errors = 0
    for _ in range(1000):
        l = random.randint(0, 498)
        r = random.randint(l, 499)
        expected_idx = max(range(l, r + 1), key=lambda i: voices[i])
        got_idx = st_big.query(l, r)
        if voices[got_idx] != voices[expected_idx]:
            errors += 1
    status = "✅" if errors == 0 else "❌"
    print(f"  {status} 1000 losowych zapytań (n=500): {errors} błędów")

    print("\n=== Błędne wejścia ===")

    try:
        SegmentTree([])
        print("  ❌ Pusta lista: brak wyjątku")
    except ValueError:
        print("  ✅ Pusta lista: ValueError")

    try:
        st.query(3, 1)
        print("  ❌ l > r: brak wyjątku")
    except ValueError:
        print("  ✅ l > r: ValueError")

    try:
        st.query(-1, 3)
        print("  ❌ l < 0: brak wyjątku")
    except ValueError:
        print("  ✅ l < 0: ValueError")

    try:
        st.query(0, 99)
        print("  ❌ r poza zakresem: brak wyjątku")
    except ValueError:
        print("  ✅ r poza zakresem: ValueError")


if __name__ == "__main__":
    run_tests()
