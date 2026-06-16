import matplotlib.pyplot as plt
from matplotlib.widgets import Button
import matplotlib.animation as animation


class visualize_convex_hull:
    def __init__(self, hull_obj):
        self.hull_obj = hull_obj
        self.history = hull_obj.history
        self.step = 0
        self.anim = None  # Przechowuje obiekt animacji
        
        self.fig, self.ax = plt.subplots(figsize=(8, 6))
        plt.subplots_adjust(bottom=0.2)
        
        # Przyciski
        ax_prev = plt.axes([0.2, 0.05, 0.15, 0.075])
        ax_next = plt.axes([0.4, 0.05, 0.15, 0.075])
        ax_auto = plt.axes([0.6, 0.05, 0.15, 0.075])
        
        self.btn_prev = Button(ax_prev, 'Wstecz')
        self.btn_next = Button(ax_next, 'Dalej')
        self.btn_auto = Button(ax_auto, 'AUTO')
        
        self.btn_prev.on_clicked(self.prev_step)
        self.btn_next.on_clicked(self.next_step)
        self.btn_auto.on_clicked(self.toggle_auto)
        
        self.draw_step()
        plt.show()

    def toggle_auto(self, event):
        if self.anim and self.anim.running:
            self.anim.event_source.stop()
            self.anim.running = False
            self.btn_auto.label.set_text('AUTO')
        else:
            # Tworzymy animację, która wywołuje next_step co 500ms
            self.anim = animation.FuncAnimation(
                self.fig, self.next_step, frames=len(self.history),
                interval=500, repeat=False
            )
            self.anim.running = True
            self.btn_auto.label.set_text('STOP')

    def next_step(self, event=None):
        if self.step < len(self.history) - 1:
            self.step += 1
            self.draw_step()
        else:
            if hasattr(self, 'anim') and self.anim:
                self.anim.event_source.stop()
                self.btn_auto.label.set_text('AUTO')

    def prev_step(self, event=None):
        if self.step > 0:
            self.step -= 1
            self.draw_step()

    def draw_step(self):
        self.ax.clear()
        all_x = [m.position[0] for m in self.hull_obj.mines]
        all_y = [m.position[1] for m in self.hull_obj.mines]
        self.ax.scatter(all_x, all_y, color='gray', alpha=0.5)
        
        current_stack = self.history[self.step]
        sx = [m.position[0] for m in current_stack]
        sy = [m.position[1] for m in current_stack]
        
        self.ax.plot(sx, sy, 'r-o', linewidth=2)
        self.ax.set_title(f"Krok: {self.step + 1} / {len(self.history)}")
        plt.draw()
