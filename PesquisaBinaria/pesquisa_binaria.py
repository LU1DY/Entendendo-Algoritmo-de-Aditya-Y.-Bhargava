minha_lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128]

# A função da Pesquisa Binária recebe dois parâmetros, a lista que será percorrida e o item a ser buscado
def pesquisa_binaria(lista, item):
    # Índice inicial da lista
    inicio = 0
    # Número de itens da lista
    fim = len(lista) - 1

    # Enquanto o índice do início da lista for menor que o do final da lista, haverá itens a serem tentados, então a execução continua
    while inicio <= fim:
        meio = (inicio + fim) // 2
        chute = lista[meio]
        
        # Se o valor tentado for igual ao item buscado, retorna o índice posicional do item buscado na lista
        if chute == item:
            return meio
        elif chute > item:
            # Se o valor tentado for maior que o item buscado, pegamos o índice médio da lista e subtraímos em 1, logo, descartamos metade a direita
            fim = meio - 1
        else:
            # Se o valor tentado for menor que o item buscado, pegamos o índice médio da lista e somamos 1, logo, descartamos metade a esquerda
            inicio = meio + 1

    # Caso o valor buscado não for encontrado, retorne None, None = vazio
    return None


print(pesquisa_binaria(minha_lista, 128))
# Neste caso de uso, se estivessemos usando a pesquisa sequencial, o algoritmo levaria 128 tentativas para encontrar o índice posicional do item buscado, mas com a pesquisa binária conseguimos encontrá-lo em 7 tentativas!