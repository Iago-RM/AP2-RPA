from models import paises
from core import input, insert, filter

def main():
    paises = input.obter_paises()
    
    for pais in paises:
        pais_data = filter.filtrar_dados(pais)
        if pais_data:
            insert.insert_pais(pais_data, pais)
    
    insert.fechar_conexao()

if __name__ == '__main__':
    main()