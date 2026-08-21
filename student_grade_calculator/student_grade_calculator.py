name=input("\nEnter the Student name : ")
rollno=input("Enter the Roll Number : ")
n=int(input("Enter the Total Number of Subjects : "))

arr=[]
for i in range(1,n+1):
    x=int(input(f"Enter the marks in subject {i} : "))
    arr.append(x)

total=sum(arr)
percentage=(total/(n*100))*100

if percentage >= 90:
    grade = 'A+'
elif percentage >= 80:
    grade = 'A'
elif percentage >= 70:
    grade = 'B'
elif percentage >= 60:
    grade = 'C'
elif percentage >= 50:
    grade = 'D'
else:
    grade = 'F'

print("\n=====Student Result=====\nName : ",name,"\nRoll Number : ",rollno,"\nTotal Marks : ",total,"\nPercentage : %.1f %%"%(percentage),"\nGrade : ",grade,"\n")
