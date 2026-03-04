nota1 = float(input("Digite a nota 1: "))
nota2 = float(input("Digite a nota 2: "))

media_aluno = (nota1 + nota2) / 2

if media_aluno >= 7:
    print(f"O aluno está aprovado, pois sua média é {media_aluno:.2f}")
elif media_aluno >= 5 and media_aluno < 7:
    print(f"O aluno encaminhado para o Conselho, pois sua média é {media_aluno:.2f}")
else:
    print(f"O aluno está reprovado, pois sua média é {media_aluno:.2f}")