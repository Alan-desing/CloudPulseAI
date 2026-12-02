# CloudPulse AI

**Monitoreo inteligente de costos multi-cloud con inteligencia artificial.**

CloudPulse AI es una aplicación web que centraliza información de costos de infraestructura cloud, permite analizar su evolución y utiliza modelos de Machine Learning para estimar gastos futuros. El sistema también identifica variaciones inusuales, presenta recomendaciones de optimización y ofrece un asistente para consultar los indicadores del proyecto.

## Objetivo

Desarrollar una solución de monitoreo que transforme los datos de consumo cloud en información útil para tomar decisiones. CloudPulse AI reúne el análisis de costos, la predicción, la detección de anomalías y la optimización de recursos en un único dashboard.

## Funcionalidades

### RF1 — Predicción de costos

El backend utiliza `RandomForestRegressor` de scikit-learn para entrenar un modelo con el histórico diario de costos. A partir de los datos anteriores, calcula una proyección para los próximos 30 días.

### RF2 — Detección de anomalías

Se aplica el método estadístico Z-score sobre ventanas móviles de 30 días. Los valores que superan el umbral configurado se clasifican como anomalías y se muestran con su fecha, costo y puntuación estadística.

### RF3 — Insights con inteligencia artificial

El módulo de insights reúne los indicadores, la predicción y las anomalías para generar un resumen ejecutivo y recomendaciones. El proveedor local utiliza reglas basadas en los resultados calculados por el sistema.

### RF4 — Optimización de recursos GCP

El analizador procesa métricas de CPU y memoria de los recursos. Según los niveles de utilización, propone mantener la configuración, evaluar una instancia de menor tamaño o revisar la capacidad disponible.

### RF5 — Dashboard

La interfaz presenta indicadores principales, evolución histórica, predicción a 30 días, distribución de costos por proyecto, anomalías, recomendaciones y el resultado del análisis de recursos.

### RF6 — Selector multi-cloud

El usuario puede alternar entre AWS y Google Cloud para consultar los datos del proveedor seleccionado.

### RF7 — Chatbot consultor

El asistente permite realizar preguntas sobre costos, predicciones, anomalías y recomendaciones. Sus respuestas se construyen a partir de los datos y resultados disponibles en CloudPulse AI.

## Tecnologías utilizadas

| Área | Tecnologías |
|---|---|
| Backend | Python, FastAPI, Uvicorn |
| Machine Learning | scikit-learn, Random Forest, NumPy |
| Frontend | React, JavaScript, Vite |
| Gráficos | Recharts |
| Iconografía | Lucide React |
| Comunicación | API REST y JSON |
| Datos | CSV y JSON |
| Control de versiones | Git y GitHub |

## Arquitectura general

La aplicación está organizada en dos partes principales: una API desarrollada con Python y una interfaz web desarrollada con React. El frontend consulta los endpoints del backend mediante HTTP y recibe los resultados en formato JSON.

```text
┌──────────────────────────────┐
│        Frontend React        │
│  Dashboard · Gráficos · Chat  │
└──────────────┬───────────────┘
               │ HTTP / JSON
┌──────────────▼───────────────┐
│       Backend FastAPI        │
│                              │
│  ┌──────────┐  ┌───────────┐  │
│  │ Forecast │  │ Anomalías │  │
│  └──────────┘  └───────────┘  │
│  ┌──────────┐  ┌───────────┐  │
│  │ Insights │  │ Optimizer │  │
│  └──────────┘  └───────────┘  │
│          Chatbot              │
└──────────────┬───────────────┘
               │
┌──────────────▼───────────────┐
│        Datos del sistema     │
│       costs.csv              │
│       compute_metrics.json   │
└──────────────────────────────┘
```

### Flujo de procesamiento

