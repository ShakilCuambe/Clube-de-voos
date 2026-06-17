class DataManager:
    def __init__(self, data, google_instance_a, google_instance_r):
        self.data = data
        self.google_append = google_instance_a
        self.google_retrieve = google_instance_r.get_data() or []

    def append_data(self):
        self.google_append.append_data(self.data)

    def users_data(self):
        if not self.google_retrieve:
            print("Nenhum dado disponível para usuários.")
        else:
            print("Dados recuperados:", self.google_retrieve)
        return self.google_retrieve
