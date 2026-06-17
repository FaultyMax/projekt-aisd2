
import random
from pathlib import Path
from src.domain.dwarf import Dwarf
from src.domain.mine import Mine

# TODO: add safeguards, maybe a better distribution algo, technically there can be a collision of points

MINERALS = [
    "złoto", "srebro", "miedź",
    "żelazo", "rtęć", "ołów",
    "cynk", "nikiel", "cyna",
    "tytan", "magnez", "kobalt",
    "mithril"
]


def parse_float_input(prompt: str):
    while True:
        try:
            value = float(input(prompt))
            return round(value, 2)
        except ValueError:
            print("Wymogiem jest podanie liczby wymiernej.")


def parse_int_input(prompt: str, min_value=1):
    while True:
        try:
            value = int(input(prompt))
            if value < min_value:
                print(f"Podaj liczbę >= {min_value}")
                continue
            return value
        except ValueError:
            print("Wymogiem jest podanie liczby całkowitej.")


def random_distribution(n, m):
    punkty = sorted(random.sample(range(1, m), n - 1))
    punkty = [0] + punkty + [m]
    return [punkty[i+1] - punkty[i] for i in range(n)]


def random_point(x_min, x_max, y_min, y_max):

    x = random.uniform(x_min, x_max)
    y = random.uniform(y_min, y_max)
    return (round(x, 2), round(y, 2))


def generate_basic_data(
    dwarf_count: int | None = None,
    dwarf_pref_range: tuple[int, int] | None = None,
    mine_count: int | None = None,
    minerals: tuple | None = None,
    mine_capacity: int | None = None,
    range_x: tuple[float, float] | None = None,
    range_y: tuple[float, float] | None = None,
    voice_count: int | None = None,
    voices_range: tuple[int, int] | None = None,
    query_count: int | None = None,
    save_to_file: bool = False,
    filename: str | None = None,
):
    '''Generuje przyjmowalne dane do algorytmów rozwiazujących problemy projektowe.'''

    dwarf_list = []
    mine_list = []
    voice_list = []

    if dwarf_count is None:
        dwarf_count = parse_int_input("NUMBER OF DWARVES NEEDED: ")

    if mine_count is None:
        mine_count = parse_int_input("NUMBER OF MINES NEEDED: ")

    if minerals is None:

        pool_size = parse_int_input("NUMBER OF MINERALS NEEDED: ")

        if len(MINERALS) >= pool_size:
            minerals = tuple(random.sample(MINERALS, pool_size))
        else:
            minerals = tuple(["minerał" + str(i) for i in range(1, pool_size+1)])

    if dwarf_pref_range is None:  # Fine, then we do 1 to len(minerals)
        dwarf_pref_range = (1, len(minerals))

    if mine_capacity is None or mine_capacity < dwarf_count:
        mine_capacity = dwarf_count

    if range_x is None:
        x_min = parse_float_input("MINIMUM X-AXIS VALUE: ")
        x_max = parse_float_input("MAXIMUM X-AXIS VALUE: ")
        range_x = (x_min, x_max)

    if range_y is None:
        y_min = parse_float_input("MINIMUM Y-AXIS VALUE: ")
        y_max = parse_float_input("MAXIMUM Y-AXIS VALUE: ")
        range_y = (y_min, y_max)

    if voice_count is None:
        voice_count = parse_int_input("NUMBER OF VOICES: ")

    if voices_range is None:
        voice_min = parse_int_input("MINIMUM VOICE VOLUME: ")
        voice_max = parse_int_input("MAXIMUM VOICE VOLUME: ")
        voices_range = (voice_min, voice_max)

    if query_count is None:
        query_count = parse_int_input("NUMBER OF QUERIES: ")

    # Now we can start generating

    print(mine_count)
    print(mine_capacity)
    print(type(mine_count))
    print(type(mine_capacity))

    capacity_range = random_distribution(mine_count, mine_capacity)

    dwarf_list = [Dwarf(tuple(random.sample(minerals, random.randint(dwarf_pref_range[0], dwarf_pref_range[1]))), random_point(range_x[0], range_x[1], range_y[0], range_y[1])) for x in range(dwarf_count)]
    mine_list = [Mine(random.choice(minerals), capacity_range[x], random_point(range_x[0], range_x[1], range_y[0], range_y[1])) for x in range(mine_count)]
    voice_list = [random.randint(voices_range[0], voices_range[1]) for x in range(voice_count)]
    attack_list = []
    for _ in range(query_count):
        a = random.randint(0, voice_count-1)
        b = random.randint(0, voice_count-1)
        if a > b:
            a, b = b, a
        attack_list.append((a, b))

    # save it if you want

    if save_to_file:

        if filename is None:
            filename = input("FILENAME: ")

        if not filename.endswith(".txt"):
            filename += ".txt"

        Path("tests").mkdir(exist_ok=True)

        if not filename.startswith("tests/"):
            filename = f"tests/{filename}"

        with open(filename, "w", encoding="utf-8") as f:

            for dwarf in dwarf_list:
                f.write(f"krasnal {dwarf.position[0]} {dwarf.position[1]} {" ".join(dwarf.preferences)}\n")

            for mine in mine_list:
                f.write(f"kopalnia {mine.mine_type} {mine.capacity} {mine.position[0]} {mine.position[1]}\n")

            f.write(f"glos {" ".join([str(x) for x in voice_list])}\n")

            f.write(f"atak {' '.join([f'({x[0]}-{x[1]})' for x in attack_list])}")

    return dwarf_list, mine_list, voice_list, attack_list


