status = 643
match status :
          case 200:
                print ("success")
          case 404 :
                print ("not found")
          case _:
              print ("unknown")  