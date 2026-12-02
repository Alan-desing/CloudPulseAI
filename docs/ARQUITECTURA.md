# Arquitectura de CloudPulse AI

## Vista general

La aplicación tiene dos procesos locales independientes: una API REST en Python/FastAPI y una interfaz React/Vite. El navegador envía solicitudes HTTP al backend y recibe datos en formato JSON.

## Flujo de datos

1. `costs.csv` proporciona los registros históricos de costos AWS y GCP.
2. `cost_repository.py` lee el archivo y agrupa los importes por día y proveedor.
3. `forecast_service.py` entrena un `RandomForestRegressor` con las series históricas y calcula 30 valores futuros.
4. `anomaly_service.py` compara cada gasto diario con la ventana de 30 días anterior y calcula el Z-score.
5. `ai_service.py` reúne predicciones y anomalías para crear un resumen y recomendaciones locales. También contiene un proveedor OpenAI opcional.
6. `optimization_service.py` analiza las métricas de CPU y memoria del archivo `compute_metrics.json` y sugiere mantener, reducir o ampliar recursos.
7. `routes.py` expone los resultados mediante endpoints REST.
8. React consulta `/dashboard`, representa indicadores y gráficos y envía preguntas a `/chat`.

## Responsabilidad de carpetas

- `api`: endpoints HTTP y validación de solicitudes.
- `core`: rutas de datos y configuración del entorno.
- `repositories`: lectura de los datos locales.
- `services`: lógica de predicción, anomalías, IA y optimización.
- `adapters/aws`: punto de integración de DynamoDB.
- `adapters/gcp`: punto de integración de Firestore.
- `serverless/aws`: handler compatible con eventos de API Gateway.
- `serverless/gcp`: handler HTTP para Cloud Functions.
- `frontend/src/components`: componentes visuales del dashboard.

## Separación entre negocio e infraestructura

Los servicios de negocio no requieren SDK de AWS o GCP. Esa separación permite desarrollar y probar las reglas localmente. Los repositorios cloud quedan definidos como adaptadores pendientes y no se usan por defecto.

## Límites de la demostración

Los datos son simulados. No existe ingesta desde facturas reales ni lectura de métricas reales de las plataformas. Los handlers serverless no están desplegados y las bases DynamoDB/Firestore no están conectadas. El frontend se comunica con la API local.
