# Desafio Python: Caixa Eletrônico


#Banco de Dados dos usuários = CPF, senha e saldo:
#Poderá ser convertido em um arquivo criptografado SQL.
user_db = {             
          "12345678900" : {"senha": "102030", "saldo": 3000.00, "historico": []}, 
          "98765432100" : {"senha": "302010", "saldo": 1500.00, "historico": []}, 
          "10203040500" : {"senha": "405060", "saldo": 900.00, "historico": []}
          }

# Configurações:

notas = (100, 50, 20, 10)

def limpar_tela():
    #Limpar tela do terminal
   return print("\n" * 50)

def mostrar_menu_principal():
    #Menu de entrada
    print("=" * 40)
    print("1 - Acessar a conta")
    print("2 - Sair")
    print("=" * 40)    

def autenticacao_usuario():
    #Autenticação de usuário, verifica CPF e Senha.
    tentativas_senha = 3

    print("=" * 40)
    print("ACESSO A CONTA")
    print("=" * 40)

    inpCPF = input("Digite seu CPF: ")
    
    if inpCPF in user_db:
        while tentativas_senha > 0:
            inpSenha = input(f"Você possui {tentativas_senha} tentativa(s) restante(s). Digite sua senha: ")
            
            if inpSenha == user_db[inpCPF]["senha"]:
                print("\nUsuário logado com sucesso.")
                return inpCPF
                
            else:
                tentativas_senha -= 1
                print("Senha incorreta.")
        else:
            print("Número máximo de tentativas excedidas, usuário bloqueado temporariamente.")
            return None
    else:
        print("CPF não encontrado.")
        return None

def menu_conta(inpCPF):
    #Menu da conta, exibido após o login.
    print("=" *40)
    print("MENU PRINCIPAL")
    print("=" *40)
    print(f"Logado com o CPF {inpCPF}")
    print("1 - Saque")
    print("2 - Ver Saldo")
    print("3 - Ver Extrato")
    print("4 - Sair da Conta")
    print("=" *40)


def fazer_saque(inpCPF):
    #Menu de Saque (1)
    try:
        valor = int(input("\nDigite o valor que deseja retirar (ou 0 para cancelar): "))
        
        if valor == 0:
            print("Operação cancelada.")
            input("pressione Enter para voltar")
            return
        
        if valor > 2000:
            print("Erro: Saque máximo de R$ 2.000")
            input("pressione Enter para voltar")
            return
            
        if valor % 10 != 0:
            print("Erro: O valor precisa ser múltiplo de 10")
            input("pressione Enter para voltar")
            return
        
        if valor > user_db[inpCPF]["saldo"]:
            print("Saldo insuficiente.")
            input("pressione Enter para voltar")
            return

        # Cálculo das notas
        notas_impressas = {}
        valor_restante = valor
        
        for nota in notas:
            if valor_restante >= nota:
                qtd_notas = valor_restante // nota
                notas_impressas[nota] = qtd_notas
                valor_restante = valor_restante % nota
        
        print("\nVocê receberá:")
        for nota, quantidade in sorted(notas_impressas.items(), reverse=True):
            print(f"- {quantidade} nota(s) de R${nota}")
        
        # Atualização do saldo
        user_db[inpCPF]["saldo"] -= valor
        print("\n Seu novo saldo é de : {}".format(user_db[inpCPF]["saldo"]))

        #Atualização de extrato
        user_db[inpCPF]["historico"].append(f"- Saque: R$ {valor}")
        
        input("\n Pressione Enter para retornar ao menu principal: ")

    except ValueError:
        print("Erro: Digite apenas números inteiros.")

def ver_saldo(inpCPF):
    #Menu de Saldo (2)
    
    saldo = user_db[inpCPF]["saldo"]
    print("=" * 40)
    print("MENU DE SALDO")
    print("Seu saldo atual é de R$ {}".format(saldo))

    input("\n Pressione Enter para retornar ao menu principal: ")

def ver_extrato(inpCPF):
    #Menu de Extrato da Conta (3)
    print("=" * 40)
    print("EXTRATO DA CONTA")
    print(user_db[inpCPF]["historico"])
    
    input("\n Pressione Enter para retornar ao menu principal: ")
    
def main():
    #Função principal do programa 
    while True:
        limpar_tela()
        mostrar_menu_principal()
        
        try:

           opcao = int(input("\nDigite o numero desejado: "))

        except:
            print("Por favor, digite um número válido.")
            input("\nPressione Enter...")
            continue

        if opcao == 1:
            inpCPF = autenticacao_usuario()

                        
            if inpCPF:
                while True:                
                    menu_conta(inpCPF)
                    opcao = input("Digite o numero desejado: ")
                    if opcao == "1":
                        fazer_saque(inpCPF)   
                    elif opcao == "2":
                        ver_saldo(inpCPF)
                    elif opcao == "3":
                        ver_extrato(inpCPF)                        
                    elif opcao == "4":
                        break   
        elif opcao == 2:
            print("Obrigado por usar nossos serviços")
            break

        else:
            print("opção incorreta.")
            input("Pressione Enter.")
    
        

if __name__ == "__main__":
    main()
    #Executa o programa.