1. El repositorio de costos lee los registros históricos y agrupa los importes por fecha y proveedor.
2. El servicio de predicción entrena el modelo Random Forest y calcula los valores futuros.
3. El servicio de anomalías compara los importes diarios con el comportamiento de los 30 días anteriores.
4. El servicio de insights utiliza las métricas calculadas para preparar el resumen y las recomendaciones.
5. El optimizador analiza el uso de CPU y memoria de los recursos registrados.
6. FastAPI expone los resultados mediante endpoints REST.
7. React consume la API y actualiza los indicadores, gráficos y paneles del dashboard.

## Estructura del proyecto

```text
CloudPulseAI/
├── backend/
│   ├── app/
│   │   ├── adapters/
│   │   │   ├── aws/
│   │   │   └── gcp/
│   │   ├── api/
│   │   ├── core/
│   │   ├── repositories/
│   │   └── services/
│   ├── data/
│   ├── serverless/
│   │   ├── aws/
│   │   └── gcp/
│   ├── tests/
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── App.jsx
│   │   ├── api.js
│   │   └── styles.css
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── docs/
│   ├── ARQUITECTURA.md
│   └── INTEGRACION_CLOUD.md
├── .gitignore
├── INFORME.md
├── run-backend.bat
└── run-frontend.bat
```

### Organización del backend

- `api`: define los endpoints HTTP y valida los parámetros recibidos.
- `core`: centraliza la configuración y las rutas de los archivos de datos.
- `repositories`: obtiene y organiza los registros históricos.
- `services`: contiene la lógica de predicción, anomalías, insights y optimización.
- `adapters`: organiza las interfaces de acceso a los servicios de almacenamiento de cada proveedor.
- `serverless`: contiene los puntos de entrada para las funciones de AWS y GCP.
- `tests`: reúne las pruebas automatizadas del backend.

### Organización del frontend

- `App.jsx`: estructura principal y estado del dashboard.
- `api.js`: centraliza las solicitudes HTTP al backend.
- `components`: contiene las tarjetas, gráficos, paneles de anomalías, insights, optimización y chat.
- `styles.css`: define la presentación visual y el diseño adaptable.

## Requisitos previos

- Python 3.14 o compatible con las dependencias del proyecto.
- Node.js 24 o una versión compatible con Vite.
- pnpm 11.
- Visual Studio Code, recomendado para editar el proyecto.
- Git, para trabajar con el repositorio.

## Instalación y ejecución en Windows

La aplicación se ejecuta con dos procesos independientes. Se recomienda abrir dos ventanas de CMD y mantener ambas abiertas mientras se utiliza el dashboard.

### 1. Backend

Abrí CMD y ubicáte en la carpeta raíz del proyecto:

```cmd
cd /d "C:\ruta\CloudPulseAI"
```

Ejecutá el archivo de inicio:

```cmd
run-backend.bat
```

En el primer inicio, el script crea el entorno virtual `backend\.venv` e instala las dependencias de `requirements.txt`. Después inicia el servidor FastAPI.

La API queda disponible en:

```text
http://localhost:8000
```

La documentación interactiva de los endpoints está disponible en:

```text
http://localhost:8000/docs
```

### 2. Frontend

Abrí una segunda ventana de CMD y volvé a la carpeta raíz:

```cmd
cd /d "C:\ruta\CloudPulseAI"
```

Ejecutá:

```cmd
run-frontend.bat
```

En el primer inicio, el script instala las dependencias con pnpm. Después inicia el servidor de desarrollo de Vite.

La aplicación queda disponible en:

```text
http://localhost:5173
```

### 3. Detener los servidores

Para detener cada proceso, seleccioná su ventana de CMD y presioná `Ctrl + C`.

## Entornos y dependencias

### Entorno virtual de Python

El entorno virtual se encuentra en `backend\.venv`. El archivo `run-backend.bat` lo crea y lo utiliza para ejecutar la API.

Para activarlo manualmente en una ventana de CMD:

```cmd
cd /d "C:\ruta\CloudPulseAI\backend"
.venv\Scripts\activate.bat
```

Cuando se activa correctamente, el indicador de CMD muestra `(.venv)` al comienzo de la línea. Para salir del entorno:

