import random
import time

# Merge Sort
def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0

        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        
        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1


def medir_tiempo(tamaño):
    lista = [random.randint(0, 1000) for _ in range(tamaño)]
    inicio = time.perf_counter()
    merge_sort(lista)
    fin = time.perf_counter()
    return fin - inicio

# Tamaños a probar
tamaños = [8, 16, 32, 64, 128, 256, 512, 1024]

# Medir tiempos
print("Tamaño de la lista\tTiempo de ejecución (segundos)")
for tamaño in tamaños:
    tiempo = medir_tiempo(tamaño)
    print(f"{tamaño:<20}\t{tiempo:.8f}")
