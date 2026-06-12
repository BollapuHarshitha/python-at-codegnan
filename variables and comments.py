Python 3.10.1 (tags/v3.10.1:2cd268a, Dec  6 2021, 19:10:37) [MSC v.1929 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
num1,num2,num3 = 10,20,30
print(num1)10
SyntaxError: invalid syntax
print(num1)
10
print(num2)
20
print("num3")
num3
print(num3)
30
num1 = num2 = num3 = 10
print(num1)
10
print(num2,num3)
10 10
print(id(num1))
2915896328720
print(id(num2))
2915896328720
a,b=10,20
print(id(a),id(b))
2915896328720 2915896329040
a,b=256,256
print(id(a),id(b))
2915896336592 2915896336592
a,b=257,257
print (id(a),id(b))
2915933369232 2915933369232
a=10
b=20
a,b=10,20
printid9a),id(b)
SyntaxError: unmatched ')'
print (id(a),id(b))
2915896328720 2915896329040
a,b=b,a
print (id(a),id(b))
2915896329040 2915896328720
print(a,b)
20 10
