class point:
          def __init__(self,val,val2):
                  self.val=val
                  self.val2=val2

          def __add__(self,other):
                  return point(self.val+other.val,self.val2+other.val2)
          def __sub__(self,other):
                  return point(self.val-other.val,self.val2-other.val2)
          def __mul__(self,other):
                  return point(self.val*other.val,self.val2*other.val2)
          def __div__(self,other):
                  return point(self.val/other.val,self.val2/other.val2)
          def __repr__(self):
                   return f"point {self.val},{self.val2} "
                          
values=point(12,8)
#values(val= 12),values(val2 =8)
others=point(6,4)
#other(val=6), other(val2=4)

print("Add :",values+others)
print("sub :",values-others)
print("mul :",values*others)
print("div :",values/others)
