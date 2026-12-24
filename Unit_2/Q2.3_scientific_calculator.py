# Name: Krish Lalwani
# Roll Number: 10696
# Unit: 2
# Question Number: 2.3

import math
class NegativeSqrtError(Exception): pass
def calculate(op,a,b=0):
    if op=="+": return a+b
    if op=="-": return a-b
    if op=="*": return a*b
    if op=="/": return a/b
    if op=="pow": return math.pow(a,b)
    if op=="sqrt":
        if a<0: raise NegativeSqrtError("Negative square root")
        return math.sqrt(a)
    if op=="log": return math.log(a)
    if op in ("sin","cos","tan"): return getattr(math,op)(math.radians(a))
    raise ValueError("Unknown operation")
history=[]
while True:
    op=input("+ - * / pow sqrt log sin cos tan history exit: ")
    if op=="exit": break
    if op=="history": print(history); continue
    status="Failed"
    try:
        a=float(input("Number: "))
        b=float(input("Second number: ")) if op in ("+","-","*","/","pow") else 0
        result=calculate(op,a,b)
        if not math.isfinite(result): raise OverflowError("Non-finite result")
    except (ValueError,ZeroDivisionError,OverflowError,NegativeSqrtError) as e: print("Error:",e)
    else:
        history.append(dict(operation=op,a=a,b=b,result=result)); print(result); status="Success"
    finally: print("Audit:",status)
