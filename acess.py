from google_auth_oauthlib.flow import InstalledAppFlow

# Defina o escopo de acesso (acesso à API do Google Sheets, por exemplo)
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

# Carregar as credenciais do arquivo JSON
flow = InstalledAppFlow.from_client_secrets_file(
    'credentials.json', SCOPES)

# Usar uma porta fixa
creds = flow.run_local_server(port=8080)  # Porta 8080

# Exibir o Access Token para confirmar que a autenticação foi bem-sucedida
print("Access Token:", creds.token)
