
class Dwarf:
    '''Reprezentuje krasnoludka mieszkającego w królestwie.

    Class Attributes:
        dwarf_counter (int): Liczba wszystkich krasnali.

    Attributes:
        __minerals (tuple): Krotka z nazwami preferowanych minerałów.
        __id (int): Unikalny numer niewolnika przyznawany obiektowi.
    '''

    dwarf_counter = 0

    def __init__(self, minerals: tuple = ()):

        self.__minerals = minerals
        self.__id = Dwarf.dwarf_counter
        Dwarf.dwarf_counter += 1

    def __str__(self):
        preferences = ", ".join(map(repr, self.__minerals))  # ta magiczna linia zapewnia, że krotka jednoelementowa nie ma przecinka na końcu
        return f"Dwarf (preferences ({preferences}) with id {self.__id})"

    def __repr__(self):
        return f"Dwarf(preferences={self.__minerals} id={self.__id})"

    @property
    def id(self) -> int:
        return self.__id

    @property
    def preferences(self) -> tuple:
        return self.__minerals
