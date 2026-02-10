import numpy as np
import matplotlib.pyplot as plt
a = [10,20,30,40]
b = np.array(a)
print(b)
print(type(b))

print(b.max())
print(b.mean())
print(b.std())
print(b.min())

c = b.copy()
print(c)


plt.plot(c)
plt.show()
