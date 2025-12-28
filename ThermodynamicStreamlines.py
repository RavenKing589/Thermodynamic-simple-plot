import numpy as np
import matplotlib.pyplot as plt

n = 5
x = np.linspace(-n, n, 10)
y = np.linspace(-n, n, 10)


X, Y = np.meshgrid(x, y)

U = X**2 + Y - 1
V = X - Y**2 + 1

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)

stream1 = plt.streamplot(X, Y, U, V, density=[2, 1], color=U, cmap="jet")
plt.title("Stream - U")
plt.xlabel("X")
plt.ylabel("Y")


plt.colorbar(stream1.lines)
plt.xlim(-n, n)
plt.ylim(-n, n)
plt.tight_layout(pad=3.0)
plt.scatter(X, Y)
plt.show()


### this is the second plot

plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 2)

stream2 = plt.streamplot(X, Y, U, V, density=[2, 1], color=V, cmap="jet")
plt.title("Stream - V")
plt.xlabel("X")
plt.ylabel("Y")


plt.colorbar(stream2.lines)
plt.xlim(-n, n)
plt.ylim(-n, n)
plt.tight_layout(pad=3.0)
plt.scatter(X, Y)
plt.show()
