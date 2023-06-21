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
    dia_inicio = int(input("Dia "))


    hora_inicio = (input().split())
    hora_do_inicio = int(hora_inicio[0])
    minuto_do_inicio = int(hora_inicio[2])
    segundo_do_inicio = int(hora_inicio[4])



    dia_fim = int(input("Dia "))


    hora_fim = (input().split())
    hora_do_fim = int(hora_fim[0])
    minuto_do_fim = int(hora_fim[2])
    segundo_do_fim = int(hora_fim[4])



    print("{}:{}:{}, Dia {}".format(hora_do_inicio, minuto_do_inicio,
                                    segundo_do_inicio, dia_inicio))
    print("{}:{}:{}, Dia {}".format(hora_do_fim, minuto_do_fim,
                                    segundo_do_fim, dia_fim))



main()
