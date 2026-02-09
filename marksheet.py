subject_1 = float(input())
subject_2 = float(input())
subject_3 = float(input())
subject_4 = float(input())
subject_5 = float(input())

total,average,percentage,grade = None,None,None,None

total = subject_1+subject_2+subject_3+subject_4+subject_5
average = total/5.0
percentage = (total/500.0)*100

if percentage>=80:
    grade = 'A'
    
elif percentage>=70 and percentage<80:
    grade = 'B'
    
elif percentage>=60 and percentage<70:
    grade = 'C'
    
elif percentage>=40 and percentage<60:
    grade = 'D'
    
    print("\n Total marks is: \t",total,"/500.00")
    print("\n Average marks is: \t",average)
    print("\n percentage is: \t",percentage,"%")
    print("\n The grade is  \t",grade)
