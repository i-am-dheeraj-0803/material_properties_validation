# import numpy as np 
# a=np.array([1,2,3])
# a=np.array([[1,2],[3,4]],dtype=np.float64)
# print(a)
# print(a.ndim)
# print(a.itemsize)
# print(a.size)
# print(a.shape)
# print((a.reshape(4,1)))
# d=np.zeros((3,2))
# e=np.ones((2,3))
# print(d)
# print(e)
# f=np.linspace(1,5,4)
# print(a.reshape(4,1))
# print(f[-1])



# import numpy as np

# a=np.array([[1,2],[3,4]])
# b=np.array([[5,4],[3,2]])

# print(a) 
# print(a.ravel())
# print(a.itemsize)
# print(a.shape)
# print(a.size)
# print(a[1])
# s=a.reshape(1,6)
# print(s)
# print(np.linspace(1,5,10))
# print(a.max())
# print(a.sum())
# print(a.sum(axis=0))


# c=a.dot(b)
# print(c)


# a=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(a)
# d=a[:,0:2]
# print(d)
# print(d.ndim)
# for row in a:
#    for i in row:
#       print(i)


# a=np.arange(6).reshape(3,2)
# b=np.arange(6,12).reshape(3,2)
# # print(np.hstack((a,b)))
# # print(a)
# res=(np.vsplit(a,3))
# print(res)
# print(a)
# b=a>1
# print(b)
# a[b]=-1
# print(a)






import numpy as np 
# a=np.array([[1,2],[3,4],[5,6]])
# # print(a.dtype)
# print(a.ndim)

# a=[[1,2],[3,4],[5,6]]
# print(a[1][0])
# b=np.asarray(a,dtype=int,order='F')
# # print(b)

# for i in np.nditer(b):
#    print(i)
# for i in b:
#    print(i[0])

# a=b"Welcome to my world"
# # b=np.frombuffer(a,dtype="S1",count=3,offset=10)
# # print(f"The print statement is {b}")
# a=[10,30,40,50]
# # print(type(a))
# b=np.fromiter(a,dtype=float,count=4)
# print(type(b))


# a=np.zeros([2,3],dtype=int)
# b=np.ones([2,3])
# c=a+b

# a=np.full([3,3,4],4)
# # print(a)
# a=np.eye(3,3)
# b=np.flat(a)
# print(b)
# for i in np.nditer(c,order="F"):
#    print(i)

# a=np.arange(10,100,10)
# print(a)
# for i in np.nditer(a,order="F"):
#    print(i)

# a=np.linspace(10,100,10,endpoint=False,retstep=True,dtype=int)
# print(a)

# a=np.logspace(1,10,20,base=2)
# print(a)

# a=np.array([[1,2],[3,4],[5,6]])
# b=np.array([[7,8],[10,11],[12,13]])

# a=np.array([1,3,4,5,6,7,8,2])
# print(np.exp(a))
# c=np.sort(a)
# c=np.split(a,2)
# print(c[1])


# c=np.stack((a,b),axis=1)
# print(c)
# c=np.concatenate((a,b),axis=1)
# print(c)
# print(np.dstack((a,b)))
# print(np.stack([a,b]))
# c=np.vstack([a,b])
# print(c)

# c=np.concatenate((a,b),axis=1)
# print(c)


# print(a.dtype)
# print(np.hstack([a,b]))

# b=np.copy(a)
# print(b)

# b=a.view()
# print(b)

# a=np.zeros([3,4,3])
# print(a)

# a=np.array([1,2,3,4,0])
# print(np.sort(a))
# for i in np.nditer(a,order="A"):
#    print(i)


# a=np.array([[1,2,3,4],[5,6,7,8]])
# print(a)
# a=[1.6,2,3,4,5]
# b=np.asarray(a,dtype=int)
# print(b)
# b=np.zeros([3,3,4])
# b=np.full([2,3],5)
# b=np.random.rand(2,4)
# print(b)

