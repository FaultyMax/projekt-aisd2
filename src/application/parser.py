
from src.domain.mine import Mine
from src.domain.dwarf import Dwarf


# TODO : dokumentacji brakuje atrybutów.

def parse_data(path: str) -> tuple:
    '''Przetwarza dane testowe w formacie które generuje generator.'''

    with open(path, "rt") as file:
        
        list_with_dwarves: list = []
        list_with_mines: list = []
        list_with_voices: list = []

        for line in file:
            
            parts = line.strip("\n").split(" ")

            match parts:
                case ["krasnal", *minerals]:

                    new_dwarf = Dwarf(minerals)
                    
                    list_with_dwarves.append(new_dwarf)

                case ["kopalnia", type, capacity, point_x, point_y]:

                    mine_capacity = int(capacity)
                    mine_position = (float(point_x), float(point_y))

                    new_mine = Mine(type, mine_capacity, mine_position)

                    print(new_mine)

                case ["glos", *voices]:

                    for voice in voices:
                        list_with_voices.append(int(voice))

                case _:
                    print("Couldn't parse!")

        return (list_with_dwarves, list_with_mines, list_with_voices)
