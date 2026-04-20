tup=(1,2,3,1,4,5)
print(tup)
l10=[1,2,3,4,5,1,2]
print(l10)
s1=set(l10)
print(s1)
d1={1:"a",2:"b",2:"c"}
print(d1[2])
s2={1,3,4,5,1,5,6,9}
print(s2," ",type(s2))

num=[10,20,30,40,50]

it=iter(num)

print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))

def my_gen():
    yield 1
    yield 2
    yield 3

g=my_gen()
print(next(g))
print(next(g))
print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))

def reverse1(one):
    # one=12321\
    one1=str(one).lower()

    if one1 == one1[::-1]:
        print("Is palindrome")
    else:
        print("Is Not Palindrome")

reverse1(12321)
reverse1(14532)
reverse1("Kaif")
reverse1("Madam")