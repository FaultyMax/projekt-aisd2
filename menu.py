import os
import tempfile
from datetime import datetime
from nicegui import ui, app

from src.domain.dwarf import Dwarf
from src.domain.mine import Mine

from src.algorithms.min_cost_flow import generate_dist_matrix
from src.algorithms.optimal_assignment import OptimalAssignment

from src.algorithms.convex_hull import ConvexHull

from src.algorithms.segment_tree import SegmentTree

from src.algorithms.huffman import compress_file

# This code is so awful my only hope is tht I will never be allowed to write UI code ever again

from src.application.parser import parse_data
from src.application.visualize_hull import visualize_convex_hull

TESTS_DIR = './tests'
RESULTS = './results/' 

os.makedirs(RESULTS, exist_ok=True)

list_with_dwarves: list[Dwarf] = []
list_with_mines: list[Mine] = []
list_with_voices: list[int] = []
list_with_attacks: list[tuple[int, int]] = []


def uruchom_przydział_with_huffman(pole_wynikowe, dwarves, mines, *args, **kwargs):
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

    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', suffix='.txt', delete=False) as tmp:
        # najpierw bez huffmana
        temp_name = tmp.name
        # Zapisz wyniki do pliku tymczasowego
        tmp.write(f"{result_string}\n")
        tmp.write(f"{total_cost}\n")
        tmp.write(f"{F_star}\n")

    final_name = f"results/przydzial_krasnoludow-{datetime.now().strftime('%Y%m%d_%H_%M_%S')}_comp.txt"

    # teraz tu huffman elegancko
    compress_file(temp_name, final_name)

    os.remove(temp_name)

    pole_wynikowe.push(f'[SUCKES] Zapisano wynik do pliku {final_name}.')


def uruchom_przydział_without_huffman(pole_wynikowe, dwarves, mines, *args, **kwargs):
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

    # i to tyle, bez huffmana
    name = f"results/przydzial_krasnoludow-{datetime.now().strftime("%Y%m%d_%H_%M_%S")}.txt"
    with open(name, 'w', encoding='utf-8') as f:
        f.write(f"{result_string}\n")
        f.write(f"{total_cost}\n")
        f.write(f"{F_star}\n")

    pole_wynikowe.push(f'[SUCKES] Zapisano wynik do pliku {name}.')


def uruchom_patrol_with_huffman(pole_wynikowe, _, mines, *args, **kwargs):

    if not mines:
        pole_wynikowe.push('[INFO] Dane nie były załadowane. Nie uruchamiam algorytmu.')
        return
    
    pole_wynikowe.push('[START] Uruchamiam Algorytm Grahama, wynik z kompresją')

    hull_finder = ConvexHull(mines)

    result = hull_finder.hull

    result_string = '-'.join(f"{mine.id}" for mine in result)

    for m in result:
        pole_wynikowe.push(f"- {m.mine_type} w lokalizacji {m.position}")

    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', suffix='.txt', delete=False) as tmp:
        # najpierw bez huffmana
        temp_name = tmp.name
        # Zapisz wyniki do pliku tymczasowego
        tmp.write(f"{result_string}\n")

    final_name = f"results/patrol_ksiecia-{datetime.now().strftime('%Y%m%d_%H_%M_%S')}_comp.txt"

    # teraz tu huffman elegancko
    compress_file(temp_name, final_name)

    os.remove(temp_name)

    pole_wynikowe.push(f'[SUCKES] Zapisano wynik do pliku {final_name}.')

    vis_switch = kwargs.get('vis_switch', False)

    if vis_switch:
        visualize_convex_hull(hull_finder)


def uruchom_patrol_without_huffman(pole_wynikowe, _, mines, *args, **kwargs):
    if not mines:
        pole_wynikowe.push('[INFO] Dane nie były załadowane. Nie uruchamiam algorytmu.')
        return
    
    pole_wynikowe.push('[START] Uruchamiam Algorytm Grahama, wynik z kompresją')

    hull_finder = ConvexHull(mines)

    result = hull_finder.hull

    result_string = '-'.join(f"{mine.id}" for mine in result)

    for m in result:
        pole_wynikowe.push(f"- {m.mine_type} w lokalizacji {m.position}")

    name = f"results/patrol_ksiecia-{datetime.now().strftime("%Y%m%d_%H_%M_%S")}.txt"
    with open(name, 'w', encoding='utf-8') as f:
        f.write(f"{result_string}\n")

    pole_wynikowe.push(f'[SUCKES] Zapisano wynik do pliku {name}.')

    vis_switch = kwargs.get('vis_switch', False)

    if vis_switch:
        visualize_convex_hull(hull_finder)


