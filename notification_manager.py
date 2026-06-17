import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


class NotificationManager:
    def __init__(self):
        self.smtp_server = "smtp.gmail.com"  # Substitua pelo servidor SMTP do seu email
        self.smtp_port = 587  # Porta SMTP para TLS
        self.email = "xdeadblues@gmail.com"  # Seu endereço de email
        self.password = "wveg afbf pyim oqkv"  # Sua senha ou token de aplicativo

    def send_email(self, recipient_email, subject, body):
        print("Enviando email...")
        try:
            # Configurar a mensagem
            message = MIMEMultipart()
            message["From"] = self.email
            message["To"] = recipient_email
            message["Subject"] = subject

            # Anexar o corpo do email
            message.attach(MIMEText(body, "plain"))

            # Conectar ao servidor SMTP e enviar o email
            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.starttls()  # Ativar criptografia TLS
                server.login(self.email, self.password)  # Login no servidor
                server.sendmail(self.email, recipient_email, message.as_string())

            print("Email enviado com sucesso!")
        except Exception as e:
            print(f"Erro ao enviar email: {e}")





# Simulação do envio do resultado da API por email
# if __name__ == "__main__":
#     # Resultado obtido da API
#     search_result = """Resultado da busca:
# - Nome: MUNICH INTERNATIONAL (MUC)
# - País: GERMANY
# - Região: EUROP
# - Latitude: 48.35389
# - Longitude: 11.78612
#
# - Nome: MUNICH (MUC)
# - País: GERMANY
# - Região: EUROP
# - Latitude: 48.35389
# - Longitude: 11.78612
# """
#
#     # Configurar e enviar o email
#     notification_manager = NotificationManager()
#     notification_manager.send_email(
#         recipient_email="xdeadblues@gmail.com",  # Substitua pelo email do destinatário
#         subject="Informações sobre o voo",
#         body=search_result
#     )
