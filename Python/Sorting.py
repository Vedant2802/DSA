# Going from worst to bese sorting algorithms

# Random Sort also called as BogoSort
# The sudo code will be something like this

# def bogo_sort(L:list)->list:
#     while not is_sorted(L):
#         randdom.shuffle()


# def is_sorted(L:list)->list:
#     is_correct = False
#     it_is_sorted = []
#     final_result = False
#     for i in range(len(L)-1):
#         if L[i+1] >= L[i]:
#             is_correct = True
#             it_is_sorted.append(is_correct)
#         else:
#             is_correct = False
#             it_is_sorted.append(is_correct)
#     for i in it_is_sorted:
#         if i == True:
#             final_result = True
#         else:
#             final_result = False
#             break
#     return final_result

        
# my_list = [2,4,5,1]
            
# print(is_sorted(my_list))

# is_sorted function

# def is_sorted(L: list) -> bool:
#     return all(L[i + 1] >= L[i] for i in range(len(L) - 1))

# def is_sorted(L:list)->bool:
#     for i in range(len(L) - 1):
#         if L[i+1] < L[i]:
#             return False
#     return True

#  Bubble Sort
# Inner loop is for doing the comparision outher loop is for doing the passes

# def bubble_sort(L: list) -> list:
#     swap = True
#     while swap:
#         swap = False
#         for i in range(len(L) - 1):
#             if L[i + 1] < L[i]:
#                 swap = True
#                 # Tuple unpacking
#                 L[i], L[i + 1] = L[i + 1], L[i]
#     return L


# my_list = [4, 2, 5, 1]
# print(bubble_sort(my_list))  # [1, 2, 4, 5]

# L = [10,40]

# def sort(L:list)->list:
#     for i in range(len(L) - 1):
#         temp = L[i+1]
#         L[i+1] = L[i]
#         L[i] = temp
#     return L


# print(sort(L))

# Selection sort iterative solution

def selection_sort(L:list)->list:

    for i in range(len(L)):
        for j in range(i , len(L)):
            if L[j] < L[i]:
                L[j] , L[i] = L[i] , L[j]
    return L    

L = [1 ,3 , 5, 7, 82 , 1, 0]

print(selection_sort(L))
        