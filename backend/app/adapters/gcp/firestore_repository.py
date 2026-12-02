class FirestoreOptimizationRepository:
    def __init__(self, collection_name):
        self.collection_name = collection_name

    def save_recommendation(self, recommendation):
        raise NotImplementedError("La conexión real con Firestore se incorpora al habilitar GCP.")

    def list_recommendations(self):
        raise NotImplementedError("La conexión real con Firestore se incorpora al habilitar GCP.")
