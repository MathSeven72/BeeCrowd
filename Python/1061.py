def segundos():
    # trabalhar sobre os segundos
    i =  input()

def minutos():
    # trabalhar sobre os minutos
    i = input()

def horas():
    # trabalhar sobre as horas
    i = input()

def dias():
    # trabalhar sobre os dias
    i = input()

def main():
    dia1 = (input().split())
    diaI = int(dia1[1])

    hI = (input().split())

    hI.remove(':')
    hI.remove(':')

    dia2 = (input().split())
    diaF = int(dia2[1])

    hF = (input().split())

    hF.remove(':')
    hF.remove(':')

    print(diaI,'\n',diaF,'\n',hI,'\n',hF)


main()