def uruchom_dekametrowców_with_huffman(pole_wynikowe, dwarves, mines, voices, attacks, **kwargs):

    if not voices or not attacks:
        pole_wynikowe.push('[INFO] Dane nie były załadowane. Nie uruchamiam algorytmu.')

    pole_wynikowe.push('[START] Uruchamiam Algorytm drzewa przedziałowego ')

    segment_tree = SegmentTree(voices)

    results = []

    for query in attacks:
        results.append(segment_tree.loudest_voice(query))

    result_string = ' '.join(f"{voice}" for voice in results)

    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', suffix='.txt', delete=False) as tmp:
        # najpierw bez huffmana
        temp_name = tmp.name
        # Zapisz wyniki do pliku tymczasowego
        tmp.write(f"{result_string}\n")

    final_name = f"results/dekametrowcy-{datetime.now().strftime('%Y%m%d_%H_%M_%S')}_comp.txt"

    # teraz tu huffman elegancko
    compress_file(temp_name, final_name)

    os.remove(temp_name)

    pole_wynikowe.push(f'[SUCKES] Zapisano wynik do pliku {final_name}.')


def uruchom_dekametrowców_without_huffman(pole_wynikowe, dwarves, mines, voices, attacks, **kwargs):

    if not voices or not attacks:
        pole_wynikowe.push('[INFO] Dane nie były załadowane. Nie uruchamiam algorytmu.')

    pole_wynikowe.push('[START] Uruchamiam Algorytm drzewa przedziałowego ')

    segment_tree = SegmentTree(voices)

    results = []

    for query in attacks:
        results.append(segment_tree.loudest_voice(query))

    result_string = ' '.join(f"{voice}" for voice in results)

    name = f"results/dekametrowcy-{datetime.now().strftime("%Y%m%d_%H_%M_%S")}.txt"
    with open(name, 'w', encoding='utf-8') as f:
        f.write(f"{result_string}\n")

    pole_wynikowe.push(f'[SUCKES] Zapisano wynik do pliku {name}.')


def uruchom_wszystkie_with_huffman(pole_wynikowe, dwarves, mines, voices, attacks, **kwargs):

    lines = []

    if dwarves and mines:
        
        pole_wynikowe.push('[START] Uruchamiam Algorytm SPFA.')

        dist = generate_dist_matrix(dwarves, mines)

        problemI_II = OptimalAssignment(list_with_dwarves, list_with_mines, dist)

        assigned, total_cost, F_star = problemI_II.solve()

        result_string_flow = ' '.join(f"{dwarf.id}-{mine.id}" for dwarf, mine in assigned.items())

        for i in result_string_flow, total_cost, F_star:
            lines.append(i)

        pole_wynikowe.push('[SUKCES] [1/3] Przydział, koszt i zysk zapisany!')

    else:
        pole_wynikowe.push("[INFO] Nie znaleziono krasnoludów i kopalni, pomijam Przydział")

    if mines:

        pole_wynikowe.push('[START] Uruchamiam Algorytm Grahama.')

        hull_finder = ConvexHull(mines)

        result = hull_finder.hull

        result_string = '-'.join(f"{mine.id}" for mine in result)

        lines.append(result_string)

        pole_wynikowe.push('[SUKCES] [2/3] Ścieżka patrolu wyznaczona!')

        vis_switch = kwargs.get('vis_switch', False)

        if vis_switch:
            visualize_convex_hull(hull_finder)

    else:
        pole_wynikowe.push("[INFO] Nie znaleziono kopalni, pomijam Patrol.")

    if voices and attacks:

        pole_wynikowe.push('[START] Uruchamiam Algorytm drzewa przedziałowego.')

        segment_tree = SegmentTree(voices)

        results = []

        for query in attacks:
            results.append(segment_tree.loudest_voice(query))

        result_string = ' '.join(f"{voice}" for voice in results)

        lines.append(result_string)

        pole_wynikowe.push('[SUKCES] [3/3] Najgłośniejsi krasnoludzi znalezieni!')

    else:
        pole_wynikowe.push("[INFO] Nie znaleziono głosów i ataków, pomijam obrone.")

    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', suffix='.txt', delete=False) as tmp:
        temp_name = tmp.name
        for line in lines:
            tmp.write(f"{line}\n")

    final_name = f"results/krasnoludki-{datetime.now().strftime('%Y%m%d_%H_%M_%S')}_comp.txt"

    # teraz tu huffman elegancko
    compress_file(temp_name, final_name)

    os.remove(temp_name)

    pole_wynikowe.push(f'[SUCKES] Zapisano wszystkie wyniki do pliku {final_name} z kompresją.')


