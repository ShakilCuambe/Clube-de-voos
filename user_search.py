from flight_data import FlightData
from flight_search import FlightSearch
from data_manager import DataManager
from notification_manager import NotificationManager
from Google_Sheets_API import Google
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build


# Configuração do Google Sheets
SERVICE_ACCOUNT_FILE = 'C:/Users/shaki/Downloads/flight-deals-start/flight-deals-start/servicekey.json'
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
credentials = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
service = build('sheets', 'v4', credentials=credentials)

google_instance2 = Google(
    spreadsheet_id='ID_DA_PLANILHA',
    range_name='Respostas do Formulário 1!A1:Z1000',
    service=service
)

google_instance = Google(
    spreadsheet_id='ID_DA_PLANILHA',
    range_name='Folha1!A1',
    service=service
)
data = google_instance2.get_data()
if data:
    print("Dados da planilha Respostas do Formulário 1:")
    for row in data:
        print(row)
else:
    print("Nenhum dado retornado.")
flight_search = FlightSearch(google_instance, "2025-02-12", "1")
resultado_busca = flight_search.search_data(0)
print(f"Resultado do teste do search_data: {resultado_busca}")