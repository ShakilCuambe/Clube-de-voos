from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build


class Google:
    def __init__(self, spreadsheet_id, range_name, service):
        self.spreadsheet_id = spreadsheet_id
        self.range_name = range_name
        self.service = service

    def append_data(self, data):
        body = {'values': data}
        result = self.service.spreadsheets().values().append(
            spreadsheetId=self.spreadsheet_id,
            range=self.range_name,
            valueInputOption='USER_ENTERED',
            body=body
        ).execute()
        print(f"{result.get('updates').get('updatedCells')} células atualizadas.")

    def get_data(self):
        try:
            result = self.service.spreadsheets().values().get(
                spreadsheetId=self.spreadsheet_id,
                range=self.range_name
            ).execute()
            data = result.get('values', [])
            if not data:
                print("Nenhum dado encontrado no intervalo especificado.")
            else:
                print("Dados recuperados da planilha:", data)
            return data
        except Exception as e:
            print(f"Erro ao buscar dados da planilha: {e}")
            return []