def generate_only_dwarves(dwarf_count=None, pool_size=None, min_pref=None, max_pref=None, filename=None, fixed_pool=None):
    print("\n⚙️ GENEROWANIE KRASNOLUDÓW ⚙️\n")

    if dwarf_count is None:
        dwarf_count = parse_int_input("Ile krasnoludów wygenerować: ")

    if pool_size is None:
        pool_size = parse_int_input(f"Ile minerałów ma być w puli? (ilość w bazie: {len(MINERALS)}) :")

    # Logika puli minerałów (bez zmian)
    if pool_size > len(MINERALS):
        print("liczba przekroczyła liczbę elementów w bazie, wpisane będą minerały generyczne...")
        new_list = ["minerał" + str(i) for i in range(1, pool_size+1)]
        mineral_pool = random.sample(new_list, pool_size)
    else:
        mineral_pool = random.sample(MINERALS, pool_size)

    if fixed_pool:
        mineral_pool = fixed_pool

    if min_pref is None:
        min_pref = parse_int_input("Minimalna liczba minerałów w preferencjach krasnala: ")
    if max_pref is None:
        max_pref = parse_int_input("Maksymalna liczba minerałów w preferencjach krasnala: ")

    if max_pref > pool_size:
        max_pref = pool_size
    if min_pref > max_pref:
        min_pref = max_pref

    # Pobieranie granic dla pozycji
    print("Podaj granice obszaru dla pozycji:")
    x_min = float(input("Minimalny punkt x: "))
    x_max = float(input("Maksymalny punkt x: "))
    y_min = float(input("Minimalny punkt y: "))
    y_max = float(input("Maksymalny punkt y: "))

    if filename is None:
        filename = input("Nazwij plik: ")

    if not filename.endswith(".txt"):
        filename += ".txt"
    # Zapewnienie ścieżki (opcjonalnie, jeśli katalog istnieje)
    filename = "tests/" + filename

    with open(filename, "w", encoding="utf-8") as file:
        for i in range(dwarf_count):
            pref_count = random.randint(min_pref, max_pref)
            preferences = random.sample(mineral_pool, pref_count)
            
            # Generowanie pozycji
            pos_x, pos_y = random_point(x_min, x_max, y_min, y_max)

            # Format zapisu dostosowany do parsera: 
            # krasnal x y min1 min2...
            line = f"krasnal {pos_x} {pos_y} {' '.join(preferences)}"
            file.write(line + "\n")
            
    print(f"Wygenerowano {dwarf_count} krasnoludów w pliku {filename}")


def generate_only_mines():

    print("\n⛏️ GENEROWANIE KOPALNI ⛏️\n")

    mine_count = parse_int_input("Ile kopalni wygenerować: ")
    mine_capacity = parse_int_input("Maksymalna pojemność wszystkich kopalni: ")

    if mine_count > mine_capacity:
        print(f"BŁĄD: Liczba kopalń ({mine_count}) nie może być większa niż całkowita pojemność ({mine_capacity}).")
        print("Każda kopalnia musi otrzymać przynajmniej 1 jednostkę pojemności.")
        return

    # TODO: Dodam zaawansowaną funkcje generującą przedziały, póki co jest to

    capacity_range = random_distribution(mine_count, mine_capacity)

    pool_size = parse_int_input(f"Ile minerałów ma być w puli? (ilość w bazie: {len(MINERALS)}) :")

    if pool_size > len(MINERALS):
        print("liczba przekroczyła liczbę elementów w bazie, wpisane będą minerały generyczne...")
        new_list = ["minerał" + str(i) for i in range(1, pool_size+1)]
        mineral_pool = random.sample(new_list, pool_size)
    else:
        mineral_pool = random.sample(MINERALS, pool_size)

    x_min = float(input("Minimalny punkt x "))
    x_max = float(input("Maksymalny punkt x "))
    y_min = float(input("Minimalny punkt y "))
    y_max = float(input("Maksymalny punkt y "))

    filename = input("Nazwij plik ")

    if not filename.endswith(".txt"):
        filename += ".txt"
        filename = "tests/" + filename

    with open(filename, "w", encoding="utf-8") as file:
        for i in range(mine_count):
            
            type = random.choice(mineral_pool)
            cap = capacity_range[i]
            mine_position = random_point(x_min, x_max, y_min, y_max)
            x, y = mine_position

            line = f"kopalnia {type} {cap} {x} {y}"
            file.write(line + "\n")


def main():
    #  generate_only_dwarves(100, 6, 1, 6, "krasnale", fixed_pool=["cynk", "magnez", "tytan", "mithril", "miedź", "żelazo"])
    #  generate_only_mines()
    generate_basic_data(
        5000, (3, 6), 300, tuple(MINERALS[:11]), 5500, (-1500, 1500), (-1500, 1500), 600, (1, 250), 40, True, "test3"
    )


if __name__ == "__main__":
    main()
