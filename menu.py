import os
from nicegui import ui, app

# 1. Definicja domyślnych danych (fallback), gdy w katalogu nie ma plików
DEFAULT_DATA = """krasnal złoto 1 1
kopalnia złoto 1 0 0
glos 1 2 3"""

# Ścieżka do katalogu z testami[SUKCES] Wczytano plik: input0.txt
TESTS_DIR = './tests'


def get_test_files():
    """Funkcja skanująca katalog i zwracająca listę plików."""
    if not os.path.exists(TESTS_DIR):
        return []
    # Pobieramy tylko pliki z rozszerzeniami (pomijamy podkatalogi)
    return [f for f in os.listdir(TESTS_DIR) if os.path.isfile(os.path.join(TESTS_DIR, f))]


def create_ui():
    # Pobieramy listę dostępnych plików na starcie aplikacji
    dostepne_pliki = get_test_files()
    
    # --- NAGŁÓWEK ---
    with ui.header(elevated=True).classes('items-center bg-blue-700 text-white flex no-wrap p-4'):
        # Tytuł projektu zajmuje całą przestrzeń i centruje tekst dzięki ml-auto mr-auto
        ui.label('Projekt "Krasnoludki"').classes('text-2xl font-bold ml-auto mr-auto')

    # --- MENU BOCZNE ---
    with ui.left_drawer(elevated=True, value=True).classes('bg-gray-100 p-4'):
        ui.label('Nawigacja').classes('text-xl font-bold mb-4')
        ui.button('Strona główna', on_click=lambda: ui.notify('Jesteś na stronie głównej')).classes('w-full mb-2')
        ui.button('Generator', on_click=lambda: ui.notify('Generator w budowie')).classes('w-full').props('outline')

    # --- GŁÓWNA ZAWARTOŚĆ STRONY ---
    with ui.row().classes('w-full p-6 flex-wrap md:flex-nowrap gap-8'):
        
        # LEWA KOLUMNA: Kontrolki i przyciski
        with ui.column().classes('w-full md:w-1/3 min-w-[280px]'):
            ui.label('Panel główny').classes('text-3xl font-bold mb-4')
            
            # Dynamiczny wybór źródła danych w zależności od zawartości folderu
            if dostepne_pliki:
                ui.label('Wybierz plik z katalogu ./tests/:').classes('text-sm text-gray-600 mb-1')
                komponent_wyboru = ui.select(options=dostepne_pliki, value=dostepne_pliki[0], label='Wybierz plik testowy').classes('w-full mb-2')
            else:
                ui.label('Brak plików w ./tests/! System użyje danych domyślnych.').classes('text-sm text-amber-700 bg-amber-100 p-2 rounded mb-2 font-medium')
                komponent_wyboru = None

            # Funkcja uruchamiana po kliknięciu "Wczytaj dane"
            def wykonaj_wczytywanie():
                if komponent_wyboru and komponent_wyboru.value:
                    # Scenariusz A: Wybrano istniejący plik z dysku
                    pelna_sciezka = os.path.join(TESTS_DIR, komponent_wyboru.value)
                    try:
                        with open(pelna_sciezka, 'r', encoding='utf-8') as plik:
                            dane_do_parsera = plik.read()
                        
                        # Komunikat sukcesu i logowanie
                        pole_wynikowe.push(f'[SUKCES] Wczytano plik: {komponent_wyboru.value}')
                        
                        # TUTAJ przekazujesz `dane_do_parsera` do swojej funkcji parsującej, np.:
                        # uruchom_parser(dane_do_parsera)
                        
                    except Exception as e:
                        pole_wynikowe.push(f'[BŁĄD] Nie udało się otworzyć pliku: {e}')
                else:
                    # Scenariusz B: Brak plików, ładujemy domyślny string
                    pole_wynikowe.push('[INFO] Brak plików. Wczytano domyślny zestaw danych:')
                    # Wypisujemy linia po linii w oknie komunikatów dla czytelności
                    for linia in DEFAULT_DATA.split('\n'):
                        pole_wynikowe.push(f'  > {linia}')
                    
                    # TUTAJ przekazujesz string domyślny do swojego parsera, np.:
                    # uruchom_parser(DEFAULT_DATA)

            # Przycisk wyzwalający wczytywanie danych
            ui.button('Wczytaj dane', on_click=wykonaj_wczytywanie).classes('w-full bg-green-600 text-white mb-4')
            
            ui.separator().classes('mb-4')
            
            # Przyciski algorytmów (Podproblemy 1-5)
            ui.label('Algorytmy:').classes('text-sm text-gray-500 mb-1')
            for i in range(1, 6):
                ui.button(f'Podproblem {i}', 
                          on_click=lambda i=i: pole_wynikowe.push(f'[ALGORYTM] Uruchomiono proces dla: Podproblem {i}')
                          ).classes('w-full mb-2').props('outline color=primary')

        # PRAWA KOLUMNA: Pole wynikowe
        with ui.column().classes('w-full md:w-3/5 flex-grow'):
            ui.label('Komunikaty systemu').classes('text-xl font-bold mb-4 text-gray-700')
            pole_wynikowe = ui.log(max_lines=20).classes('w-full h-136 border bg-gray-50 text-black shadow-inner p-4 font-mono text-sm')
            pole_wynikowe.push('System gotowy. Oczekiwanie na akcję użytkownika...')

    # --- STOPKA (FOOTER) ---
    with ui.footer(elevated=True).classes('bg-blue-700 text-white p-3 text-center'):
        ui.label('Projekt na zaliczenie przedmiotu Algorytmy i struktury danych II - Mateusz Zaklikiewicz - Maksymilian Puchowicz - Jan Jankowski - Grupa 5').classes('text-sm mx-auto')


# Start aplikacji
create_ui()
ui.run(title="Panel Kontrolny Projektu", port=8080)
