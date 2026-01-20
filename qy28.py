class registration:
          def __init__(self):
                    self.id=int(input("enter registration Id: "))
                    self.name=input("Enter Your Name:")
                    self.mobile_number=int(input("enter registration Id: "))
          def getinfo(self):
                  return F'{self.id,self.name,self.mobile_number}'
users=[]
while True:
        user=registration()
        users.append(user.getinfo())
        choose=input("enter 5 or Exit (1 for continue ): ")  .lower()
        
        if choose==5 or "exit":
         break
        else:
         continue
print("details of users: ")
for u in users:
       print(u)                       

        

                          
                  
                   