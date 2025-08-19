nota1 = float(input('Coloque sua primeira nota: '))
nota2 = float(input('Coloque sua segunda nota: '))
nota3 = float(input('Coloque sua terceira nota: '))

media = (nota1+nota2+nota3)/3

if media >= 7:
    print(f'Sua média: {media:.1f} APROVADO')
elif media >= 3:
    print(f'Sua média: {media:.1f} RECUPERAÇÃO')
elif media < 3:
    print(f'Sua média: {media:.1f} REPROVADO')