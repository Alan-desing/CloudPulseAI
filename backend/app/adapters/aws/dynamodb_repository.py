class DynamoDBCostRepository:
    def __init__(self, table_name, region_name=None):
        self.table_name = table_name
        self.region_name = region_name

    def save_cost_record(self, record):
        raise NotImplementedError("La conexión real con DynamoDB se incorpora al habilitar AWS.")

    def list_cost_records(self, provider, start_date, end_date):
        raise NotImplementedError("La conexión real con DynamoDB se incorpora al habilitar AWS.")
