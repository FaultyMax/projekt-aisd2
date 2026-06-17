import os
import tempfile
from datetime import datetime
from nicegui import ui, app

from src.domain.dwarf import Dwarf
from src.domain.mine import Mine
from generator_danych import generate_basic_data

from src.algorithms.min_cost_flow import generate_dist_matrix
from src.algorithms.optimal_assignment import OptimalAssignment

from src.algorithms.convex_hull import ConvexHull

from src.algorithms.segment_tree import SegmentTree

from src.algorithms.huffman import compress_file

# This code is so awful my only hope is tht I will never be allowed to write UI code ever again
# May Almighty God have mercy on all of us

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
        return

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
        return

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
    
    def pokaz_strone_glowna():
        widok_generatora.set_visibility(False)
        widok_glowny.set_visibility(True)
        # Zmieniamy style przycisków: Główna jest "pełna" (aktywna), Generator staje się obramowany (nieaktywny)
        btn_strona_glowna.props(remove='outline')
        btn_generator.props(add='outline')

    def pokaz_generator():
        widok_glowny.set_visibility(False)
        widok_generatora.set_visibility(True)
        # Zmieniamy style przycisków: Generator jest "pełny" (aktywny), Główna staje się obramowana (nieaktywna)
        btn_strona_glowna.props(add='outline')
        btn_generator.props(remove='outline')

    # --- NAGŁÓWEK ---
    with ui.header(elevated=True).classes('items-center bg-blue-700 text-white flex no-wrap p-4'):
        ui.label('Projekt "Krasnoludki"').classes('text-2xl font-bold ml-auto mr-auto')

    # --- MENU BOCZNE ---
    with ui.left_drawer(elevated=True, value=True, fixed=True).classes('bg-gray-100 p-4').props('behavior=desktop'):
        ui.label('Nawigacja').classes('text-xl font-bold mb-4')
        # Przypisujemy przyciski do zmiennych, aby funkcje powyżej mogły modyfikować ich stan
        btn_strona_glowna = ui.button('Strona główna', on_click=pokaz_strone_glowna).classes('w-full mb-2')
        btn_generator = ui.button('Generator', on_click=pokaz_generator).classes('w-full').props('outline')

    # ==========================================
    # WIDOK 1: STRONA GŁÓWNA (Domyślnie widoczna)
    # ==========================================
    with ui.column().classes('w-full') as widok_glowny:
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

    # ==========================================
    # WIDOK 2: GENERATOR (Domyślnie ukryty)
    # ==========================================
    with ui.column().classes('w-full p-6 items-center') as widok_generatora:
        widok_generatora.set_visibility(False)  # Na starcie jest schowany
        
        with ui.card().classes('w-full max-w-4xl p-8'):
            ui.label('Generator Danych Testowych').classes('text-3xl font-bold mb-6 text-blue-800')
            
            # Podział na 2 kolumny dla oszczędności miejsca (wymaga szerokiego ekranu, zwija się na małym)
            with ui.grid(columns=2).classes('w-full gap-x-8 gap-y-4'):
                
                # --- Opcje Krasnali ---
                ile_krasnali = ui.number('Ilość krasnali', value=20, min=1, format='%d').classes('w-full')
                with ui.row().classes('w-full items-center gap-2'):
                    k_przedzial_a = ui.number('Przedział krasnali (a)', value=1, min=1).classes('w-2/5')
                    ui.label('-').classes('mt-4 font-bold')
                    k_przedzial_b = ui.number('Przedział krasnali (b)', value=3, min=1).classes('w-2/5')
                
                # --- Opcje Kopalni ---
                ile_kopalni = ui.number('Ilość kopalni', value=5, min=1, format='%d').classes('w-full')
                pojemnosc_kopalni = ui.number('Pojemność wszystkich kopalni', value=30, min=1, format='%d').classes('w-full')
                
                mineraly = ui.input('Krotka z minerałami (po przecinku)', value='złoto, srebro, miedź').classes('w-full')
                ui.space()  # Puste miejsce dla zachowania proporcji siatki
                
                # --- Współrzędne ---
                with ui.row().classes('w-full items-center gap-2'):
                    zakres_x_a = ui.number('Zakres X min', value=-100).classes('w-2/5')
                    ui.label('do').classes('mt-4')
                    zakres_x_b = ui.number('Zakres X max', value=100).classes('w-2/5')
                
                with ui.row().classes('w-full items-center gap-2'):
                    zakres_y_a = ui.number('Zakres Y min', value=-100).classes('w-2/5')
                    ui.label('do').classes('mt-4')
                    zakres_y_b = ui.number('Zakres Y max', value=100).classes('w-2/5')

                # --- Głosy i Zapytania ---
                ile_glosow = ui.number('Ilość głosów', value=30, min=1, format='%d').classes('w-full')
                with ui.row().classes('w-full items-center gap-2'):
                    glosy_a = ui.number('Zakres głosów (a>0)', value=1, min=1).classes('w-2/5')
                    ui.label('do').classes('mt-4')
                    glosy_b = ui.number('Zakres głosów max (b)', value=20, min=1).classes('w-2/5')

                ile_zapytan = ui.number('Ilość zapytań', value=5, min=1, format='%d').classes('w-full')
                ui.space()
                
            ui.separator().classes('my-6')
            
            # --- Zapis i Generowanie ---
            with ui.row().classes('w-full items-center justify-between'):
                with ui.row().classes('items-center gap-4'):
                    zapisz_switch = ui.switch('Zapisz do pliku', value=False).classes('font-bold')
                    # Pole nazwy pliku wyświetli się TYLKO gdy switch jest włączony (magia bind_visibility)
                    nazwa_pliku = ui.input('Nazwa pliku', value='wygenerowane_dane.txt').bind_visibility_from(zapisz_switch, 'value')

                def wykonaj_generowanie():

                    global list_with_dwarves, list_with_mines, list_with_voices, list_with_attacks

                    # Tutaj możesz pobrać wszystkie wartości poprzez .value i przekazać do swojego generatora
                    
                    dwarf_count = int(ile_krasnali.value)
                    dwarf_pref_range = (int(k_przedzial_a.value), int(k_przedzial_b.value))
                    mine_count = int(ile_kopalni.value)
                    minerals = tuple(mineraly.value.split(", "))
                    mine_capacity = int(pojemnosc_kopalni.value)
                    
                    voice_count = int(ile_glosow.value)

                    list_with_dwarves, list_with_mines, list_with_voices, list_with_attacks = generate_basic_data(
                                        dwarf_count, dwarf_pref_range, mine_count, minerals, mine_capacity,
                                        (zakres_x_a.value, zakres_x_b.value), (zakres_y_a.value, zakres_y_b.value),
                                        voice_count, (int(glosy_a.value), int(glosy_b.value)), int(ile_zapytan.value), 
                                        zapisz_switch.value, nazwa_pliku.value
                                        )
                    
                    komunikat = f"Wygenerowano pomyślnie! Krasnale: {ile_krasnali.value}, Kopalnie: {ile_kopalni.value}."
                    
                    if zapisz_switch.value:
                        komunikat += f" Zapisano do: {nazwa_pliku.value}"
                    
                    # Powiadomienie na ekranie (zielony toast)
                    ui.notify(komunikat, color='positive', position='top-right')

                ui.button('GENERUJ DANE', on_click=wykonaj_generowanie).classes('bg-purple-600 text-white font-bold px-8 py-2')

    # --- STOPKA ---
    with ui.footer(elevated=True).classes('bg-blue-700 text-white p-3 text-center'):
        ui.label('Projekt na zaliczenie przedmiotu Algorytmy i struktury danych II - Mateusz Zaklikiewicz - Maksymilian Puchowicz - Jan Jankowski - Grupa 5').classes('text-sm mx-auto')


create_ui()
ui.run(title="Panel Kontrolny Projektu", port=8080)
