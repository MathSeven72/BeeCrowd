def segundos_decorridos(seg_inicio, seg_fim, segundos, minutos):
    # trabalhar sobre os segundos
    if seg_inicio < seg_fim:
        segundos = abs(seg_inicio - seg_fim)
    if seg_inicio > seg_fim:
        minutos -= 1
        segundos = (60 - seg_inicio) + seg_inicio
    if seg_inicio == seg_fim:
        minutos = 0
    return minutos, segundos


def minutos_decorridos(min_inicio, min_fim, horas, minutos):
    if min_inicio < min_fim:
        minutos = abs(min_inicio - min_fim)
    if min_inicio > min_fim:
        horas -= 1
        minutos = (60-min_inicio)+min_fim
    return horas, minutos


def horas_decorridas(H_inicio, H_fim, min_inicio, min_fim, minutos, horas):
    if H_inicio < H_fim:
        horas = abs(H_inicio - H_fim)
    if min_inicio > min_fim:
        horas -= 1
        minutos = (60-min_inicio)+min_fim
    return


def Tempo_decorrido(H_inicio, min_inicio, seg_inicio,
                    H_fim, min_fim, seg_fim,
                    D_inicio, D_fim):
    # trabalhar sobre o tempo decorrido
    dias = 0
    horas = 0
    minutos = 0
    segundos = 0

    if D_inicio < D_fim:
        dias = abs(D_inicio - D_fim)

        if H_inicio < H_fim:
            horas = abs(H_inicio - H_fim)

            if min_inicio < min_fim:
                minutos = abs(min_inicio - min_fim)
                if seg_inicio < seg_fim:
                    segundos = abs(seg_inicio - seg_fim)
                if seg_inicio > seg_fim:
                    minutos -= 1
                    segundos = (60 - seg_inicio) + seg_inicio
                if seg_inicio == seg_fim:
                    minutos = 0

            if min_inicio > min_fim:
                horas -= 1
                minutos = (60-min_inicio)+min_fim
                if seg_inicio < seg_fim:
                    segundos = abs(seg_inicio - seg_fim)
                if seg_inicio > seg_fim:
                    minutos -= 1
                    segundos = (60 - seg_inicio) + seg_inicio
                if seg_inicio == seg_fim:
                    minutos = 0

            if min_fim == min_inicio:
                if seg_inicio < seg_fim:
                    segundos = abs(seg_inicio - seg_fim)
                if seg_inicio > seg_fim:
                    minutos -= 1
                    segundos = (60 - seg_inicio) + seg_inicio
                if seg_inicio == seg_fim:
                    minutos = 0

        if H_inicio > H_fim:
            horas = (H_fim+24)-H_inicio
            if min_inicio < min_fim:
                minutos = abs(min_inicio-min_fim)
                if seg_inicio < seg_fim:
                    segundos = abs(seg_inicio - seg_fim)
                if seg_inicio > seg_fim:
                    minutos -= 1
                    segundos = (60 - seg_inicio) + seg_inicio
                if seg_inicio == seg_fim:
                    minutos = 0
            if min_inicio > min_fim:
                horas -= 1
                minutos = (60-min_inicio)+min_fim
                if seg_inicio < seg_fim:
                    segundos = abs(seg_inicio - seg_fim)
                if seg_inicio > seg_fim:
                    minutos -= 1
                    segundos = (60 - seg_inicio) + seg_inicio
                if seg_inicio == seg_fim:
                    minutos = 0
            if min_inicio == min_fim:
                minutos = 0
                if seg_inicio < seg_fim:
                    segundos = abs(seg_inicio - seg_fim)
                if seg_inicio > seg_fim:
                    minutos -= 1
                    segundos = (60 - seg_inicio) + seg_inicio
                if seg_inicio == seg_fim:
                    minutos = 0

        if H_inicio == H_fim:
            if min_inicio < min_fim:
                minutos = abs(min_inicio - min_fim)
                horas = 0
            if min_inicio > min_fim:
                horas = 23
                minutos = (60-min_inicio)+min_fim
            if min_inicio == min_fim:
                horas = 24
                minutos = 0

    print("""{} dia(s)\n
             {} hora(s)\n
    
             {} minuto(s)\n
             {} segundo(s)"""
          .format(dias, horas, minutos, segundos))


def main():
    dia_inicio = map(int, input().split("Dia"))

    hora_do_inicio, minuto_do_inicio, segundo_do_inicio = map(
        int, input().split(":"))

    dia_fim = map(int, input("Dia"))

    hora_do_fim, minuto_do_fim, segundo_do_fim = map(
        int, input().split(":"))

    Tempo_decorrido(hora_do_inicio, minuto_do_inicio, segundo_do_inicio,
                    hora_do_fim, minuto_do_fim, segundo_do_fim,
                    dia_inicio, dia_fim)


main()