# a=np.array([1,2,3])
# b=np.array([[1,2,3],[4,5,6]])
# c=np.array([[[1,2,3],[4,5,6]],[[7,8,9],[10,11,12]]])
# print(np.ndim(c))

# a=[[1,2,3],[5,6,7]]
# b=np.asarray(a,dtype=int,order="C")
# for i in np.nditer(b):
#    print(i)
# print(b)

# a=b"Welcome to my world"
# print(a)
# b=np.frombuffer(a,dtype="S1",offset=9,count=3)
# print(b)

# a=np.full([2,3,3],6)
# a=np.random.rand(2,3)
# a=np.ones([3,3,3])
# a=np.eye(3)

# a=np.arange(0,19,2,dtype=float)
# b=a.reshape(10,1)
# print(b)



# a={"Sai",10,22}
# print(len(a))
# for i in a:
#    print(i)

# a=set()
# print(type(a))
# a.add(3)
# print(a)
# a.update([2,3,3,3,3,4,5,"sai"])
# print(a)
# a.remove(3)
# print(a)
# print(a.pop())
# print(a)
# b={2,4,6,7}
# c={2,7}
# print(a&b&c)


# a=[[1,2,3],[4,5,6]]
# b=np.asarray(a,dtype=float,order='C')
# for i in np.nditer(b):
#    print(i)
# print(np.ndim(b))
# print(b)

# a=np.array([[1,2],[3,4]])
# print(a)
# print(np.random.rand(2))
# print(np.ones((2,3)))

# np.random.seed(100)
# c=np.random.randint(10,80,10)
# print(c)

# a=(np.full(shape=(2,3,3),fill_value=2.9))
# print(a[0,1,])
# a=np.array([[1,2,3],[4,5,6]])
# b=np.array([[7,8,9],[10,11,12]])


# c=np.concatenate((a,b),dtype=float,axis=1)
# print(c[1])

# d=np.vstack([a,b],dtype=float)
# print(d)
# print(c)
# d=np.hstack((a,b))
# print(d)
# d="dheeraj"
# print(d)



# a=np.arange(10).reshape(2,5)
# # b=np.vsplit(a,6)
# print(a)

# b=np.hsplit(a,(2,5))
# # print()
# print(b)

# a=np.random.randint(10,50,3)
# print(a)

# np.random.seed(100)
# a=np.random.randint(10,100,9)
# print(a)
# # print(a.reshape((4,2)))
# print(a.reshape((1,3,3)))

# a=np.array([[1,2,3],[4,5,6]])
# b=np.array([[7,8,9],[10,11,12]])
# print(a)
# print(b)
# print(np.vstack((a,b)))
# print(np.hstack((a,b)))

# import numpy as np

# # Larger array
# larger_array = np.random.rand(3, 4, 2)

# # Smaller array
# smaller_array = np.random.rand(1, 4, 2)

# # Broadcasting: Start comparing from the last dimension (2) and move backward
# result = larger_array + smaller_array

# print("Shape of larger_array:", larger_array.shape)
# print("Shape of smaller_array:", smaller_array.shape)
# print("Shape of result:", result.shape)


# x = np.arange(20).reshape(4,5)
# print(x)
# print(x.mean(axis=1))


# x = np.array([[-2], 
#               [2]])
# y = np.array([[-3, 3]])
# print(x+y)


# x=[1,2,3,4,5,6]
# y=np.array(x)
# print(y[1:5:3])

# y=np.array([[0,1,2],[3,4,5]])
# print(y[1:2])

# a=np.array([1,2,3,4,5,6,7])
# print(a[-1:-3:-1])

# a=np.array([[[-1,1],[-2,2]],[[-4,4],[-5,5]],[[-7,7],[-9,9]]])
# print(a[1,1])

# import numpy as np

# x = np.arange(12).reshape(3,4)
# print(x[:,1])


# import numpy as np

# x = np.arange(30).reshape(3,5,2)
# print(x[1,::2,1])