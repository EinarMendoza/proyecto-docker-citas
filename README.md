# Proyecto Final Docker – Escenario 6: Agenda de Citas

Aplicación web para **agendar** y **consultar** citas
(nombre del solicitante, motivo de la cita, fecha y hora programada),
desplegada con **Docker Compose** sobre **Ubuntu Server 24.04 LTS**.

## Arquitectura

```
Navegador (PC anfitrión)
        │  http://IP-VM:8080
        ▼
┌──────────────── Ubuntu Server 24.04 (VMware) ────────────────┐
│  puerto 8080 ──► [ web ] Flask + Gunicorn :5000              │
│                     │  red interna "red-interna" (bridge)    │
│                     ▼  host = "db"                           │
│                  [ db ] MariaDB 11.4 :3306 (NO publicado)    │
│                     │                                        │
│                     ▼                                        │
│          volumen nombrado "datos-mariadb" → /var/lib/mysql   │
└──────────────────────────────────────────────────────────────┘
```

| Servicio | Imagen | Puerto | Función |
|----------|--------|--------|---------|
| `web` | `citas-web:1.0` (construida con el `Dockerfile`) | 8080 → 5000 | Formulario y listado de citas |
| `db`  | `mariadb:11.4` (oficial) | 3306 solo interno | Base de datos persistente |

## Estructura

```
proyecto-docker-citas/
├── app/
│   ├── app.py              # Aplicación Flask (crear y listar)
│   ├── requirements.txt    # Dependencias de Python
│   └── templates/index.html
├── db/init.sql             # Crea la tabla citas y 3 citas de ejemplo
├── Dockerfile              # Imagen de la aplicación web
├── compose.yaml            # Servicios, red interna y volumen
├── .env.example            # Plantilla de variables (valores ficticios)
└── README.md
```

## Requisitos

Ubuntu Server 24.04 con Docker Engine y el plugin Docker Compose instalados
desde el repositorio oficial de Docker (no snap). Verificar con:

```bash
docker --version
docker compose version
```

## 1. Preparar

```bash
git clone <URL_DEL_REPOSITORIO> proyecto-docker-citas
cd proyecto-docker-citas
cp .env.example .env
nano .env            # cambiar DB_PASSWORD y DB_ROOT_PASSWORD
```

## 2. Construir e iniciar

```bash
docker compose build          # construye la imagen citas-web:1.0
docker compose up -d          # levanta web y db en segundo plano
docker compose ps             # db debe aparecer "healthy" y web "running"
```

## 3. Probar

- Navegador del equipo anfitrión: `http://IP-DE-LA-VM:8080` (IP con `hostname -I`)
- Terminal: `curl http://localhost:8080/salud`

## 4. Comandos de verificación

| Acción | Comando |
|--------|---------|
| Ver imagen construida | `docker images` |
| Ver logs | `docker compose logs web` / `docker compose logs db` |
| Ver red y volumen | `docker network ls` / `docker volume ls` |
| Entrar a MariaDB | `docker compose exec db mariadb -u app_user -p agenda` |
| Ver puertos en Ubuntu | `ss -tulpn` |

## 5. Detener

```bash
docker compose down        # borra contenedores, CONSERVA los datos
# docker compose down -v   # ¡CUIDADO! borra también el volumen y los datos
```

## Seguridad

- Las contraseñas reales están solo en `.env`, excluido por `.gitignore`.
- MariaDB no publica el puerto 3306: solo la app web la alcanza por la red interna.
- La app se conecta usando el nombre del servicio (`DB_HOST=db`), no `localhost`.
- El contenedor web corre con un usuario sin privilegios (`appuser`).
- Las consultas SQL usan parámetros (evita inyección SQL).
