#zadanie 1.1
def sortowanie(lista):

    for i in range(1, len(lista)):
        klucz = lista[i]
        j = i - 1

        while j >= 0 and klucz < lista[j]:
            lista[j + 1] = lista[j]
            j -= 1

        lista[j + 1] = klucz

liczby = [64, 34, 25, 12, 22, 11, 90]

print("Lista przed sortowaniem:", liczby)

sortowanie(liczby)

print("Lista po sortowaniu:  ", liczby)

#zadanie 3.1

"""
Złożoność czasowa sortowania przez wstawianie wynosi O(n) w najlepszym 
przypadku (lista jest już posortowana) oraz O(n^2) w średnim (dane losowe) 
i najgorszym (lista posortowana odwrotnie). Czas działania zależy od 
wielkości danych wejściowych i ich początkowego ułożenia. Złożoność 
pamięciowa to O(1), ponieważ algorytm wykonuje się "w miejscu" i nie 
wymaga tworzenia dodatkowych struktur ani list.
"""

