# class MYCLASS:
          # def sum(self,a=None,b=None,c=None):
          #         if a!=None and b!=None and c!=None:
                    #       print("the sum of 3 numbers:",a+b+c)
          #         elif a!=None and b!=None :
                    #       print("The sum of 2 numbers:",a+b)
          #         else :
                    #       print("please provide 2 or 3 arguments ")
# t=MYCLASS()
# t.sum(10,20)
# t.sum(10,20,30)
# t.sum(10)


# ques 2-------------
class myclass:
          def sum(self,*a):
           total=0
           for i in a :
                 total=total+i
                 
                 print("The sum :",total)

t=myclass()
t.sum(10,20)
t.sum(10,20,30)
t.sum(10)
t.sum()