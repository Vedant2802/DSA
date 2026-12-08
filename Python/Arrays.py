import sys

# print(sys.getsizeof([]))
# print(sys.getsizeof([0]*10))

# a = []
# for i in range(70):
#     cap = (sys.getsizeof(a) - 56) // 8
#     print(len(a) , cap)
#     a.append(i)

# creating a grid like this simply points the row addresses to the same list so changing one changes other also
grid = [[0]*3]*3

# correct way is to use a list comprehension

grid = [[0]*3 for _ in range(3)]