class Dwarf:
    '''Reprezentuje krasnoludka mieszkającego w królestwie.

    Class Attributes:
        dwarf_counter (int): Liczba wszystkich krasnali.

    Attributes:
        __minerals (tuple): Krotka z nazwami preferowanych minerałów.
        __id (int): Unikalny numer przyznawany obiektowi.
        __position (tuple[float, float]): Pozycja (x, y) krasnoludka.
    '''

    dwarf_counter = 0

    def __init__(self, minerals: tuple = (), position: tuple[float, float] = (0.0, 0.0)):
        self.__minerals = minerals
        self.__id = Dwarf.dwarf_counter
        Dwarf.dwarf_counter += 1
        self.__position = position

    def __str__(self):
        preferences = ", ".join(map(repr, self.__minerals))
        # Dostęp do współrzędnych przez indeksy krotki
        return f"Dwarf (preferences ({preferences}), id {self.__id}, pos: {self.__position})"

    def __repr__(self):
        return f"Dwarf(preferences={self.__minerals}, id={self.__id}, position={self.__position})"

    @property
    def id(self) -> int:
        return self.__id

    @property
    def preferences(self) -> tuple:
        return self.__minerals

    @property
    def position(self) -> tuple[float, float]:
        return self.__position
    
    # dla łatwego wyciągania x i y
    @property
    def pos_x(self) -> float:
        return self.__position[0]
    
    @property
    def pos_y(self) -> float:
        return self.__position[1]
