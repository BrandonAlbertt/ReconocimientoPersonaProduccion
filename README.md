# 📌 Proyecto de Reconocimiento Facial – Producción (API)

Este proyecto implementa un **sistema de reconocimiento facial en producción** usando **FastAPI**.  
Actualmente está orientado a funcionar mediante **API REST** (subida de imágenes).  
El uso de **cámara en tiempo real** es opcional y puede integrarse más adelante.  

---

## 🚀 Requisitos

- **Python**:  
  Compatible con **Python 3.11** y **Python 3.13**.  
  (Se recomienda 3.11 porque es más estable con librerías como `dlib`).  

- **Entorno virtual** (recomendado para aislar dependencias).  

---

## ⚙️ Instalación

### 🔹 1. Clonar el repositorio
```bash
git clone <URL_DEL_REPO>
cd reco_rostro_produccion
```

---

### 🔹 2. Crear entorno virtual

#### En **Linux / MacOS**
```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

#### En **Windows (PowerShell)**
```powershell
python -m venv .venv
.venv\Scripts\activate
```

---

### 🔹 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 📂 Estructura del Proyecto

```
reco_rostro_produccion/
│
├── api/                  # API REST con FastAPI
│   ├── server.py         # Servidor principal de la API
│   └── __init__.py
│
├── detector/             # Lógica de reconocimiento facial
│   ├── camera.py         # (Opcional) Uso de cámara en tiempo real
│   ├── face_manager.py   # Gestión de rostros conocidos
│   ├── recognizer.py     # Reconocimiento de rostros
│   └── __init__.py
│
├── data/                 # Datos y rostros conocidos
│   └── known_faces/      # Carpeta donde se guardan las imágenes de referencia
│
├── main.py               # Punto de entrada (lanza la API con uvicorn)
├── requirements.txt      # Librerías necesarias
├── .gitignore            # Archivos ignorados por Git
└── .python-version       # Versión de Python sugerida (ej. 3.11.7)
```

---

## 📦 Librerías y para qué sirven

- **dlib** → Base matemática para reconocimiento facial.  
- **face-recognition** → Librería de alto nivel para detección y comparación de rostros.  
- **face_recognition_models** → Modelos pre-entrenados usados por `face-recognition`.  
- **opencv-python** → Procesamiento de imágenes (lectura, conversión, decodificación).  
- **numpy** → Manejo de arreglos numéricos.  
- **pillow (PIL)** → Procesamiento de imágenes (carga y manipulación).  
- **fastapi** → Framework para crear la API REST.  
- **uvicorn** → Servidor ASGI para ejecutar la API.  
- **python-multipart** → Permite subir imágenes vía formularios `multipart/form-data`.  
- **pydantic** → Validación de datos en la API.  
- **starlette** → Base de FastAPI (manejo de rutas, middlewares).  
- **uvloop / httptools / websockets / watchfiles** → Mejoras de rendimiento para FastAPI en producción.  
- **python-dotenv / PyYAML** → Manejo de configuración y variables de entorno.  

---

## ▶️ Ejecución

Ejecutar la API con:

```bash
uvicorn api.server:app --reload
```

La API quedará disponible en:  
👉 [http://127.0.0.1:8000](http://127.0.0.1:8000)

Documentación interactiva (Swagger):  
👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)  

---

## 📤 Uso de la API

### Endpoint de prueba
```http
GET /
```
Devuelve un mensaje de bienvenida.  

### Reconocimiento facial
```http
POST /reconocer/
```
- Parámetro: `file` → Imagen en formato `.jpg`, `.jpeg`, `.png`.  
- Respuesta: JSON con los nombres de los rostros detectados.  

Ejemplo con **cURL**:
```bash
curl -X POST "http://127.0.0.1:8000/reconocer/" -F "file=@ejemplo.jpg"
```

---

## 📌 Notas de Producción

- Actualmente el sistema funciona **solo por API**.  
- Se puede extender para:  
  - 📷 Conectar una cámara local (completar `camera.py`).  
  - 🖥️ Reconocimiento en tiempo real para vigilancia o control de accesos.  
  - ☁️ Integración en **data centers** para autenticación biométrica a gran escala.  
