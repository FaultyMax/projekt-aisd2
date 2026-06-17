def compute_lps_array(pattern):
    """Oblicza tablicę najdłuższych prefiksów będących jednocześnie sufiksami."""
    m = len(pattern)
    lps = [0] * m
    length = 0
    i = 1
    
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search_in_file(file_path, pattern):
    """Przeszukuje plik w poszukiwaniu wzorca przy użyciu algorytmu KMP."""
    if not pattern:
        return []

    lps = compute_lps_array(pattern)
    results = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            # Przeszukiwanie linia po linii dla oszczędności pamięci
            for line_num, line in enumerate(file, 1):
                i = 0  # indeks dla tekstu (linii)
                j = 0  # indeks dla wzorca
                
                while i < len(line):
                    if pattern[j] == line[i]:
                        i += 1
                        j += 1
                    
                    if j == len(pattern):
                        results.append((line_num, i - j))
                        j = lps[j - 1]
                    elif i < len(line) and pattern[j] != line[i]:
                        if j != 0:
                            j = lps[j - 1]
                        else:
                            i += 1
                            
    except FileNotFoundError:
        print("Nie znaleziono pliku.")
        return None
        
    return results

# Przykład użycia:
#findings = kmp_search_in_file('../../tests/test.txt', 'srebro')
#for line, pos in findings:
#    print(f"Znaleziono w linii {line} na pozycji {pos}")
