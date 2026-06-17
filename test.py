# import requests
#
# # Configuração
# auth_url = "https://test.api.amadeus.com/v1/security/oauth2/token"
# client_id = "uSW3V1FVm7GQyJEQ9cY1R64OGJpGtBpD"  # Substitua pelo seu Client ID
# client_secret = "irubg1sRXJuZU034"  # Substitua pelo seu Client Secret
#
# # Parâmetros para autenticação
# auth_data = {
#     "grant_type": "client_credentials",
#     "client_id": client_id,
#     "client_secret": client_secret,
# }
#
# # Obter o token de autenticação
# auth_response = requests.post(auth_url, data=auth_data)
# if auth_response.status_code == 200:
#     access_token = auth_response.json()["access_token"]
#     print("Access Token obtido com sucesso!")
#
#
#     # Configuração do endpoint e cabeçalhos
#     endpoint = "https://test.api.amadeus.com/v1/reference-data/locations"
#     headers = {
#         "Authorization": f"Bearer {access_token}",
#     }
#
#     # Parâmetros de busca
#     keyword = input("Digite o código da cidade que você irá viajar (3 letras): ")
#     params = {
#         "keyword": keyword,
#         "subType": "AIRPORT,CITY",
#     }
#
#     # Fazer a requisição ao endpoint
#     response = requests.get(endpoint, headers=headers, params=params)
#     if response.status_code == 200:
#         print("Resultado da busca:", response.json())
#     else:
#         print(f"Erro na busca: {response.status_code}, {response.text}")
# else:
#     print(f"Erro na autenticação: {auth_response.status_code}, {auth_response.text}")
# from google.oauth2.service_account import Credentials
# from googleapiclient.discovery import build
#
# # Configuração do arquivo de credenciais e escopos
# SERVICE_ACCOUNT_FILE = 'C:/Users/shaki/Downloads/flight-deals-start/flight-deals-start/servicekey.json'  # Substitua pelo caminho do seu arquivo JSON
# SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
#
# # Carregar credenciais de serviço
# credentials = Credentials.from_service_account_file(
#     SERVICE_ACCOUNT_FILE, scopes=SCOPES
# )
#
# # Criar um serviço da API do Google Sheets
# service = build('sheets', 'v4', credentials=credentials)
#
# # ID da planilha e intervalo inicial
# spreadsheet_id = '10yF_Inz-nMURBePadyG0DI7Mwbpv2xqJ1digX4SlC7E'  # Substitua pelo ID da sua planilha
# range_name = 'Folha1!A1'  # Ponto inicial para os dados
#
# # Função para adicionar dados à planilha
# def append_data(data):
#     """
#     Adiciona dados à planilha.
#     :param data: Lista de listas com os dados a serem adicionados.
#     """
#     if data[0] == ["Cidade", "IATA", "Preço mais baixo"]:
#         del data[0]
#     body = {
#         'values': data
#     }
#
#     result = service.spreadsheets().values().append(
#         spreadsheetId=spreadsheet_id,
#         range=range_name,
#         valueInputOption='USER_ENTERED',
#         insertDataOption='INSERT_ROWS',  # Garante que novas linhas sejam criadas
#         body=body
#     ).execute()
#
#     print(f"{result.get('updates').get('updatedCells')} células atualizadas.")
#
# # Exemplo de dados a serem adicionados
# dados_exemplo = [
#     ["Cidade", "IATA", "Preço mais baixo"],  # Cabeçalhos
#     ["Maputo", "MPM", 500],                 # Dados
#     ["Johanesburgo", "JNB", 300]
# ]
#
# # Chamar a função para adicionar dados
# append_data(dados_exemplo)
# #
# from google.oauth2.service_account import Credentials
# from googleapiclient.discovery import build
#
# def read_google_sheet_data(service_account_file, spreadsheet_id, range_name):
#     """
#     Lê os dados de um intervalo específico em uma planilha do Google Sheets.
#
#     :param service_account_file: Caminho para o arquivo JSON com as credenciais de serviço.
#     :param spreadsheet_id: ID da planilha.
#     :param range_name: Intervalo a ser lido (ex: 'Folha1!A1:C5').
#     :return: Dados lidos como uma lista de listas.
#     """
#     # Autenticação com as credenciais do arquivo JSON
#     SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
#     credentials = Credentials.from_service_account_file(
#         service_account_file, scopes=SCOPES
#     )
#
#     # Conectar ao serviço da API Google Sheets
#     service = build('sheets', 'v4', credentials=credentials)
#
#     # Ler os dados do intervalo especificado
#     result = service.spreadsheets().values().get(
#         spreadsheetId=spreadsheet_id,
#         range=range_name
#     ).execute()
#
#     # Retornar os dados como lista de listas
#     return result.get('values', [])
#
#
# # Exemplo de uso
# if __name__ == "__main__":
#     # Substitua pelos valores reais
#     SERVICE_ACCOUNT_FILE = "caminho/para/seu/arquivo.json"
#     SPREADSHEET_ID = "ID_da_sua_planilha"
#     RANGE_NAME = "Folha1!A1:C5"  # Intervalo para leitura
#
#     dados = read_google_sheet_data(SERVICE_ACCOUNT_FILE, SPREADSHEET_ID, RANGE_NAME)
#     print("Dados lidos da planilha:")
#     for linha in dados:
#         print(linha)

