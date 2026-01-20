def fun(str):
          if str.startswith("A"):
                  print("yes ! it starts with A")
                  if str=="Alia Bhatt":
                          print("I know you are alia bhatt")
                  else:
                          print("you are not Alia bhatt")
          else:
                  print("No its not starting with A")
str=input("enter you name: ")
print(fun(str))