# Backend FastAPI para aplicación móvil

## Descripción
Backend en Python usando FastAPI, arquitectura limpia, preparado para Google Cloud Run y siguiendo mejores prácticas OWASP. Primera funcionalidad: inicio de sesión (correo y contraseña).

## Estructura
- app/
  - api/
  - core/
  - domain/
  - infrastructure/
  - schemas/
  - services/
- requirements.txt
- Dockerfile
- .dockerignore

## Despliegue en Google Cloud Run
1. Construye la imagen Docker:
   ```sh
   docker build -t gcr.io/<PROJECT_ID>/fastapi-backend .
   ```
2. Sube la imagen a Google Container Registry:
   ```sh
   docker push gcr.io/<PROJECT_ID>/fastapi-backend
   ```
3. Despliega en Cloud Run:
   ```sh
   gcloud run deploy fastapi-backend --image gcr.io/<PROJECT_ID>/fastapi-backend --platform managed --region <REGION> --allow-unauthenticated
   ```

## Seguridad
- Hash de contraseñas con bcrypt
- JWT para autenticación
- Validación de datos con Pydantic
- Cumplimiento de OWASP (input validation, error handling, secrets management)

## Ejecución local
```sh
uvicorn app.main:app --reload
```