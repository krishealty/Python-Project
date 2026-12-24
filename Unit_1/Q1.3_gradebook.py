# Name: Krish Lalwani
# Roll Number: 10696
# Unit: 1
# Question Number: 1.3

def grade(p):
    return next(g for t,g in [(90,"A"),(75,"B"),(60,"C"),(40,"D"),(0,"F")] if p>=t)
while True:
    try:
        n = int(input("Number of students: "))
        if n>0: break
    except ValueError: pass
students = ()
for i in range(n):
    roll = input("Roll number: ")
    name = input("Name: ")
    while True:
        try:
            marks = tuple(map(float,input("Four marks: ").split()))
            if len(marks)==4 and all(0<=m<=100 for m in marks): break
        except ValueError: pass
        print("Enter four marks from 0 to 100.")
    students += ((roll,name,marks),)
for roll,name,marks in students:
    total = sum(marks)
    print(f"{roll:10} {name:20} {total:7.2f} {total/4:6.2f}% {grade(total/4)}")
ranked = sorted(students,key=lambda s:sum(s[2]),reverse=True)
print("Topper:", ranked[0][1], "Lowest:", ranked[-1][1])
print("Subject averages:", tuple(round(sum(s[2][i] for s in students)/n,2) for i in range(4)))
print("Passing all:", sum(all(m>=40 for m in s[2]) for s in students))
print("Ranked names:", tuple(s[1] for s in ranked))
