import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5, 6, 7, 8]
y1 = [1, 4, 9, 16, 25, 36, 49, 64]
y2 = [1, 2, 3, 6, 9, 15, 24, 39]

plt.figure()
plt.plot(x, y1, 'b--.', linewidth=1)
plt.plot(x, y2, 'r--.', linewidth=1)

plt.xlim(0, 8)
plt.ylim(0, 70)

plt.title("Figure", fontsize=24)
plt.xlabel("x-Value", fontsize=16)
plt.ylabel("y-Value", fontsize=16)

plt.savefig("chart.png")
