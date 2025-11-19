import requests

def buscar_pais(pais):
    
    # Busca o país na API
    url_name = f"https://restcountries.com/v3.1/name/{pais}"
    response = requests.get(url_name)

    #Se o país for encontrado, retorna os dados
    if response.status_code == 200:
        return response.json()[0]
    
    return None