import requests

# URL para autenticação
auth_url = "https://test.api.amadeus.com/v1/security/oauth2/token"
client_id = "uSW3V1FVm7GQyJEQ9cY1R64OGJpGtBpD"
client_secret = "irubg1sRXJuZU034"
p_price = 5 # Limite de preço máximo
endpoint = "https://test.api.amadeus.com/v2/shopping/flight-offers"

# Dados para autenticação
auth_data = {
    "grant_type": "client_credentials",
    "client_id": client_id,
    "client_secret": client_secret,
}

# Obter o token de autenticação
auth_response = requests.post(auth_url, data=auth_data)
if auth_response.status_code == 200:
    access_token = auth_response.json()["access_token"]
    print("Access Token obtido com sucesso!")

    # Configuração do endpoint e cabeçalhos
    HEADERS = {
        "Authorization": f"Bearer {access_token}",
    }

    # Parâmetros da requisição
    iata = "MPM"  # Código do aeroporto de partida
    destination = "MUC"  # Código do aeroporto de destino
    d_date = "2025-01-12"  # Data de partida
    numero_de_adults = 1  # Número de adultos

    PARAMS = {
        "originLocationCode": iata,
        "destinationLocationCode": destination,
        "departureDate": d_date,
        "adults": numero_de_adults,
        "maxPrice": p_price,
    }

    # Fazer a requisição
    response = requests.get(endpoint, headers=HEADERS, params=PARAMS)
    if response.status_code == 200:
        print(response.json())
    else:
        print("Erro na requisição: ", response.status_code, response.json())
else:
    print("Erro na autenticação: ", auth_response.status_code, auth_response.json())
# from google.oauth2.service_account import Credentials
# from googleapiclient.discovery import build
#
#
# def read_google_sheet_data(service_account_file, spreadsheet_id, range_name):
#     """
#     Lê os dados de um intervalo específico em uma planilha do Google Sheets.
#
#
#     """
#     # Autenticação com as credenciais do arquivo Jso
#     SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
#     credentials = Credentials.from_service_account_file(
#         service_account_file, scopes=SCOPES
#     )
#
#     # Conectar ao serviço da API Google Sheets
#     service = build('sheets', 'v4', credentials=credentials)
#
#     # Ler os dados do intervalo determinado
#     result = service.spreadsheets().values().get(
#         spreadsheetId=spreadsheet_id,
#         range=range_name
#     ).execute()
#
#     # Retornar os dados como lista de listas
#     return result.get('values', [])
#
#
# # Exemplo de uso
#
#     # Substitua pelos valores reais
# SERVICE_ACCOUNT_FILE = "C:/Users/shaki/Downloads/flight-deals-start/flight-deals-start/servicekey.json"
# SPREADSHEET_ID = "10yF_Inz-nMURBePadyG0DI7Mwbpv2xqJ1digX4SlC7E"
# RANGE_NAME = "Folha1!A1:C5"  # Intervalo para leitura
# dados = read_google_sheet_data(SERVICE_ACCOUNT_FILE, SPREADSHEET_ID, RANGE_NAME)
# print("Dados lidos da planilha:")
# for linha in dados:
#     print(linha)