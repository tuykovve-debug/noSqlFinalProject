import matplotlib.pyplot as plt

threads = [1, 2, 4, 8, 16]
ops = [100, 180, 320, 500, 650]

plt.plot(threads, ops)
plt.xlabel("Потоки")
plt.ylabel("Ops/sec")
plt.title("Производительность системы")
plt.grid()

plt.savefig("performance.png")
plt.show()