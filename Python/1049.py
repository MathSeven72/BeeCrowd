x = input()
y = input()
z = input()

if x == 'vertebrado' and y == 'ave' and z == 'carnivoro':
    print('aguia')
elif x == 'vertebrado' and y == 'ave' and z == 'onivoro':
    print('pomba')
elif x == 'vertebrado' and y == 'mamifero' and z == 'onivoro':
    print('homem')
elif x == 'vertebrado' and y == 'mamifero' and z == 'herbivoro':
    print('vaca')
elif x == 'invertebrado' and y == 'inseto' and z == 'hematofago':
    print('pulga')
elif x == 'invertebrado' and y == 'inseto' and z == 'herbivoro':
    print('lagarta')
elif x == 'invertebrado' and y == 'anelideo' and z == 'hematofago':
    print('sanguessuga')
elif x == 'invertebrado' and y == 'anelideo' and z == 'onivoro':
    print('minhoca')


def animal():

    a = input()
    b = input()
    c = input()

    if a == 'vertebrado':
        if b == 'ave':
            if c == 'carnivoro':
                print('aguia')
            elif c == 'onivoro':
                print('pombo')
        elif b == 'mamifero':
            if c == 'onivoro':
                print('homem')
            elif c == 'herbivoro':
                print('vaca')
    elif a == 'invertebrado':
        if b == 'inseto':
            if c == 'hematofago':
                print('pulga')
            elif c == 'herbivoro':
                print('lagarta')
        elif b == 'analideo':
            if c == 'hematofago':
                print('sanguessuga')
            elif c == 'onivoro':
                print('minhoca')
