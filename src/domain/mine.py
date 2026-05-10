
class Mine:
    '''Reprezentuje kopalnie znajdującą się w królestwie.

    Class Attributes:
        mine_counter (int): Liczba wszystkich wykopalisk.

    Attributes:
        __mine_type (str): Nazwa surowca wydobywanego w kopalni.
        __capacity (int): Liczba określająca ile krasnali może pracować w kopalni.
        __position (tuple[float, float]): Para x, y reprezentująca punkt na płaszczyźnie.
        __id (int): Unikalny numer przyznawany obiektowi.
    '''

    mine_counter = 0

    def __init__(self, mine_type: str, capacity: int, position: tuple[float, float]):

        self.__mine_type = mine_type
        self.__capacity = capacity
        self.__position = position
        self.__id = Mine.mine_counter
        Mine.mine_counter += 1

    def __str__(self):
        return f"Mine (type {self.__mine_type} with capacity {self.__capacity} located in {self.__position} with id {self.__id})"

    def __repr__(self):
        return f"Mine(type={self.__mine_type}, capacity={self.__capacity}, position={self.__position}, id={self.__id})"

    @property
    def id(self) -> int:
        return self.__id

    @property
    def mine_type(self) -> str:
        return self.__mine_type

    @property
    def capacity(self) -> int:
        return self.__capacity

    @property
    def position(self) -> tuple[float, float]:
        return self.__position
