
# PARCIAL_API

## Instalación

1. Clona el repositorio y entra a la carpeta:
	```bash
	git clone <url-del-repo>
	cd PARCIAL_API
	```
2. Instala las dependencias:
	```bash
	pip install -r requirements.txt
	pip install email-validator
	```
3. Ejecuta el servidor:
	```bash
	bash run_server.sh
	# o
	uvicorn Main:app --reload --port 8000
	```

## Variables de entorno
No se requieren variables de entorno para la demo. Cambia `SECRET_KEY` en `Services/auth.py` para producción.

## Roles
Actualmente solo se registra el email y contraseña. Puedes extender el modelo para roles.

## Endpoints de autenticación

| Método | Endpoint      | Descripción                       | Body/Params                |
|--------|--------------|-----------------------------------|----------------------------|
| POST   | /register    | Registro de usuario               | email, password            |
| POST   | /login       | Login y obtención de tokens       | email, password            |
| POST   | /refresh     | Obtener nuevo access token        | refresh_token              |
| POST   | /logout      | Cierre de sesión                  | refresh_token              |

## Ejemplo de flujo de autenticación
1. Registrar usuario (`/register`)
2. Login (`/login`) → Recibes access_token y refresh_token
3. Usar access_token para acceder a rutas protegidas
4. Usar refresh_token en `/refresh` para renovar access_token
5. Usar `/logout` para cerrar sesión

## Ejemplo de token
```json
{
  "access_token": "eyJhbGciOiJI...",
  "token_type": "bearer",
  "refresh_token": "eyJhbGciOiJI..."
}
```

## Pruebas
Puedes usar Postman, Thunder Client o Swagger UI (`/docs`) para probar:
- Registro y login con credenciales válidas/invalidas
- Acceso a rutas protegidas con/sin token
- Refresh y logout

## Tabla de endpoints
Ver sección anterior.