def uruchom_wszystkie_without_huffman(pole_wynikowe, dwarves, mines, voices, attacks, **kwargs):

    lines = []

    if dwarves and mines:
        
        pole_wynikowe.push('[START] Uruchamiam Algorytm SPFA.')

        dist = generate_dist_matrix(dwarves, mines)

        problemI_II = OptimalAssignment(list_with_dwarves, list_with_mines, dist)

        assigned, total_cost, F_star = problemI_II.solve()

        result_string_flow = ' '.join(f"{dwarf.id}-{mine.id}" for dwarf, mine in assigned.items())

        for i in result_string_flow, total_cost, F_star:
            lines.append(i)

        pole_wynikowe.push('[SUKCES] [1/3] Przydział, koszt i zysk zapisany!')

    else:
        pole_wynikowe.push("[INFO] Nie znaleziono krasnoludów i kopalni, pomijam Przydział")

    if mines:

        pole_wynikowe.push('[START] Uruchamiam Algorytm Grahama.')

        hull_finder = ConvexHull(mines)

        result = hull_finder.hull

        result_string = '-'.join(f"{mine.id}" for mine in result)

        lines.append(result_string)

        pole_wynikowe.push('[SUKCES] [2/3] Ścieżka patrolu wyznaczona!')

        vis_switch = kwargs.get('vis_switch', False)

        if vis_switch:
            visualize_convex_hull(hull_finder)

    else:
        pole_wynikowe.push("[INFO] Nie znaleziono kopalni, pomijam Patrol.")

    if voices and attacks:

        pole_wynikowe.push('[START] Uruchamiam Algorytm drzewa przedziałowego.')

        segment_tree = SegmentTree(voices)

        results = []

        for query in attacks:
            results.append(segment_tree.loudest_voice(query))

        result_string = ' '.join(f"{voice}" for voice in results)

        lines.append(result_string)

        pole_wynikowe.push('[SUKCES] [3/3] Najgłośniejsi krasnoludzi znalezieni!')

    else:
        pole_wynikowe.push("[INFO] Nie znaleziono głosów i ataków, pomijam obrone.")

    name = f"results/krasnoludki-{datetime.now().strftime("%Y%m%d_%H_%M_%S")}.txt"
    with open(name, 'w', encoding='utf-8') as f:
        for line in lines:
            f.write(f"{line}\n")

    pole_wynikowe.push(f'[SUCKES] Zapisano wszystkie wyniki do pliku {name}.')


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

                global list_with_dwarves, list_with_mines, list_with_voices, list_with_attacks

                if komponent_wyboru and komponent_wyboru.value:
                    pelna_sciezka = os.path.join(TESTS_DIR, komponent_wyboru.value)
                    try:
                        list_with_dwarves, list_with_mines, list_with_voices, list_with_attacks = parse_data(pelna_sciezka)
                        pole_wynikowe.push(f'[SUKCES] Wczytano plik: {komponent_wyboru.value}')
                    except Exception as e:
                        pole_wynikowe.push(f'[BŁĄD] Nie udało się otworzyć pliku: {e}')
                else:
                    pole_wynikowe.push('[INFO] Brak plików. Wygeneruj pliki testowe z generatora!')

            def wypisz_dane():

                pole_wynikowe.push(f'Krasnoludy: \n{list_with_dwarves}\n')
                pole_wynikowe.push(f'Kopalnie: \n{list_with_mines}\n')
                pole_wynikowe.push(f'Głosy: \n{list_with_voices}\n')
                pole_wynikowe.push(f'Ataki: \n{list_with_attacks}\n')

            ui.button('Wczytaj dane', on_click=wykonaj_wczytywanie).classes('w-full bg-green-600 text-white mb-4')
            ui.button('Wypisz dane', on_click=wypisz_dane).classes('w-full bg-green-600 text-white mb-4')
            
            ui.separator().classes('mb-4')
            
            # NOWOŚĆ: Pętla generująca przyciski o unikalnych nazwach
            ui.label('Algorytmy:').classes('text-sm text-gray-500 mb-1')

            tryb_switch = ui.switch('Elektroniczne Księgi').classes('mb-4 font-bold text-blue-700')
            vis_switch = ui.switch('Wizualizacja').classes('mb-4 font-bold text-blue-700')

            # Iterujemy po słowniku za pomocą .items()
            for nazwa, (func_off, func_on) in ALGORYTMY.items():
                ui.button(
                    nazwa, 
                    # Jeśli tryb_switch.value jest True -> wywołaj func_on()
                    # Jeśli jest False -> wywołaj func_off()
                    on_click=lambda f_off=func_off, f_on=func_on: 
                    f_on(pole_wynikowe, list_with_dwarves, list_with_mines, list_with_voices, list_with_attacks, vis_switch=vis_switch.value) 
                    if tryb_switch.value 
                    else f_off(pole_wynikowe, list_with_dwarves, list_with_mines, list_with_voices, list_with_attacks, vis_switch=vis_switch.value)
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