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




