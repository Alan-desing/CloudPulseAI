# Puntos de integración AWS y GCP

Esta versión no requiere cuentas cloud. Los módulos siguientes reservan los puntos de extensión para una incorporación futura.

## AWS

- `backend/serverless/aws/lambda_handler.py`: handler de ejemplo para API Gateway y Lambda. Soporta las rutas `/forecast`, `/anomalies` e `/insights`.
- `backend/app/adapters/aws/dynamodb_repository.py`: contrato inicial para guardar y consultar registros de costos.
- Integraciones pendientes: SDK de AWS, tabla DynamoDB, permisos IAM, función Lambda, API Gateway y regla de EventBridge.

## GCP

- `backend/serverless/gcp/main.py`: función HTTP `optimization_http` para generar recomendaciones.
- `backend/app/adapters/gcp/firestore_repository.py`: contrato inicial para guardar y consultar recomendaciones.
- Integraciones pendientes: SDK de Google Cloud, Firestore, despliegue de Cloud Functions, autenticación y trabajo de Cloud Scheduler.

## Criterio para habilitar servicios

No se debe activar facturación ni introducir métodos de pago como parte de esta versión. Antes de cualquier despliegue futuro hay que revisar las condiciones de acceso gratuito vigentes y confirmar que el servicio elegido se pueda utilizar sin método de pago.
