# Google Cloud Function

`main.py` contiene el punto de entrada HTTP `optimization_http` para el análisis de métricas simuladas y la generación de recomendaciones de capacidad.

Estado actual: función preparada como código, sin despliegue ni conexión real a GCP. Para desplegarla se debe empaquetar `backend/app` y `backend/data`, configurar el entry point `optimization_http` y conectar la persistencia Firestore mediante `app/adapters/gcp/firestore_repository.py` cuando se habilite ese proveedor.
