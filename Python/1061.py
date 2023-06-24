def Segundos_decorridos(seg_inicio, seg_fim, horas, segundos, minutos, dias):
    # trabalhar sobre os segundos
    if seg_inicio < seg_fim:
        segundos = abs(seg_inicio - seg_fim)
    elif seg_inicio > seg_fim:
        segundos = (60 - seg_inicio) + seg_fim
        if minutos == 0 and horas == 0:
            minutos = 59
            horas = 23
            dias -= 1
        else:
            minutos -= 1
    elif seg_inicio == seg_fim:
        segundos = 0
    return dias, horas, minutos, segundos


def Minutos_decorridos(min_inicio, min_fim, seg_inicio, seg_fim,
                       dias, horas, minutos, segundos):

    if min_inicio < min_fim:
        minutos = abs(min_inicio - min_fim)
        dias, horas, minutos, segundos = Segundos_decorridos(seg_inicio,
                                                             seg_fim,
                                                             horas, segundos,
                                                             minutos, dias)
    elif min_inicio > min_fim:
        minutos = (60 - min_inicio) + min_fim
        if horas == 0:
            horas = 23
            dias -= 1
            dias, horas, minutos, segundos = Segundos_decorridos(seg_inicio,
                                                                 seg_fim,
                                                                 horas,
                                                                 segundos,
                                                                 minutos, dias)
        else:
            horas -= 1
            dias, horas, minutos, segundos = Segundos_decorridos(seg_inicio,
                                                                 seg_fim,
                                                                 horas,
                                                                 segundos,
                                                                 minutos, dias)
    elif min_inicio == min_fim:
        minutos = 0
        dias, horas, minutos, segundos = Segundos_decorridos(seg_inicio,
                                                             seg_fim,
                                                             horas, segundos,
                                                             minutos, dias)

    return dias, horas, minutos, segundos


def Horas_decorridas(H_inicio, H_fim, min_inicio, min_fim,
                     seg_inicio, seg_fim, dias, horas, minutos, segundos):
    if H_inicio < H_fim:
        horas = abs(H_inicio - H_fim)
        dias, horas, minutos, segundos = Minutos_decorridos(min_inicio,
                                                            min_fim,
                                                            seg_inicio,
                                                            seg_fim,
                                                            dias, horas,
                                                            minutos, segundos)
    elif H_inicio > H_fim:
        horas = (24 + H_fim) - H_inicio
        dias -= 1
        dias, horas, minutos, segundos = Minutos_decorridos(min_inicio,
                                                            min_fim,
                                                            seg_inicio,
                                                            seg_fim,
                                                            dias, horas,
                                                            minutos, segundos)
    elif H_inicio == H_fim:
        horas = 0
        dias, horas, minutos, segundos = Minutos_decorridos(min_inicio,
                                                            min_fim,
                                                            seg_inicio,
                                                            seg_fim,
                                                            dias, horas,
                                                            minutos, segundos)
    return dias, horas, minutos, segundos


def Dias_decorridos(H_inicio, min_inicio, seg_inicio,
                    H_fim, min_fim, seg_fim,
                    D_inicio, D_fim):
    # trabalhar sobre o tempo decorrido
    dias = 0
    horas = 0
    minutos = 0
    segundos = 0

    if D_inicio < D_fim:
        dias = abs(D_inicio - D_fim)
        dias, horas, minutos, segundos = Horas_decorridas(H_inicio, H_fim,
                                                          min_inicio, min_fim,
                                                          seg_inicio, seg_fim,
                                                          dias, horas, minutos,
                                                          segundos)
    elif D_inicio > D_fim:
        dias = abs(D_inicio - D_fim)
        dias, horas, minutos, segundos = Horas_decorridas(H_inicio, H_fim,
                                                          min_inicio, min_fim,
                                                          seg_inicio, seg_fim,
                                                          dias, horas, minutos,
                                                          segundos)
    elif D_inicio == D_fim:
        dias = 0
        dias, horas, minutos, segundos = Horas_decorridas(H_inicio, H_fim,
                                                          min_inicio, min_fim,
                                                          seg_inicio, seg_fim,
                                                          dias, horas, minutos,
                                                          segundos)

    print("""{} dia(s)\n{} hora(s)\n{} minuto(s)\n{} segundo(s)"""
          .format(dias, horas, minutos, segundos))


def main():
    dia = input().split()
    dia_inicio = int(dia[1])

    hora_do_inicio, minuto_do_inicio, segundo_do_inicio = map(
        int, input().split(":"))

    dia = input().split()
    dia_fim = int(dia[1])

    hora_do_fim, minuto_do_fim, segundo_do_fim = map(
        int, input().split(":"))

    Dias_decorridos(hora_do_inicio, minuto_do_inicio, segundo_do_inicio,
                    hora_do_fim, minuto_do_fim, segundo_do_fim,
                    dia_inicio, dia_fim)


main()
