from flight_data import FlightData
from flight_search import FlightSearch
from data_manager import DataManager
from notification_manager import NotificationManager
from Google_Sheets_API import Google
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build

print("Iniciando o programa...")

# Configuração do Google Sheets
SERVICE_ACCOUNT_FILE = 'C:/Users/shaki/Downloads/flight-deals-start/flight-deals-start/servicekey.json'
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
credentials = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
service = build('sheets', 'v4', credentials=credentials)

# Instância Google
google_instance = Google(
    spreadsheet_id='ID_DA_PLANILHA',
    range_name='Folha1!A1:Z1000',
    service=service
)

google_instance2 = Google(
    spreadsheet_id='ID_DA_PLANILHA',
    range_name='Respostas do Formulário 1!A1:Z1000',
    service=service
)

# FlightData
flight_data = FlightData()
flight_data.add_data()

# DataManager
data_manager = DataManager(flight_data.data_l, google_instance, google_instance2)
data_manager.append_data()

# FlightSearch
d_date = input("Quando irás viajar? ")
num_adults = input("Quantos adultos irão viajar? ")
flight_search = FlightSearch(google_instance, d_date, num_adults)

# Validar dados de usuários
user_data = data_manager.users_data()
if not user_data or len(user_data) <= 1:
    print("Nenhum dado válido encontrado na planilha!")
else:
    print("Usuários carregados:", user_data)

print("FlightData antes de adicionar dados:", flight_data.data_l)
flight_data.add_data()
print("FlightData depois de adicionar dados:", flight_data.data_l)

# Processamento de buscas
for i in range(1, len(flight_search.structure)):
    print(f"Processando estrutura {i}: {flight_search.structure[i]}")
    resultado_busca = flight_search.search_data(i)
    print(f"Resultado da busca para estrutura {i}: {resultado_busca}")
    if resultado_busca:
        print("Busca bem-sucedida. Preparando para enviar e-mails.")
        for j in range(1, len(user_data)):
            try:
                user = user_data[j][3]  # Índice do e-mail
                notify = NotificationManager()
                notify.send_email(
                    recipient_email=user,
                    subject="Informações sobre o voo",
                    body="Detalhes do voo"
                )
                print(f"E-mail enviado com sucesso para {user}!")
            except Exception as e:
                print(f"Erro ao enviar e-mail para {user_data[j]}: {e}")
    else:
        print(f"Nenhum voo encontrado para estrutura {i}")
