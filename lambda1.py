# numbers=[10,21,30,41,50,61,70]
# even=filter(lambda n: n%2==0,numbers)
# print(list(even))



# add=lambda a,b:a+b
# print(add(12,34))


# square=lambda n: n**2
# print(square(3))


# even=lambda n: "even" if n%2 ==0 else "odd"
# print(even(7))


# lastchar=lambda c: c[-1]
# print(lastchar("hello"))

# num=[2,3,4,5]
# cube=map(lambda n:n**3,num)
# print(list(cube))

# numbers=[10,21,30,41,50,61,70,100,30,50]
# GREATER=filter(lambda n: n>50 , numbers)
# print(list(GREATER))



# names=["hello","51","python","xyz","pro","1"]
# sort=sorted(names,key=lambda n:len(n))
# print(list(sort))


# names = ["ABC", "def", "abc", "apple", "orange"]
# filtered = filter(lambda x: x.lower().startswith('a'), names)
# print(list(filtered))


# check=lambda n: "positive" if n>0 else "negative" if n<0 else "zero"
# print(check(-11))
# print(check(10))
# print(check(0))


# fahrenheit=lambda c: (c*9/5)+35
# print(fahrenheit(28))


# names=["hello","5144","python","xyz","pro","153453"]
# filtered=filter(lambda n: len(n) >5,names)
# print(list(filtered))

# 
# names=["hello","5144","python","pro","1","22","77777777","4563289"]
# lennames=sorted(map(lambda n: len(n),names))
# print(list(lennames))


# words=["racecar","madam","apple","123321","orange"]
# palindromes=filter(lambda w: w==w[::-1],words)
# print(list(palindromes))


palindromes=(lambda w: w==w[::-1])
print(palindromes("racear"))


