import requests


class FlightSearch:
    def __init__(self, google_instance, d_date, num_adults):
        self.google_instance = google_instance
        self.structure = google_instance.get_data()
        self.d_date = d_date
        self.num_adults = num_adults
        self.iata = "MPM"
        self.auth_url = "https://test.api.amadeus.com/v1/security/oauth2/token"
        self.client_id = "ID_DA_PLANILHA"
        self.client_secret = "ID_DO_CLIENTE"
        self.endpoint = "https://test.api.amadeus.com/v2/shopping/flight-offers"

    def search_data(self, index):
        if index >= len(self.structure):
            print("Índice fora do alcance.")
            return False

        if len(self.structure[index]) < 3:
            print(f"Erro: Elemento na posição {index} não possui colunas suficientes: {self.structure[index]}")
            return False

        destination = self.structure[index][0]
        max_price = self.structure[index][2]

        auth_data = {
            "grant_type": "client_credentials",
            "client_id": self.client_id,
            "client_secret": self.client_secret,
        }
        auth_response = requests.post(self.auth_url, data=auth_data)
        if auth_response.status_code == 200:
            access_token = auth_response.json()["access_token"]
            headers = {"Authorization": f"Bearer {access_token}"}
            params = {
                "originLocationCode": self.iata,
                "destinationLocationCode": destination,
                "departureDate": self.d_date,
                "adults": self.num_adults,
                "maxPrice": max_price,
            }
            response = requests.get(self.endpoint, headers=headers, params=params)
            if response.status_code == 200:
                return response.json()["meta"]["count"] > 0
        return False
