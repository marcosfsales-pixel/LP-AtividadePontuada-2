# ================================
# SISTEMA DE AGENDAMENTO - VIDA PLENA
# ================================

# Vetores (listas)
codigos = [1, 2, 3, 4, 5, 6, 7]
nomes = [
    "Hemograma Completo",
    "Raio-X",
    "Ultrassonografia",
    "Eletrocardiograma",
    "Tomografia",
    "Ressonância Magnética",
    "Exame de Glicose"
]
precos = [50.0, 80.0, 120.0, 70.0, 200.0, 350.0, 40.0]

# Variáveis
exames_escolhidos = []
subtotal = 0.0

# ================================
# EXIBIR EXAMES
# ================================
print("\n=== SISTEMA DE AGENDAMENTO - VIDA PLENA ===\n")

for i in range(len(codigos)):
    print(f"{codigos[i]} - {nomes[i]} | R$ {precos[i]:.2f}")

# ================================
# ESCOLHA DOS EXAMES
# ================================
while True:
    try:
        codigo = int(input("\nDigite o código do exame (0 para finalizar): "))
    except ValueError:
        print("❌ Digite apenas números!")
        continue

    if codigo == 0:
        break

    if codigo in codigos:
        indice = codigos.index(codigo)
        exames_escolhidos.append(nomes[indice])
        subtotal += precos[indice]

        print(f"✔ {nomes[indice]} adicionado!")
    else:
        print("❌ Código inválido! Tente novamente.")

# ================================
# PAGAMENTO
# ================================
print("\n=== FORMA DE PAGAMENTO ===")
print("1 - Convênio (15% desconto)")
print("2 - Particular")
print("3 - Cartão de crédito (8% acréscimo)")

try:
    pagamento = int(input("Escolha: "))
except ValueError:
    pagamento = 2

desconto_ou_acrescimo = 0.0

if pagamento == 1:
    forma = "Convênio"
    desconto_ou_acrescimo = subtotal * 0.15
    total = subtotal - desconto_ou_acrescimo

elif pagamento == 2:
    forma = "Particular"
    total = subtotal

elif pagamento == 3:
    forma = "Cartão de crédito"
    desconto_ou_acrescimo = subtotal * 0.08
    total = subtotal + desconto_ou_acrescimo

else:
    print("⚠ Opção inválida! Considerando PARTICULAR.")
    forma = "Particular"
    total = subtotal

# ================================
# RESULTADO FINAL
# ================================
print("\n=== RESUMO DO AGENDAMENTO ===")

if exames_escolhidos:
    for exame in exames_escolhidos:
        print(f"- {exame}")
else:
    print("Nenhum exame selecionado.")

print(f"\nSubtotal: R$ {subtotal:.2f}")
print(f"Forma de pagamento: {forma}")

if pagamento == 1:
    print(f"Desconto: R$ {desconto_ou_acrescimo:.2f}")
elif pagamento == 3:
    print(f"Acréscimo: R$ {desconto_ou_acrescimo:.2f}")

print(f"Total a pagar: R$ {total:.2f}")