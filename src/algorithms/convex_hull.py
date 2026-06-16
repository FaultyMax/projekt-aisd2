
from src.domain.mine import Mine
from math import atan2


class ConvexHull:
    '''Oblicza otoczkę wypukłą zbioru kopalni algorytmem Grahama.
    
        Attribiutes:
        __mines(list[mine])- przechowuje kopalnie
        __hull (list[mine])- przechowuje punkty w kolejnosci otoczki
    '''

    def __init__(self, mines: list[Mine]):
        self.__mines = mines
        self.__history = []  # Będzie przechowywać stan stosu w każdym kroku
        self.__hull = self.__compute_hull()

    @property
    def hull(self) -> list[Mine]:
        '''Zwraca listę kopalni tworzących otoczkę w kolejności Counter-Clockwise.'''
        return self.__hull

    @property
    def mines(self) -> list[Mine]:
        '''Zwraca liste kopalni'''
        return self.__mines

    @property
    def history(self):
        return self.__history

    def __compute_hull(self) -> list[Mine]:
        n = len(self.__mines)
        if n < 3:
            return self.__mines

        # Code from Hell
        # fair enough ^
        # added a getter for mines.position it's good now
        
        pivot_mine = min(self.__mines, key=lambda m: (m.position[1], m.position[0]))  # position[0]= x, position[1]= y

        def get_angle(mine):
            # Obliczamy kąt względem pivota
            return atan2(mine.position[1] - pivot_mine.position[1], 
                         mine.position[0] - pivot_mine.position[0])

        def get_dist_sq(mine):
            # Kwadrat odległości dla optymalizacji (brak sqrt)
            return (mine.position[0] - pivot_mine.position[0])**2 + \
                   (mine.position[1] - pivot_mine.position[1])**2

        # Sortowanie reszty punktów według kąta, a potem odległości
        sorted_mines = sorted(
            [m for m in self.__mines if m != pivot_mine],
            key=lambda m: (get_angle(m), get_dist_sq(m))
        )

        # Graham
        stack = [pivot_mine, sorted_mines[0]]
        self.__history.append(list(stack))  # stan początkowy

        for i in range(1, len(sorted_mines)):
            while len(stack) > 1:
                # Sprawdza orientację trzech punktów (p1, p2, p3)
                p1 = stack[-2].position
                p2 = stack[-1].position
                p3 = sorted_mines[i].position
                
                # (x2-x1)(y3-y1) - (y2-y1)(x3-x1)
                val = (p2[0] - p1[0]) * (p3[1] - p1[1]) - \
                      (p2[1] - p1[1]) * (p3[0] - p1[0])

                if val <= 0:  # 0 to punkty współliniowe, <0 to skręt w prawo
                    stack.pop()
                else:
                    break
            stack.append(sorted_mines[i])
            self.__history.append(list(stack)) # Zapisujemy każdy krok

        #krok domykający (do wiz)
        self.__history.append(list(stack) + [pivot_mine])

        return stack
