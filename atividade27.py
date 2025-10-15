# Em um sistema de vendas, o cliente deve receber 10% de desconto se for cadastrado como “VIP”. 
# Caso contrário, se o valor da compra for maior que R$ 500, receba 5% de desconto. 
# Em outros casos, não há desconto.

# Em um sistema de vendas, o cliente deve receber 10% de desconto se for cadastrado como “VIP”.
# Caso contrário, se o valor da compra for maior que R$ 500, receba 5% de desconto.
# Em outros casos, não há desconto.

nomes = ["Cauã, Bryan, Dudu, Sávio"]
vendas = int(input("Digite o valor da compra: "))
desconto5 = vendas * 0.05
desconto10 = vendas * 0.10
preçonovo1 = vendas - desconto5
preçonovo2 = vendas - desconto10


print(f"R${vendas}.")
nome = input("Digite seu nome: ")

if vendas > 500:
    print("Por a conta ser acima de R$500, receberá um desconto de 5%")
    print(f"R${vendas}.")


if nome in nomes:
    print("Por você ser cliente VIP, receberá um desconto de 10%")
    print(f"R%{preçonovo2}.")

else:
    print("Sem descontos aplicados")
    print(f"R${vendas}.")