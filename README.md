# Transport API

Лабораторная работа №6: REST API, OpenAPI/Swagger, Docker и GitHub Actions.

## Запуск локально

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Swagger UI: http://127.0.0.1:5000/docs/

## Запуск через Docker

```bash
docker compose up -d --build
```

Остановка:
```bash
docker compose down
```

## Методы API

- `GET /api/v1/routes/` — список маршрутов.
- `GET /api/v1/routes/{id}` — маршрут по ID.
- `POST /api/v1/routes/` — создание маршрута.
- `DELETE /api/v1/routes/{id}` — удаление маршрута.

Пример JSON для POST:

```json
{
  "number": "25",
  "start_point": "Площадь",
  "end_point": "Больница"
}
```

Данные хранятся в памяти и сбрасываются при перезапуске приложения.

## API Documentation

Swagger UI �������� �� ������: http://localhost:5000/docs/

API version: v1
