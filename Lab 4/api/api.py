from flask import Flask, request
import redis

app = Flask(__name__)
r = redis.Redis(host="redis", decode_responses=True)


@app.post("/task")
def add_task():
    n = request.args.get("n", type=int)
    if n is None:
        return "Нужно указать целое число n\n", 400

    task_id = r.incr("last_id")
    r.lpush("tasks", f"{task_id} {n}")
    return f"Задача {task_id} поставлена в очередь\n"


@app.get("/result/<int:task_id>")
def get_result(task_id):
    result = r.get(f"result:{task_id}")
    if result is None:
        return "Результата пока нет\n", 404
    return result + "\n"


app.run(host="0.0.0.0", port=5000)
