
from bubble_sort import bubble_sort
from counting_sort import counting_sort
from heap_sort import heap_sort
from insertion_sort import insertion_sort
from merge_sort import merge_sort
from quick_sort import quick_sort
from selection_sort import selection_sort
from shell_sort import shell_sort


listas = [
    [12,42,83,25,67,71,3,4,94,53],
    [100,48,19,61,86,33,13,43,84,28],
    [81,60,6,49,40,41,38,64,44,36],
    [45,27,11,89,63,39,9,58,52,17],
    [88,77,26,62,30,96,56,65,98,99],
    [76,73,16,95,35,87,68,69,51,92],
    [37,75,90,82,8,18,23,93,57,10],
    [15,97,14,29,7,24,31,59,78,85],
    [5,70,55,91,47,72,2,20,34,74],
    [50,66,32,22,54,79,21,1,80,46]
]


# Lista de algoritmos (nome, função)
algoritmos = [
    ("Insertion Sort", insertion_sort),
    ("Selection Sort", selection_sort),
    ("Bubble Sort", bubble_sort),
    ("Shell Sort", shell_sort),
    ("Merge Sort", merge_sort),
    ("Quick Sort", quick_sort),
    ("Heap Sort", heap_sort),
    ("Counting Sort", counting_sort),
]


# Execução dos testes
for nome, algoritmo in algoritmos:
    print(f"\n=== {nome} ===")
    for i, lista in enumerate(listas, 1):
        vetor = lista.copy()  # evita alterar a lista original
        comparacoes, trocas = algoritmo(vetor)
        print(f"Lista {i}: Comparações = {comparacoes}, Trocas = {trocas}")
