import matplotlib.pyplot as plt
from matplotlib.widgets import Button

class visualize_convex_hull:
    def __init__(self, hull_obj):
        self.hull_obj = hull_obj
        self.history = hull_obj.history
        self.step = 0
        
        self.fig, self.ax = plt.subplots(figsize=(8, 6))
        plt.subplots_adjust(bottom=0.2) # Miejsce na przyciski
        
        self.draw_step()
        
        # Przyciski
        ax_prev = plt.axes([0.3, 0.05, 0.15, 0.075])
        ax_next = plt.axes([0.55, 0.05, 0.15, 0.075])
        self.btn_prev = Button(ax_prev, 'Wstecz')
        self.btn_next = Button(ax_next, 'Dalej')
        
        self.btn_prev.on_clicked(self.prev_step)
        self.btn_next.on_clicked(self.next_step)
        plt.show()

    def draw_step(self):
        self.ax.clear()
        
        #Kopalnie
        all_x = [m.position[0] for m in self.hull_obj.mines]
        all_y = [m.position[1] for m in self.hull_obj.mines]
        self.ax.scatter(all_x, all_y, color='gray', alpha=0.5)
        
        # Pobierz aktualny stos (już bez zbędnego pivota w krokach pośrednich)
        current_stack = self.history[self.step]
        
        sx = [m.position[0] for m in current_stack]
        sy = [m.position[1] for m in current_stack]
        
        # Rysowanie linii
        # Jeśli lista ma pivot na końcu (ostatni krok), to narysuje domknięcie.
        # Jeśli nie ma (kroki pośrednie), narysuje otwartą łamaną.
        self.ax.plot(sx, sy, 'r-o', linewidth=2)
        
        self.ax.set_title(f"Krok: {self.step + 1} / {len(self.history)}")
        plt.draw()
        
    def next_step(self, event):
        if self.step < len(self.history) - 1:
            self.step += 1
            self.draw_step()

    def prev_step(self, event):
        if self.step > 0:
            self.step -= 1
            self.draw_step()

# Użycie:
# viz = visualize_convex_hull(TwojaInstancjaConvexHull)
