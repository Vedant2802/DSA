

def rec_multiply(n:int , m:int) -> int:

    if m == 1:
        return n
    else:
        return n + rec_multiply(n , m-1)

print(rec_multiply(2,3))