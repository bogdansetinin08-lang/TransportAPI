from flask import Flask, jsonify, request
from flasgger import Swagger
from marshmallow import Schema, fields, ValidationError

app = Flask(__name__)
app.config["SWAGGER"] = {
    "title": "Transport API",
    "uiversion": 3,
    "openapi": "3.0.2",
}
swagger = Swagger(
    app,
    config={
        "headers": [],
        "specs": [
            {
                "endpoint": "apispec_1",
                "route": "/apispec_1.json",
                "rule_filter": lambda rule: True,
                "model_filter": lambda tag: True,
            }
        ],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/docs/",
    },
)

routes = [
    {"id": 1, "number": "12", "start_point": "Вокзал", "end_point": "Аэропорт"},
    {"id": 2, "number": "7А", "start_point": "Центр", "end_point": "Университет"},
]
next_id = 3


class RouteInputSchema(Schema):
    number = fields.String(required=True)
    start_point = fields.String(required=True)
    end_point = fields.String(required=True)


class RouteSchema(RouteInputSchema):
    id = fields.Integer(dump_only=True)


@app.get("/api/v1/routes/")
def get_routes():
    """Получить список маршрутов
    ---
    tags:
      - Маршруты
    responses:
      200:
        description: Список маршрутов
        schema:
          type: array
          items:
            $ref: '#/definitions/Route'
    """
    return jsonify(routes), 200


@app.get("/api/v1/routes/<int:route_id>")
def get_route(route_id):
    """Получить маршрут по идентификатору
    ---
    tags:
      - Маршруты
    parameters:
      - name: route_id
        in: path
        required: true
        type: integer
    responses:
      200:
        description: Маршрут найден
        schema:
          $ref: '#/definitions/Route'
      404:
        description: Маршрут не найден
    """
    route = next((item for item in routes if item["id"] == route_id), None)
    if route is None:
        return jsonify({"error": "Маршрут не найден"}), 404
    return jsonify(route), 200


@app.post("/api/v1/routes/")
def create_route():
    """Создать новый маршрут
    ---
    tags:
      - Маршруты
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          $ref: '#/definitions/RouteInput'
    responses:
      201:
        description: Маршрут успешно создан
        schema:
          $ref: '#/definitions/Route'
      400:
        description: Некорректные данные
    """
    global next_id

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Тело запроса должно быть JSON-объектом"}), 400

    try:
        validated = RouteInputSchema().load(data)
    except ValidationError as error:
        return jsonify({"error": "Ошибка проверки данных", "details": error.messages}), 400

    new_route = {"id": next_id, **validated}
    routes.append(new_route)
    next_id += 1
    return jsonify(new_route), 201


@app.delete("/api/v1/routes/<int:route_id>")
def delete_route(route_id):
    """Удалить маршрут
    ---
    tags:
      - Маршруты
    parameters:
      - name: route_id
        in: path
        required: true
        type: integer
    responses:
      200:
        description: Маршрут удалён
      404:
        description: Маршрут не найден
    """
    route = next((item for item in routes if item["id"] == route_id), None)
    if route is None:
        return jsonify({"error": "Маршрут не найден"}), 404

    routes.remove(route)
    return jsonify({"message": "Маршрут успешно удалён"}), 200


@app.errorhandler(400)
def bad_request(_error):
    return jsonify({"error": "Некорректный запрос"}), 400


app.config["definitions"] = {
    "RouteInput": {
        "type": "object",
        "required": ["number", "start_point", "end_point"],
        "properties": {
            "number": {"type": "string", "example": "12"},
            "start_point": {"type": "string", "example": "Вокзал"},
            "end_point": {"type": "string", "example": "Аэропорт"},
        },
    },
    "Route": {
        "type": "object",
        "properties": {
            "id": {"type": "integer", "example": 1},
            "number": {"type": "string", "example": "12"},
            "start_point": {"type": "string", "example": "Вокзал"},
            "end_point": {"type": "string", "example": "Аэропорт"},
        },
    },
}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
