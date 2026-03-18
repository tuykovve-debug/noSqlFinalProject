from pymongo import MongoClient
from datetime import datetime
import random
import time
from concurrent.futures import ThreadPoolExecutor
import matplotlib.pyplot as plt

client = MongoClient("mongodb://localhost:28000")
db = client.university
grades = db.grades

NUM_RECORDS = 5000
def insert_task(i):
    doc = {
        "student_id": f"S{i}",
        "course_code": f"CS{random.randint(1,50)}",
        "grade": random.randint(0, 10),
        "date": datetime.now()
    }
    start = time.time()
    grades.insert_one(doc)
    return time.time() - start


def run_test(threads):
    start = time.time()

    with ThreadPoolExecutor(max_workers=threads) as executor:
        list(executor.map(insert_task, range(NUM_RECORDS)))

    duration = time.time() - start
    ops = NUM_RECORDS / duration
    return ops


thread_counts = [1, 2, 4, 8, 16]
results = []

for t in thread_counts:
    print(f"Тест с {t} потоками...")
    ops = run_test(t)
    results.append(ops)

plt.plot(thread_counts, results)
plt.xlabel("Потоки")
plt.ylabel("Ops/sec")
plt.title("Производительность MongoDB (шардинг)")
plt.grid()
plt.savefig("performance.png")
plt.show()