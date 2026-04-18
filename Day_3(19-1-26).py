#A = P (1 + r/n)^(nt)

principal_val = float(input("Enter the value :"))
interest_rate = float(input("Enter the intersest rate : "))
times_interset_per_year = float(input("enter the value : "))
number_of_year = float(input("enter the number of years money is interested "))

result = principal_val*(1+interest_rate/100)**(times_interset_per_year*number_of_year)
print(result)
compound_interest= result-principal_val
print('compound interest' , compound_interest)



num_1=int(input("enter the value : "))
result = 'value_even' if num_1%2==0 else 'value_odd'
print(result)

age = int (input("Enter the age: "))
result_1 = 'adult' if age>=18 else 'child'
print(result_1)

