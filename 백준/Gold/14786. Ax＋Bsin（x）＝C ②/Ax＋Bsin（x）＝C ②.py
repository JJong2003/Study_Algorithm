from math import sin

A, B, C = map(float, input().split())

le, ri = 0, 10e10
while le + 10e-12 < ri:
    x = (le+ri)/2
    exp = (A*x + B*sin(x) - C)
    if exp < 0:
        le = x
    elif exp > 0:
        ri = x
    else:
        break
print(x)