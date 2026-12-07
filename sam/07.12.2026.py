from itertools import product
k = 0
alph = sorted('ЦВЕТОК')

for pos, val in enumerate(product(alph, repeat=6), start=1):
    val = ''.join(val)
    if pos % 2 != 0:
        if val.count('Ц') == 1 and val.count('Т') == 2:
            if val.count('В') == 0 and val.count('Е') == 0 and val.count('К') == 0:
                k += 1
print(k)