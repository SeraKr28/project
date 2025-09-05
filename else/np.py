import numpy as np

a1 = np.array([[1, 2, 3,4 ,5],
             [6, 7, 8, 9, 10]])
a2=np.array([[11, 12, 13, 14, 15],
             [16, 17, 18, 19, 20]])

# print(a.reshape(2, 5, 2))


#print(a.transpose())
# a3 = np.concatenate((a1, a2), axis=0)

a4 = np.stack((a1, a2))
# print(a4)

numbers = np.random.randint(100, size=(2, 3, 4))
print(numbers)