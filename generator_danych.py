import random

# Zdecydowanie przyda się tu dobra dokumentacja

MINERALS = [
    "złoto",
    "srebro",
    "miedź",
    "żelazo",
    "rtęć",
    "ołów",
    "cynk",
    "nikiel",
    "cyna",
    "tytan",
    "magnez",
    "kobalt",
    "mithril"
]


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


def generate_only_dwarves(dwarf_count=None, pool_size=None, min_pref=None, max_pref=None, filename=None, fixed_pool=None):

    print("\n⚙️ GENEROWANIE KRASNOLUDÓW ⚙️\n")

    if dwarf_count is None:
        dwarf_count = parse_int_input("Ile krasnoludów wygenerować ")

    if pool_size is None:
        pool_size = parse_int_input(f"Ile minerałów ma być w puli? (ilość w bazie: {len(MINERALS)}) :")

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

    if filename is None:
        filename = input("Nazwij plik ")

    if not filename.endswith(".txt"):
        filename += ".txt"
        filename = "tests/" + filename

    with open(filename, "w", encoding="utf-8") as file:
        for i in range(dwarf_count):
            pref_count = random.randint(min_pref, max_pref)
            preferences = random.sample(mineral_pool, pref_count)

            line = "krasnal, " + ", ".join(preferences)
            file.write(line + "\n")


def generate_only_mines():

    print("\n⛏️ GENEROWANIE KOPALNI ⛏️\n")

    mine_count = parse_int_input("Ile kopalni wygenerować ")

    mine_capacity = parse_int_input("Maksymalna pojemność wszystkich kopalni ")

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

            line = f"kopalnia, {type}, {cap}, {x}, {y}"
            file.write(line + "\n")


def main():
    #  generate_only_dwarves(100, 6, 1, 6, "krasnale", fixed_pool=["cynk", "magnez", "tytan", "mithril", "miedź", "żelazo"])
    #  generate_only_mines()
    pass


if __name__ == "__main__":
    main()

'''

Generator Krasnali ->
* zakladamy ze mamy baze z nazwami mineralow  
wyznacz z bazy losowe nazwy mineralow
w zaleznosci od preferencji uzytkownika (granica dolna i gorna) daj liste z mineralami ( ilosc mineralow to granica gorna )
jeżeli użytkownik poda liczbę n-minerałów która przekracza ilość minerałów w bazie, stwórz listę z 
napisami (minerał1, minerał2, ..., n), oczywiście w preferencjach minerały nie mogą sie powtarzać

jak działa program?

generator pyta: wygenerować krasnale, kopalnie czy oba?

jesli uzytkownik chciał generować krasnale ->

generator pyta: ile minerałów będzie posiadać lista losowania? (Z której beda losowane minerały do preferencji)

generator pyta: ile minimalnie i maksymalnie powinien mieć minerałów w preferencjach?

rekord generowanych danych wygląda następujaco:
krasnal : mineral1, mineral2, mineral3, ...

generator pyta: jak nazwać plik gdzie wygenerowane będą dane?

'''
