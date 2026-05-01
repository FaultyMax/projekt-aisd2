import random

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


def generate_dwarves():

    print("\n⚙️ GENEROWANIE KRASNOLUDÓW ⚙️\n")

    dwarf_count = parse_int_input("Ile krasnoludów wygenerować ")

    pool_size = parse_int_input(f"Ile minerałów ma być w puli? (ilość w bazie: {len(MINERALS)}) :")

    #  TODO :: dodać protokół gdzie pool_size > len(MINERALS) 

    mineral_pool = random.sample(MINERALS, pool_size)

    min_pref = parse_int_input("Minimalna liczba minerałów w preferencjach krasnala: ")
    max_pref = parse_int_input("Maksymalna liczba minerałów w preferencjach krasnala: ")

    if max_pref > pool_size:
        max_pref = pool_size

    if min_pref > max_pref:
        min_pref = max_pref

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


def main():
    generate_dwarves()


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
