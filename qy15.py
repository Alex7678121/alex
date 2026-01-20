
list=[]
sum=0
items=int(input("enter items no. to add in  list: "))
for i in range(items):
          user=int(input(f"enter elements in list{i}: "))
          list.append(user)
for num in list:
          sum+=num
                  
                  
print("list",list)
print("sum of list",sum)