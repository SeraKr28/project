import pandas as pd
import np as np



a = np.array([[1, 2, 3],
              [4, '5', 6],
              [7, 8, 9]], dtype=np.int32)
print(a[1, 1])
print(type(a[1,1]))


b = np.full((2, 3, 4), 9)
print(b)

x_values = np.arange(0,1000, 5)
print(x_values)

z_values = np.linspace(0, 1000, 5)
print(z_values)

l1 = [1, 2, 3, 4, 5]
l2 = [6, 7, 8, 9, 0]

a1 = np.array(l1)
a2 = np.array(l2)

print(l1 * 5)
print(a1 * 5)


a1 = np.append(a1, [10, 11, 12])
print(a1)

a1 = np.insert(a1, 5, [6, 7, 8, 9])
print(a1)