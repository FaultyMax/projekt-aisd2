from nicegui import ui
import os

# Lista minerałów
MINERALS = [
    "złoto", "srebro", "miedź", "żelazo", "rtęć", "ołów", 
    "cynk", "nikiel", "cyna", "tytan", "magnez", "kobalt", "mithril"
]

# Przechowywanie danych
dwarves = []
mines = []
votes = []

def add_dwarf():
    dwarves.append({'x': 0.0, 'y': 0.0, 'minerals': []})
    update_dwarf_ui()

def add_mine():
    mines.append({'type': MINERALS[0], 'cap': 1, 'x': 0.0, 'y': 0.0})
    update_mine_ui()

def add_vote():
    votes.append(0) # Domyślna wartość głosu
    update_vote_ui()

def update_dwarf_ui():
    dwarf_container.clear()
    with dwarf_container:
        for i, d in enumerate(dwarves):
            with ui.row().classes('items-center'):
                ui.number(label='X', value=d['x'], on_change=lambda e, i=i: dwarves[i].update(x=e.value)).classes('w-20')
                ui.number(label='Y', value=d['y'], on_change=lambda e, i=i: dwarves[i].update(y=e.value)).classes('w-20')
                ui.select(options=MINERALS, label='Minerały', multiple=True, value=d['minerals'], 
                    on_change=lambda e, i=i: dwarves[i].update(minerals=e.value)) \
                .classes('w-60')
                ui.button(icon='delete', on_click=lambda i=i: (dwarves.pop(i), update_dwarf_ui())).props('flat color=red')

def update_mine_ui():
    mine_container.clear()
    with mine_container:
        for i, m in enumerate(mines):
            with ui.row().classes('items-center'):
                ui.select(options=MINERALS, label='Typ minerału', value=m['type'], on_change=lambda e, i=i: mines[i].update(type=e.value)).classes('w-30')
                ui.number(label='Pojemność', value=m['cap'], format='%.0f', on_change=lambda e, i=i: mines[i].update(cap=int(e.value))).classes('w-20')
                ui.number(label='X', value=m['x'], on_change=lambda e, i=i: mines[i].update(x=e.value)).classes('w-20')
                ui.number(label='Y', value=m['y'], on_change=lambda e, i=i: mines[i].update(y=e.value)).classes('w-20')
                ui.button(icon='delete', on_click=lambda i=i: (mines.pop(i), update_mine_ui())).props('flat color=red')

def update_vote_ui():
    vote_container.clear()
    with vote_container:
        with ui.row().classes('items-center'):
            for i, v in enumerate(votes):
                ui.number(label=f'Głos {i+1}', value=v, on_change=lambda e, i=i: votes.__setitem__(i, int(e.value))).classes('w-24')
                ui.button(icon='close', on_click=lambda i=i: (votes.pop(i), update_vote_ui())).props('flat color=red dense')

def generate_file():
    folder_path = '../../tests'
    filename = 'dane.txt'
    
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"Utworzono folder: {os.path.abspath(folder_path)}")

    full_path = os.path.join(folder_path, filename)
    
    content = []
    for d in dwarves:
        minerals_str = ' '.join(d['minerals'])
        content.append(f"krasnal {d['x']} {d['y']} {minerals_str}")
    for m in mines:
        content.append(f"kopalnia {m['type']} {m['cap']} {m['x']} {m['y']}")
    votes_str = ' '.join(map(str, votes))
    content.append(f"glos {votes_str}")
    
    try:
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(content))
        
        # Wyświetlamy w konsoli pełną ścieżkę, żebyś mógł ją skopiować i otworzyć
        abs_path = os.path.abspath(full_path)
        print(f"✅ Plik został pomyślnie zapisany w: {abs_path}")
        ui.notify(f'Zapisano: {abs_path}', type='positive')
        
    except Exception as e:
        print(f"❌ Błąd zapisu: {e}")
        ui.notify(f'Błąd zapisu: {e}', type='negative')

# Interfejs
ui.label('Input Fine-Tuner').classes('text-h4')

with ui.card():
    ui.label('Krasnale').classes('text-h6')
    dwarf_container = ui.column()
    ui.button('Dodaj krasnala', on_click=add_dwarf, icon='add')

with ui.card():
    ui.label('Kopalnie').classes('text-h6')
    mine_container = ui.column()
    ui.button('Dodaj kopalnię', on_click=add_mine, icon='add')

with ui.card():
    ui.label('Głosy').classes('text-h6')
    vote_container = ui.row().classes('wrap') # Kontener na głosy
    ui.button('Dodaj głos', on_click=add_vote, icon='add')

ui.button('Zapisz do dane.txt', on_click=generate_file, icon='save').classes('w-full h-12')

# Inicjalizacja
update_dwarf_ui()
update_mine_ui()
update_vote_ui()

ui.run()
