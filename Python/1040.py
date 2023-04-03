n1, n2, n3, n4 = input().split()
n1 = float(n1)
n2 = float(n2)
n3 = float(n3)
n4 = float(n4)

media = (n1 * 2 + n2 * 3 + n3 * 4 + n4*1)/10.0
print('Media: {:.1f}'.format(media))

if media > 6.9:
    print('Aluno aprovado.')
elif media < 5.0:
    print('Aluno reprovado.')
elif 5 <= media <= 6.9:
    print('Aluno em exame.')
    exame = input()
    exame = float(exame)
    print("Nota do exame:", exame)
    newMedia = (media + exame)/2.0
    if newMedia > 5.0:
        print('Aluno aprovado.')
    elif newMedia < 5.0:
        print('Aluno reprovado.')
    print('Media final: {:.1f}'.format(newMedia))
