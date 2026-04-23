
# 1. feladat

# 1. megoldás
gen = ((i + 1) for i in range(5))

for i in gen:
    print(i)

print("-" * 10)

# 2. megoldás
gen = (i for i in range(6) if i > 0)

for i in gen:
    print(i)

print("-" * 10)

# 3. megoldás
gen = (i for i in range(1, 6))

for i in gen:
    print(i)

print("-" * 10)

# 4. megoldás

def gen_fgv():
    for i in range(1, 6):
        yield i

for i in gen_fgv():
    print(i)

print("=" * 10)

# 2. feladat
# Írjunk generátort, ami páros számokat ad vissza 0–10 között.

#1
gen2 = (2 * i for i in range(0, 5))
for i in gen2:
    print(i)

print("-" * 10)

#2
gen2 = (i for i in range(0, 10) if i % 2 == 0)
for i in gen2:
    print(i)

print("-" * 10)
#3
def gen2_fgv():
    for i in range(0, 5):
        yield 2 * i

for i in gen2_fgv():
    print(i)

print("=" * 10)

# 3. feladat
# Készítsünk lambda függvényt, ami négyzetre emel egy számot.

#1
negyzet_fgv = lambda x: x * x

elemek = [2, 3, 4]

for i in elemek:
    print(negyzet_fgv(i))

print("-" * 10)

#2
print(list(map(lambda i: i ** 2, [2, 3, 4])))
print("-" * 10)

#3

for i in map(lambda i: i ** 2, [2, 3, 4]):
    print(i)

# 4. feladat
"""
Készítünk listát 1–10 közötti számokkal lista kifejezés segítségével, amely:
csak a páratlan számokat tartalmazza
minden számot megszoroz 3-mal
"""
print("=" * 10)

lista = [3 * x for x in range(1, 10) if x % 2 == 1]
print(lista)

# 5. feladat
"""
Adott lista: [10, 15, 20, 25]
Használjuk:

lambda + map → szorozd meg 3-mal
lambda + filter → csak 20 felettiek
"""
print("=" * 10)

lista = [10, 15, 20, 25]

for elem in filter(lambda x : x > 20, map(lambda x : 3 * x, lista)):
    print(elem)

# 6. feladat
print("=" * 10)

lista = [i for i in range(1, 1000)]
generator = (i for i in range(1, 1000))

print(lista)
print(generator)

print(lista[0:10])

for i in range(10):
    print(next(generator), end=' ')
