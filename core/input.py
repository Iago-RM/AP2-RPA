def obter_paises():
    paises = []
    cont = 1
    print('Digite o nome dos paises que deseja buscar, um por vez: ')
    while cont <= 3:
        pais = input().lower()
        paises.append(pais)
        cont += 1
    return paises
