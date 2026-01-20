while True:
        num1=int(input("enter the number1: "))
        num2=int(input("enter the number2: "))

        print("enter operator(+,-,X,/)(5) for break)")

        op=input("enter op: ")

        if op=="+":
          print(num1+num2)
        elif op=="-":
              print(num1-num2)
        elif op=="X":
              print(num1*num2)
        elif op=="/":
             print(num1/num2)
        elif op=="5":
             print("close")
             break 
        else:
             print("invalid operator")
             




