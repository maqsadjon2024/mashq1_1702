#1
def juftmi(n):
    if n % 2 == 0:
        return True
    return False

print(juftmi(10))

#2
def kvadrat(n):
    return n * n

print(kvadrat(7))

#3
def katta(a, b):
    if a > b:
        return a
    return b

print(katta(10, 25))

#4
def yigindi(numbers):
    s = 0
    for n in numbers:
        s += n
    return s

print(yigindi([1,2,3,4,5]))

#5
def juftlar(lst):
    natija = []
    for n in lst:
        if n % 2 == 0:
            natija.append(n)
    return natija

print(juftlar([1,2,3,4,5,6,7,8]))

#6
def teskari(text):
    return text[::-1]

print(teskari("python"))
