# yl2
# Kirjuta programm, mis küsib kasutajalt
# raadiuse ja arvutab ringi pindala ja ümbermõõdu. (math.pi)

import math

r = int(input('Sisesta raadius: '))

p = 2 * 3.14 * r

s = 3.14 * r ** 2 

print('Umbermoot on: ', round(p, 3))

print('Pindala', round(s,3))