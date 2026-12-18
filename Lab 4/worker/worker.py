import signal
import socket
import redis

r = redis.Redis(host="redis", decode_responses=True)
name = socket.gethostname()
running = True


def stop(signum, frame):
    global running
    print("Работник", name, "получил сигнал остановки")
    running = False


signal.signal(signal.SIGTERM, stop)


def count_primes(n):
    count = 0
    for i in range(2, n + 1):
        d = 2
        while d * d <= i and i % d != 0:
            d += 1
        if d * d > i:
            count += 1
    return count


print("Работник", name, "запущен")

while running:
    item = r.brpop("tasks", timeout=5)
    if item is None:
        continue

    task = item[1]
    task_id, n = task.split()
    print("Задача", task_id, "взята, n =", n)

    count = count_primes(int(n))
    r.set(f"result:{task_id}", f"Простых чисел до {n}: {count} (посчитал {name})")
    print("Задача", task_id, "готова")

print("Работник", name, "остановлен")
