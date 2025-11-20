# 16. cvicenie
# student: Denys Klymiv
# datum: 20.11.2025

# 1
# def max(*post):
#     if len(post) == 0:
#         raise TypeError('chybajuci parameter')
#
#     if len(post) == 1:
#         jediný = post[0]
#
#         try:
#             it = iter(jediný)
#         except TypeError:
#             raise TypeError('chybajuci parameter')
#
#         try:
#             prv = next(it)
#         except StopIteration:
#             raise TypeError('chybajuci parameter')
#
#         maximum = prv
#         for x in it:
#             if x > maximum:
#                 maximum = x
#         return maximum
#
#     maximum = post[0]
#     for x in post[1:]:
#         if x > maximum:
#             maximum = x
#     return maximum

#2
# def max(*post, key=None):
#     if len(post) == 0:
#         raise TypeError('chybajuci parameter')
#
#     def hodnotenie(x):
#         return key(x) if key is not None else x
#
#     if len(post) == 1:
#         jediný = post[0]
#
#         try:
#             it = iter(jediný)
#         except TypeError:
#             raise TypeError('chybajuci parameter')
#
#         try:
#             prv = next(it)
#         except StopIteration:
#             raise TypeError('chybajuci parameter')
#
#         maximum = prv
#         max_hodnota = hodnotenie(prv)
#
#         for x in it:
#             h = hodnotenie(x)
#             if h > max_hodnota:
#                 maximum = x
#                 max_hodnota = h
#
#         return maximum
#
#     maximum = post[0]
#     max_hodnota = hodnotenie(post[0])
#
#     for x in post[1:]:
#         h = hodnotenie(x)
#         if h > max_hodnota:
#             maximum = x
#             max_hodnota = h
#
#     return maximum
#
# #3
# def najdlhsi(*retazec):
#     return max(*retazec, key=len)
#
#
#
# #4
# def aplikuj(*funkcie_a_hodnota):
#     if len(funkcie_a_hodnota) < 2:
#         raise TypeError("chybajuci parameter")
#
#     *funkcie, hodnota = funkcie_a_hodnota
#
#     vysl = hodnota
#     for f in funkcie:
#         vysl = f(vysl)
#
#     return vysl

#5
# def map2(fun, param1, param2):
#     vysl = []
#     it1 = iter(param1)
#     it2 = iter(param2)
#
#     while True:
#         try:
#             x = next(it1)
#             y = next(it2)
#         except StopIteration:
#             break
#         vysl.append(fun(x, y))
#
#     return vysl
#
# def f(x, y):
#     return x * y

#6
def test(m1, m2):
    it1 = iter(m1)
    while True:
        try:
            i = next(it1)
        except StopIteration:
            break

        it2 = iter(m2)
        while True:
            try:
                j = next(it2)
            except StopIteration:
                break

            print(i, j, i + j)

#7
def grange(start, stop, krok=1):
    x = start
    while x < stop:
        yield x
        x += krok

#8
def zdvoj(gen):
    it = iter(gen)
    while True:
        try:
            x = next(it)
        except StopIteration:
            return
        yield x
        yield x