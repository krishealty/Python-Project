# Name: Krish Lalwani
# Roll Number: 10696
# Unit: 2
# Question Number: 2.2

from functools import lru_cache
operations = 0
@lru_cache(None)
def fib(n):
    return n if n<2 else fib(n-1)+fib(n-2)
def factorial(n):
    return 1 if n<2 else n*factorial(n-1)
def recursive_sum(a):
    return 0 if not a else a[0]+recursive_sum(a[1:])
def search(a,x,lo,hi):
    if lo>hi: return -1
    mid=(lo+hi)//2
    if a[mid]==x: return mid
    return search(a,x,lo,mid-1) if x<a[mid] else search(a,x,mid+1,hi)
def pipeline(values, discount=0.1):
    clean=list(filter(lambda x:x>=0,values))
    evens=list(filter(lambda x:x%2==0,clean))
    return clean,evens,list(map(lambda x:x*(1-discount),clean)),list(map(lambda x:x*x,evens))
def run():
    global operations
    while True:
        c=input("1 Fibonacci 2 Factorial 3 Sum 4 Search 5 Pipeline 0 Exit: ")
        if c=="0": break
        try:
            if c in ("1","2"):
                n=int(input("n (0-100): "))
                if not 0<=n<=100: raise ValueError("Out of range")
                result=[fib(i) for i in range(n)] if c=="1" else factorial(n)
            elif c in ("3","4","5"):
                a=list(map(int,input("Numbers: ").split()))
                if len(a)>500: raise ValueError("Too many numbers")
                if c=="3": result=recursive_sum(a)
                elif c=="4":
                    a.sort(); print("Sorted:",a); result=search(a,int(input("Target: ")),0,len(a)-1)
                else: result=pipeline(values=a); print("Custom discount:",pipeline(a,discount=0.2))
            else: continue
            operations+=1
            print(result,"Operations:",operations)
        except ValueError as e: print(e)
run()
