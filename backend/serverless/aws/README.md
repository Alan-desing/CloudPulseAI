# AWS Lambda

`lambda_handler.py` contiene el punto de entrada compatible con el formato de evento de API Gateway. Resuelve las rutas `/forecast`, `/anomalies` e `/insights` reutilizando los servicios Python del backend.

Estado actual: código de entrada preparado, sin despliegue ni conexión real a AWS. Para llevarlo a AWS hay que empaquetar `backend/app` y `backend/data`, configurar el handler `lambda_handler.lambda_handler`, crear los recursos Lambda y API Gateway, y definir variables de entorno. La persistencia DynamoDB queda aislada en `app/adapters/aws/dynamodb_repository.py` y requiere implementar las operaciones con el SDK de AWS cuando se habilite ese proveedor.
