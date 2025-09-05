import np as np
a = np.array([1, 2, 3], dtype=('int16'))
print(a)

b = np.array([[9.0, 8.0, 7.0], [6.0, 5.0, 4.0]], dtype=('float32'))
print(b)

# get dimension:
print(a.ndim)
print(b.ndim)

# get shape:
print(a.shape) # it is 1 dimension, so just how many numbers are in the list - 3
print(b.shape) # it is 2 dimensional, so first number is the dimensions - 2, and second number are how many numbers in each list - 3

# get type
print(a.dtype) # specifies the data type - in that case int 32 if we did not edit it to int 16!
print(b.dtype) # same here, it would have used float 64 on default, we cut out the data

# get size
print(a.itemsize) # gets how many bites were used - 2 bytes = 8 bites x 2
print(b.itemsize)

# get total size
print(a.nbytes) # prints how many bytes were used as a whole (for each number) - 3 numbers x 8 bits = 24 bits
print(b.nbytes)

c = np.array([[1,2,3,4,5,6,7], [8,9,10,11,12,13,14]])
print(c)

#get a specific element [rOW, cOlumn]
print(c[1, 5])

# get a specific row
print(c[0, :])

# get a specific columnt
print(c[:, 2])

# getting a little fancy [startindex : endindex: stepsize]
print(c[0, 1:6:2])

# changing numbers
c[1,5] = 20
print(c)

c[:,2] = [1,2]
print(c)

#3d example
e = np.array([[[1,2], [3,4]], [[5,6], [7,8]]])
print(e)
# get a specific element (better to work outside in)
print(e[0,1,1])
print(e[:,1,:])

# replace
e[:,1,:] = [[9,9], [8,8]]
print(e)


# all 0s metrix
print(np.zeros((2,3,3))) # you can do all dimensions

# all 1s metrix
print(np.ones((4,2,2)))

# any other number's matrix
print(np.full((2,2),99)) # first we specify the dimension - 2 by 2 and than we specify the number

# any other number (full_like)
print(np.full_like(e, 4))

# random decimal numbers
print(np.random.rand(4,2)) # prints random numbers between 0 and 1

#random int values
print(np.random.randint(7, size=(3,3)))

#identity matrix
print(np.identity(3)) # creates a sqaured matrix with 1s in the main diagonal and all other numbers are 0s

#repeat an array
arr = np.array([[1,2,3]])
r1= np.repeat(arr, 3, axis=0) # prints 1 2 3, 3 times in rows. The whole code
print(r1)


#exercise
arr1 = np.zeros((5,5), dtype=int)
arr1[0, :] = 1 #top row
arr1[-1, :] = 1 # bottom row
arr1[:, 0] = 1 # left column
arr1[:, -1] = 1 # right column
arr1[2,2] = 9
print(arr1)

# be careful when copying arrays
f = np.array([1,2,3])
d = f.copy()
print(f)
print(d)
# if
d[0] = 100
print(d)
print(f)
# even though we changed the first number in d, it changes it also for the first array, because thats where d searches for the number
# fix this by adding .copy on d = f.copy


#MATHEMATICS
g= np.array([1, 2, 3, 4])
print(g)
print(g + 2)
print(g - 2)
print(g * 2)
print(g / 2)
print(g ** 2)

#take the sin
print(np.sin(g))


### statistics!!

stats = np.array([[1,2,3], [4,5,6]])
print(np.min(stats, axis=0))
print(np.max(stats, axis=1))
print(np.sum(stats, axis=0))


before = np.array([[1,2,3,4], [5,6,7,8]])
print(before)
print(before.reshape((8,1)))
# or
after = before.reshape((2,2,2)) # first are the rows, then the colums! If you add one more number and make it 2,2,2, the third one stands for block
print(after)

# verticaly stacking
v1 = np.array([1,2,3,4]) 
v2 = np.array([5,6,7,8])
print(np.vstack([v1,v2])) # stacks both arrays into 1 matrix verticaly 
# horizontal stacking
h1 = np.ones((2,4))
h2 = np.zeros((2,2))
print(h1)
print(h2)
print(np.hstack([h1,h2]))

# using a file
filedata = np.genfromtxt('text.txt', delimiter=',') # the file has to be in the same folder as the coding file, or you have to navigate it to the exact location
filedata = filedata.astype(int)
print(filedata)

print("") ## printed to see where the next code is!
# advanced indexing and boolean masking
print(filedata[filedata>50])

z = np.array([1,2,3,4,5,6,7,8])
print(z[[0,3,6]])
print("")
print(np.all(filedata>50, axis=0))
print(np.any(filedata>50, axis=0))