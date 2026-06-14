import heapq
import os
import pickle
from collections import Counter


class Node:
    def __init__(self, char, freq):
        self.char = char
        self.freq = freq
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.freq < other.freq


def build_huffman_tree(text):
    freq = Counter(text)
    heap = [Node(char, f) for char, f in freq.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        node1 = heapq.heappop(heap)
        node2 = heapq.heappop(heap)
        merged = Node(None, node1.freq + node2.freq)
        merged.left = node1
        merged.right = node2
        heapq.heappush(heap, merged)
    return heap[0]


def build_codes(node, current_code, codes):
    if node is None:
        return
    if node.char is not None:
        codes[node.char] = current_code
    build_codes(node.left, current_code + "0", codes)
    build_codes(node.right, current_code + "1", codes)


def compress_file(input_path, output_path):
    # Odczyt pliku
    with open(input_path, 'r', encoding='utf-8') as f:
        text = f.read()

    if not text:
        return

    # Budowa drzewa i mapy kodów
    root = build_huffman_tree(text)
    codes = {}
    build_codes(root, "", codes)

    # Kodowanie tekstu
    encoded_text = "".join([codes[char] for char in text])
    
    # Padding (dopełnienie do pełnych bajtów)
    padding = 8 - (len(encoded_text) % 8)
    encoded_text += "0" * padding
    
    # Konwersja stringa bitów na bajty
    byte_array = bytearray()
    for i in range(0, len(encoded_text), 8):
        byte = encoded_text[i:i+8]
        byte_array.append(int(byte, 2))

    # Zapis do pliku (przechowujemy mapę kodów dla dekompresji)
    with open(output_path, 'wb') as f:
        pickle.dump((padding, codes, byte_array), f)


def decompress_file(input_path, output_path):
    # Odczyt pliku
    with open(input_path, 'rb') as f:
        padding, codes, byte_array = pickle.load(f)

    # Konwersja bajtów na ciąg bitów
    bit_string = ""
    for byte in byte_array:
        # Formatujemy bajt jako 8-bitowy string
        bit_string += bin(byte)[2:].zfill(8)

    # Usunięcie paddingu
    if padding > 0:
        bit_string = bit_string[:-padding]

    # Odwrócenie słownika kodów (z {znak: kod} na {kod: znak})
    reverse_codes = {v: k for k, v in codes.items()}

    # Dekodowanie bitów na znaki
    decoded_text = []
    current_bit = ""
    for bit in bit_string:
        current_bit += bit
        if current_bit in reverse_codes:
            character = reverse_codes[current_bit]
            decoded_text.append(character)
            current_bit = ""

    # Zapis do pliku wynikowego
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("".join(decoded_text))
