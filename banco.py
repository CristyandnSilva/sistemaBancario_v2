# Sistema Bancário v2 - Modularizado

usuarios = []
contas = []

AGENCIA_PADRAO = "0001"

def deposito(saldo, valor, extrato, /):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print("Depósito realizado com sucesso!")
    else:
        print("Valor inválido para depósito!")
    return saldo, extrato

def saque(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    if valor <= 0:
        print("Valor inválido para saque!")
    elif valor > saldo:
        print("Saldo insuficiente!")
    elif valor > limite:
        print("Valor excede limite por saque!")
    elif numero_saques >= limite_saques:
        print("Número máximo de saques atingido!")
    else:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print("Saque realizado com sucesso!")
    return saldo, extrato, numero_saques

def mostrar_extrato(saldo, /, *, extrato):
    print("\n========== EXTRATO ==========")
    if not extrato:
        print("Não foram realizadas movimentações.")
    else:
        print(extrato, end="")
    print(f"Saldo: R$ {saldo:.2f}")
    print("=============================")


def criar_usuario(nome, data_nascimento, cpf, endereco):
    cpf_numeros = "".join(filter(str.isdigit, cpf))
    
    for usuario in usuarios:
        if usuario["cpf"] == cpf_numeros:
            print("Erro: Usuário com este CPF já cadastrado.")
            return None
    usuario = {
        "nome": nome,
        "data_nascimento": data_nascimento,
        "cpf": cpf_numeros,
        "endereco": endereco
    }
    usuarios.append(usuario)
    print("Usuário criado com sucesso!")
    return usuario


def criar_conta(usuario):
    numero_conta = len(contas) + 1
    conta = {
        "agencia": AGENCIA_PADRAO,
        "numero_conta": numero_conta,
        "usuario": usuario
    }
    contas.append(conta)
    print(f"Conta {numero_conta} criada com sucesso para {usuario['nome']}!")
    return conta

def listar_contas():
    if not contas:
        print("Nenhuma conta cadastrada.")
        return
    for conta in contas:
        print(f"Agência: {conta['agencia']} | Conta: {conta['numero_conta']} | Titular: {conta['usuario']['nome']}")


u1 = criar_usuario("Ana Silva", "01/01/1990", "123.456.789-00", "Rua A, 123 - Centro - Cidade/UF")
u2 = criar_usuario("Carlos Souza", "15/05/1985", "987.654.321-11", "Rua B, 456 - Bairro - Cidade/UF")

c1 = criar_conta(u1)
c2 = criar_conta(u2)

saldo = 0
extrato = ""
numero_saques = 0
limite = 500
limite_saques = 3

saldo, extrato = deposito(saldo, 1000, extrato)

saldo, extrato, numero_saques = saque(
    saldo=saldo, valor=200, extrato=extrato, limite=limite, numero_saques=numero_saques, limite_saques=limite_saques
)

mostrar_extrato(saldo, extrato=extrato)

listar_contas()