```cmd
deactivate
```

La activación manual es útil para ejecutar comandos de Python, instalar dependencias o correr las pruebas. No es necesario activarlo por separado cuando se inicia el backend con `run-backend.bat`.

### Dependencias del frontend

Node.js y pnpm no utilizan un entorno virtual equivalente al de Python. Las dependencias del frontend se instalan en `frontend\node_modules` y se administran desde `frontend\package.json`.

Para instalarlas manualmente:

```cmd
cd /d "C:\ruta\CloudPulseAI\frontend"
pnpm install
```

Para iniciar Vite manualmente:

```cmd
pnpm dev
```

## Endpoints de la API

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/health` | Devuelve el estado de la API. |
| GET | `/dashboard` | Reúne los indicadores y resultados del dashboard. |
| GET | `/costs` | Consulta los registros históricos de costos. |
| GET | `/forecast` | Genera la predicción de costos. |
| GET | `/anomalies` | Devuelve las anomalías detectadas. |
| GET | `/insights` | Genera el resumen ejecutivo y las recomendaciones. |
| GET | `/optimization` | Analiza las métricas y propone acciones sobre recursos. |
| POST | `/chat` | Recibe una consulta y devuelve una respuesta del asistente. |

Los endpoints de costos, predicción, anomalías, insights y dashboard aceptan el parámetro `provider`, con los valores `aws` o `gcp`.

Ejemplos:

```text
GET http://localhost:8000/dashboard?provider=aws&days=90
GET http://localhost:8000/forecast?provider=gcp&horizon=30
GET http://localhost:8000/anomalies?provider=aws
```

Para consultar el chatbot, se envía un cuerpo JSON mediante `POST /chat`:

```json
{
  "provider": "aws",
  "message": "¿Cuánto se estima gastar durante los próximos 30 días?"
}
```

## Datos utilizados

Los registros históricos se encuentran en `backend/data/costs.csv`. Cada fila contiene fecha, proveedor, proyecto, servicio y costo en dólares. El archivo reúne datos de demostración para AWS y GCP.

Las métricas de recursos utilizadas por el optimizador se encuentran en `backend/data/compute_metrics.json`. Incluyen identificador, nombre, región, tipo de máquina, uso promedio y percentil 95 de CPU, uso de memoria y costo mensual.

Estos archivos permiten ejecutar los análisis y visualizar el funcionamiento del dashboard sin depender de información de facturación de una cuenta real.

## Configuración

El frontend utiliza `VITE_API_URL` para definir la dirección de la API. De forma predeterminada, apunta a `http://localhost:8000`.

El proveedor de inteligencia artificial del backend utiliza el modo local por defecto. La configuración opcional de OpenAI se realiza mediante las variables `AI_PROVIDER`, `OPENAI_API_KEY` y `OPENAI_MODEL`. La clave debe mantenerse fuera del repositorio y nunca debe escribirse directamente en el código.

## Pruebas

Con el entorno virtual de Python creado, abrí CMD y ejecutá:

```cmd
cd /d "C:\ruta\CloudPulseAI\backend"
.venv\Scripts\activate.bat
python -m pytest
```

Las pruebas verifican las respuestas de la API y los servicios principales de predicción, análisis y optimización.

## Compilación del frontend

Para generar la versión de producción:

```cmd
cd /d "C:\ruta\CloudPulseAI\frontend"
pnpm install
pnpm build
```

Vite genera los archivos estáticos en `frontend\dist`. Para publicar la interfaz en Vercel o Netlify, se utiliza esa carpeta como salida de compilación y se configura `VITE_API_URL` con la dirección pública de la API.

## Documentación adicional

- `INFORME.md`: desarrollo, decisiones técnicas y resultados del proyecto.
- `docs/ARQUITECTURA.md`: descripción de los componentes y del flujo de datos.
- `docs/INTEGRACION_CLOUD.md`: organización de los módulos relacionados con AWS y GCP.
