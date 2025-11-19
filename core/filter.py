from api import api

def filtrar_dados(pais):
    dados = api.buscar_pais(pais)
    #verifica se os dados foram retornados
    if dados:
        
        #pegas as informações desejadas
        n = list(dados["name"]["nativeName"])[0]
        nome_oficial = dados["name"]["nativeName"][n]["official"]
        nome = dados["name"]["nativeName"][n]["common"]
        capital = ", ".join(dados["capital"])
        regiao = dados["region"]
        subregiao = dados["subregion"]
        pop = dados["population"]
        area = dados["area"]
        continente = ", ".join(dados["continents"])
        bandeira = dados["flags"]["png"]
        moeda = next(iter(dados["currencies"].values()))
        simbolo = moeda["symbol"]
        moeda_nome=moeda["name"]
        idiomas = ", ".join(list(dados["languages"].values()))
        fusos = ", ".join(list(dados["timezones"]))
        pais_data = {
            'nome_comum': nome,
            'nome_oficial': nome_oficial,
            'capital': capital,
            'continente': continente,
            'regiao': regiao,
            'subregiao': subregiao,
            'populacao': pop,
            'area': area,
            'moeda_nome': moeda_nome,
            'moeda_simbolo': simbolo,
            'idiomas': idiomas,
            'fusos': fusos,
            'bandeira_url': bandeira
        }
        return pais_data
    
    print(f" Não foi possível obter dados para o país: '{pais}'")
    return None