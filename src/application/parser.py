from src.domain.mine import Mine
from src.domain.dwarf import Dwarf


def parse_data(path: str) -> tuple[list[Dwarf], list[Mine], list[int], list[tuple[int, int]]]:
    '''
    Przetwarza dane testowe z pliku w formacie generowanym przez generator.
    
    Returns:
        tuple: (lista krasnali, lista kopalni, lista głosów, lista atakóœ)
    '''

    with open(path, "rt") as file:
        
        list_with_dwarves: list[Dwarf] = []
        list_with_mines: list[Mine] = []
        list_with_voices: list[int] = []
        list_with_attacks: list[tuple[int, int]] = []

        for line in file:
            parts = line.strip("\n").split(" ")

            match parts:
                # Oczekujemy formatu: krasnal pos_x pos_y minerał1 minerał2 ...
                case ["krasnal", pos_x, pos_y, *minerals]:
                    position = (float(pos_x), float(pos_y))
                    new_dwarf = Dwarf(tuple(minerals), position)
                    list_with_dwarves.append(new_dwarf)
                    
                # Oczekujemy formatu: kopalnia cap pos_x pos_y 
                case ["kopalnia", type, capacity, point_x, point_y]:
                    mine_capacity = int(capacity)
                    mine_position = (float(point_x), float(point_y))
                    new_mine = Mine(type, mine_capacity, mine_position)
                    
                    list_with_mines.append(new_mine)

                case ["glos", *voices]:
                    for voice in voices:
                        list_with_voices.append(int(voice))

                case ["atak", *attack_pairs]:
                    # np. atak (0-3) (1-10) (5-13)
                    for pair in attack_pairs:
                        pair = pair.strip("()")
                        a, b = pair.split('-')
                        list_with_attacks.append((int(a), int(b)))

                case _:
                    print(f"Couldn't parse line: {line.strip()}")

        return (list_with_dwarves, list_with_mines, list_with_voices, list_with_attacks)
