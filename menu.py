import os
from nicegui import ui, app

from src.domain.dwarf import Dwarf
from src.domain.mine import Mine

from src.application.parser import parse_data

DEFAULT_DATA = """krasnal złoto 1 1
                kopalnia złoto 1 0 0
                glos 1 2 3"""

TESTS_DIR = './tests'

# NOWOŚĆ: Twoje własne nazwy przycisków
NAZWY_ALGORYTMOW = [
    "Optymalny Przydział Krasnoludów",
    "Patrol Księcia",
    "Dekametrowcy",
    "Wszystkie",
    "Elektroniczne księgi"
]

list_with_dwarves: list[Dwarf] = []
list_with_mines: list[Mine] = []
list_with_voices: list[int] = []


def get_test_files():
    if not os.path.exists(TESTS_DIR):
        return []
    return [f for f in os.listdir(TESTS_DIR) if os.path.isfile(os.path.join(TESTS_DIR, f))]


def create_ui():
    dostepne_pliki = get_test_files()
    
    # --- NAGŁÓWEK ---
    with ui.header(elevated=True).classes('items-center bg-blue-700 text-white flex no-wrap p-4'):
        ui.label('Projekt "Krasnoludki"').classes('text-2xl font-bold ml-auto mr-auto')

    # --- MENU BOCZNE (Z POPRAWKĄ STABILNOŚCI) ---
    # Dodano .props('behavior=desktop') aby menu nie znikało na mniejszych rozdzielczościach
    with ui.left_drawer(elevated=True, value=True, fixed=True).classes('bg-gray-100 p-4').props('behavior=desktop'):

        ui.label('Nawigacja').classes('text-xl font-bold mb-4')
        ui.button('Strona główna', on_click=lambda: ui.notify('Jesteś na stronie głównej')).classes('w-full mb-2')
        ui.button('Generator', on_click=lambda: ui.notify('Generator w budowie')).classes('w-full').props('outline')

    # --- GŁÓWNA ZAWARTOŚĆ ---
    with ui.row().classes('w-full p-6 flex-wrap md:flex-nowrap gap-8'):
        
        # LEWA KOLUMNA
        with ui.column().classes('w-full md:w-1/3 min-w-[280px]'):
            ui.label('Panel główny').classes('text-3xl font-bold mb-4')
            
            if dostepne_pliki:
                ui.label('Wybierz plik z katalogu ./tests/:').classes('text-sm text-gray-600 mb-1')
                komponent_wyboru = ui.select(options=dostepne_pliki, value=dostepne_pliki[0], label='Wybierz plik testowy').classes('w-full mb-2')
            else:
                ui.label('Brak plików w ./tests/! System użyje danych domyślnych.').classes('text-sm text-amber-700 bg-amber-100 p-2 rounded mb-2 font-medium')
                komponent_wyboru = None

            def wykonaj_wczytywanie():
                if komponent_wyboru and komponent_wyboru.value:
                    pelna_sciezka = os.path.join(TESTS_DIR, komponent_wyboru.value)
                    try:
                        list_with_dwarves, list_with_mines, list_with_voices = parse_data(pelna_sciezka)
                        pole_wynikowe.push(f'[SUKCES] Wczytano plik: {komponent_wyboru.value}')
                    except Exception as e:
                        pole_wynikowe.push(f'[BŁĄD] Nie udało się otworzyć pliku: {e}')
                else:
                    pole_wynikowe.push('[INFO] Brak plików. Wczytano domyślny zestaw danych:')
                    for linia in DEFAULT_DATA.split('\n'):
                        pole_wynikowe.push(f'  > {linia}')

            ui.button('Wczytaj dane', on_click=wykonaj_wczytywanie).classes('w-full bg-green-600 text-white mb-4')
            
            ui.separator().classes('mb-4')
            
            # NOWOŚĆ: Pętla generująca przyciski o unikalnych nazwach
            ui.label('Algorytmy:').classes('text-sm text-gray-500 mb-1')
            for nazwa in NAZWY_ALGORYTMOW:
                ui.button(
                    nazwa, 
                    on_click=lambda n=nazwa: pole_wynikowe.push(f'[ALGORYTM] Uruchomiono: {n}')
                ).classes('w-full mb-2').props('outline color=primary')

        # PRAWA KOLUMNA
        with ui.column().classes('w-full md:w-3/5 flex-grow'):
            ui.label('Komunikaty systemu').classes('text-xl font-bold mb-4 text-gray-700')
            pole_wynikowe = ui.log(max_lines=20).classes('w-full h-96 border bg-gray-50 text-black shadow-inner p-4 font-mono text-sm')
            pole_wynikowe.push('System gotowy. Oczekiwanie na akcję użytkownika...')

    # --- STOPKA ---
    with ui.footer(elevated=True).classes('bg-blue-700 text-white p-3 text-center'):
        ui.label('Projekt na zaliczenie przedmiotu Algorytmy i struktury danych II - Mateusz Zaklikiewicz - Maksymilian Puchowicz - Jan Jankowski - Grupa 5').classes('text-sm mx-auto')


create_ui()
ui.run(title="Panel Kontrolny Projektu", port=8080)