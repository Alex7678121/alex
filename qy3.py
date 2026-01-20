def fun(salary):
        if (salary>10000) and (salary<50000):
                tax_rate=0.0
        elif(salary>50000) and (salary<500000):
                tax_rate=0.10    
        elif(salary>500000) and (salary<1000000):
                tax_rate=0.25
        elif(salary>1000000) and (salary<5000000):
                tax_rate=0.35
        else:
                tax_rate=0.45
        tax_amount=salary * tax_rate
        net_income=salary - tax_amount
        return net_income
             
salary=float(input("enter the number: "))
print(fun(salary))


        
                

