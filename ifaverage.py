tamil = int(input('Enter your Tamil mark: '))
english = int(input('Enter your English mark: '))
maths = int(input('Enter your Maths mark: '))
science = int(input('Enter your Science mark: '))
social = int(input('Enter your Social mark: '))

total = tamil + english + maths + science + social

average = total / 5

print("Total marks:", total)
print("Average marks:", average)

if average < 35:
    print('Additional class is required')
else:
    print('You are a good student')