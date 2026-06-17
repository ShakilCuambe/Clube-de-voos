import requests


class FlightData:
    def __init__(self):
        self.data_l = [
            ["Cidade", "IATA", "Preço mais baixo"],
        ]
        self.auth_url = "https://test.api.amadeus.com/v1/security/oauth2/token"
        self.client_id = "ID_DO_CLIENTE"
        self.client_secret = "CREDENCIAIS DO CLIENTE"

    def add_data(self):
        auth_data = {
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret,
        }

        # Obter o token de autenticação
        auth_response = requests.post(self.auth_url, data=auth_data)
        if auth_response.status_code == 200:
            access_token = auth_response.json()["access_token"]
            print("Access Token obtido com sucesso!")

            # Configuração do endpoint e cabecalhos
            endpoint = "https://test.api.amadeus.com/v1/reference-data/locations"
            headers = {
                "Authorization": f"Bearer {access_token}",
            }

            # Parâmetros de busca
            keyword = input("Digite o código da cidade que você irá viajar (3 letras): ")
            highest = int(input("digite o preço mais baixo"))
            params = {
                "keyword": keyword,
                "subType": "AIRPORT,CITY",
            }

            # Fazer a requisição  endpoint
            response = requests.get(endpoint, headers=headers, params=params)
            if response.status_code == 200:
                print("Resultado da busca:", response.json())
                jdata = response.json()
                self.data_l.append([jdata["data"][0]["address"]["cityName"], keyword, highest])
                if self.data_l[0] == ["Cidade", "IATA", "Preço mais baixo"]:
                    del self.data_l[0]
            else:
                print(f"Erro na busca: {response.status_code}, {response.text}")
        else:
            print(f"Erro na autenticação: {auth_response.status_code}, {auth_response.text}")
