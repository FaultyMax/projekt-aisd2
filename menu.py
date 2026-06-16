import os
from datetime import datetime
from nicegui import ui, app

from src.domain.dwarf import Dwarf
from src.domain.mine import Mine

from src.algorithms.min_cost_flow import generate_dist_matrix
from src.algorithms.optimal_assignment import OptimalAssignment

from src.algorithms.huffman import compress_file, decompress_file

#

from src.application.parser import parse_data

TESTS_DIR = './tests'
RESULTS = './results/' 

os.makedirs(RESULTS, exist_ok=True)

list_with_dwarves: list[Dwarf] = []
list_with_mines: list[Mine] = []
list_with_voices: list[int] = []


def uruchom_przydział_with_huffman(pole_wynikowe, dwarves, mines, *args):
    '''Uruchamia algorytmu MCMF i MaxFlow oraz zapisuje skompresowany wynik'''

    if not dwarves or not mines:
        pole_wynikowe.push('[INFO] Dane nie były załadowane. Nie uruchamiam algorytmu.')
        return

    pole_wynikowe.push('[START] Uruchamiam Algorytm SPFA, wynik z kompresją')

    dist = generate_dist_matrix(dwarves, mines)

    problemI_II = OptimalAssignment(list_with_dwarves, list_with_mines, dist)

    assigned, total_cost, F_star = problemI_II.solve()

    result_string = ' '.join(f"{dwarf.id}-{mine.id}" for dwarf, mine in assigned.items())

    print(result_string)

    # najpierw bez huffmana
    name = f"results/przydzial_krasnoludow-{datetime.now().strftime("%Y%m%d_%H_%M_%S")}.txt"
    with open(name, 'w', encoding='utf-8') as f:
        f.write(f"{result_string}\n")
        f.write(f"{total_cost}\n")
        f.write(f"{F_star}\n")

    # teraz tu huffman elegancko
    compress_file(name, name)

    pole_wynikowe.push(f'[SUCKES] Zapisano wynik do pliku {name}.')


def uruchom_przydział_without_huffman(pole_wynikowe, dwarves, mines, *args):
    '''Uruchamia algorytmu MCMF i MaxFlow oraz zapisuje wynik'''

    if not dwarves or not mines:
        pole_wynikowe.push('[INFO] Dane nie były załadowane. Nie uruchamiam algorytmu.')
        return

    pole_wynikowe.push('[START] Uruchamiam Algorytm SPFA, wynik bez kompresji')

    dist = generate_dist_matrix(dwarves, mines)

    problemI_II = OptimalAssignment(list_with_dwarves, list_with_mines, dist)

    assigned, total_cost, F_star = problemI_II.solve()

    result_string = ' '.join(f"{dwarf.id}-{mine.id}" for dwarf, mine in assigned.items())

    print(result_string)

    # i to tyle, no huffman
    name = f"results/przydzial_krasnoludow-{datetime.now().strftime("%Y%m%d_%H_%M_%S")}.txt"
    with open(name, 'w', encoding='utf-8') as f:
        f.write(f"{result_string}\n")
        f.write(f"{total_cost}\n")
        f.write(f"{F_star}\n")

    pole_wynikowe.push(f'[SUCKES] Zapisano wynik do pliku {name}.')


def uruchom_patrol_with_huffman(pole_wynikowe, _, mines, *args):
    
    pole_wynikowe.push('[START] Uruchamiam Programowanie Dynamiczne...')


def uruchom_patrol_without_huffman(pole_wynikowe):
    pole_wynikowe.push('[START] Uruchamiam Programowanie Dynamiczne...')


def uruchom_dekametrowców_with_huffman(pole_wynikowe):
    pole_wynikowe.push('[START] Uruchamiam Podział i Ograniczenia...')


def uruchom_dekametrowców_without_huffman(pole_wynikowe):
    pole_wynikowe.push('[START] Uruchamiam Podział i Ograniczenia...')


def uruchom_wszystkie_with_huffman(pole_wynikowe):
    pole_wynikowe.push('[START] Uruchamiam Podział i Ograniczenia...')


def uruchom_wszystkie_without_huffman(pole_wynikowe):
    pole_wynikowe.push('[START] Uruchamiam Podział i Ograniczenia...')


ALGORYTMY = {
    "Przydzielenie krasnoludków": (uruchom_przydział_without_huffman, uruchom_przydział_with_huffman),
    "Patrol Księcia": (uruchom_patrol_without_huffman, uruchom_patrol_with_huffman),
    "Dekametrowcy i atak na granicy": (uruchom_dekametrowców_without_huffman, uruchom_dekametrowców_with_huffman),
    "Uruchom wszystkie algorytmy": (uruchom_wszystkie_without_huffman, uruchom_wszystkie_with_huffman),
}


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

                global list_with_dwarves, list_with_mines, list_with_voices

                if komponent_wyboru and komponent_wyboru.value:
                    pelna_sciezka = os.path.join(TESTS_DIR, komponent_wyboru.value)
                    try:
                        list_with_dwarves, list_with_mines, list_with_voices = parse_data(pelna_sciezka)
                        pole_wynikowe.push(f'[SUKCES] Wczytano plik: {komponent_wyboru.value}')
                    except Exception as e:
                        pole_wynikowe.push(f'[BŁĄD] Nie udało się otworzyć pliku: {e}')
                else:
                    pole_wynikowe.push('[INFO] Brak plików. Wygeneruj pliki testowe z generatora!')

            def wypisz_dane():

                pole_wynikowe.push(f'Krasnoludy: \n{list_with_dwarves}\n')
                pole_wynikowe.push(f'Kopalnie: \n{list_with_mines}\n')
                pole_wynikowe.push(f'Głosy: \n{list_with_voices}\n')

            ui.button('Wczytaj dane', on_click=wykonaj_wczytywanie).classes('w-full bg-green-600 text-white mb-4')
            ui.button('Wypisz dane', on_click=wypisz_dane).classes('w-full bg-green-600 text-white mb-4')
            
            ui.separator().classes('mb-4')
            
            # NOWOŚĆ: Pętla generująca przyciski o unikalnych nazwach
            ui.label('Algorytmy:').classes('text-sm text-gray-500 mb-1')

            tryb_switch = ui.switch('Elektroniczne Księgi').classes('mb-4 font-bold text-blue-700')

            # Iterujemy po słowniku za pomocą .items()
            for nazwa, (func_off, func_on) in ALGORYTMY.items():
                ui.button(
                    nazwa, 
                    # Jeśli tryb_switch.value jest True -> wywołaj func_on()
                    # Jeśli jest False -> wywołaj func_off()
                    on_click=lambda f_off=func_off, f_on=func_on: 
                    f_on(pole_wynikowe, list_with_dwarves, list_with_mines, list_with_voices) 
                    if tryb_switch.value 
                    else f_off(pole_wynikowe, list_with_dwarves, list_with_mines, list_with_voices)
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