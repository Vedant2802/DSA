#  sum multiply using recursion

def rec_mult(a:int,b:int):
    if b == 1 :
        return a
    else:
        return a + rec_mult(a , b-1)

a = rec_mult(5,4)

print(a)


# n**p

def power_recur(n:int,p:int):

    if p == 1:
        return n
    elif p == 0:
        return 1
    else:
        return n * power_recur(n , p-1)
        
print(power_recur(2,4))


# Factorial

def fact_recur(n:int):
    if n == 1:
        return 1
    else:
        return n * fact_recur(n-1)

print(fact_recur(5))

# Fibonacci

# base cases fib(1) = 1 , fib (2) = 2

def fib_recur(n:int):
    if n == 1 or n == 2:
        return 1
    else:
        return fib_recur(n - 1) + fib_recur(n - 2)

print (fib_recur(8))


# Efficient fibonacci using dictionaries

d = dict()

def fib_eff(n:int , d:dict):

    if n in d:
        return d[n]
    elif  n == 1 or n == 2:
        return 1
    else:
        ans = fib_eff(n-1 ,d) + fib_eff(n-2 , d)
        d[n] = ans
        return ans

print(fib_eff(8 , d))