print("Bem-vindo(a) ao sistema acadêmico de notas")
while True:
    n1 = float(input("Digite a primeira nota: "))
    if 0 <= n1 <= 10:
        break
    print("As notas devem variar de 0 a 10, confira a nota e tente novamente.")
while True:
    n2 = float(input("Digite a segunda nota: "))
    if 0 <= n2 <= 10:
        break
    print("As notas devem variar de 0 a 10, confira a nota e tente novamente.")
M =(n1 + n2) / 2
print("Agora iremos calcular a frequência do aluno")
while True:
    aulas= float(input("Quantas aulas você teve durante o semestre?"))
    presenca = float(input("Em quantas o aluno esteve presente?"))
    if aulas > 0 and 0 <= presenca and presenca<=aulas:
        break
    print("Verifique novamente a quantidade de aulas e as presenças do aluno.")
frequencia= (presenca/aulas)*100
print("O aluno teve frequência de",frequencia, "% e média de ",M)
if M>=7 and frequencia>=75:
    print("O aluno foi aprovado.")
elif 5<=M<7 and frequencia>=75:
    print("O aluno ficou de recuperação.")
elif M<5 or frequencia<75:
    print("O aluno foi reprovado.")