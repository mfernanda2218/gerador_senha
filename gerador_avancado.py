import string
import secrets
import math

def avaliar_forca(senha, alfabeto):
    """
    Calcula a entropia de uma senha e retorna seu nível de força.
    """
    if not senha:
        return "N/A", 0
        
    tamanho_alfabeto = len(alfabeto)
    tamanho_senha = len(senha)
    
    # Fórmula da Entropia: E = L * log2(N)
    # Onde L é o tamanho da senha e N é o número de caracteres possíveis.
    entropia = tamanho_senha * math.log2(tamanho_alfabeto)
    
    entropia_arredondada = round(entropia, 2)
    
    if entropia < 40:
        nivel = "Muito Fraca"
    elif entropia < 60:
        nivel = "Fraca"
    elif entropia < 80:
        nivel = "Média"
    elif entropia < 120:
        nivel = "Forte"
    else:
        nivel = "Muito Forte"
        
    return f"{nivel} ({entropia_arredondada} bits de entropia)", entropia

def gerar_senha(tamanho, usar_maiusculas, usar_minusculas, usar_numeros, usar_simbolos):
    """
    Gera uma senha com base nos parâmetros fornecidos e retorna a senha e o alfabeto usado.
    """
    alfabeto = ''
    if usar_maiusculas:
        alfabeto += string.ascii_uppercase
    if usar_minusculas:
        alfabeto += string.ascii_lowercase
    if usar_numeros:
        alfabeto += string.digits
    if usar_simbolos:
        # Usamos um conjunto menor de símbolos para evitar problemas de compatibilidade
        simbolos_comuns = "!@#$%^&*()-_=+"
        alfabeto += simbolos_comuns

    if not alfabeto:
        return None, None

    senha = ''.join(secrets.choice(alfabeto) for _ in range(tamanho))
    
    return senha, alfabeto

def modo_senha_segura():
    """Opção 1: Gera uma senha segura com configurações recomendadas."""
    print("\n--- Gerando Senha Segura (Recomendado) ---")
    # Configurações fortes por padrão
    tamanho = 18
    senha, alfabeto = gerar_senha(tamanho, True, True, True, True)
    
    if senha:
        nivel_forca, _ = avaliar_forca(senha, alfabeto)
        print(f"\nSenha gerada: {senha}")
        print(f"Nível de segurança: {nivel_forca}")
        print("="*40)

def modo_montar_senha():
    """Opção 2: Permite ao usuário customizar e avaliar a senha."""
    print("\n--- Montar Minha Senha Aleatória ---")
    
    # Pergunta o tamanho da senha
    while True:
        try:
            tamanho = int(input("Digite o tamanho desejado para a senha (ex: 12): "))
            if tamanho <= 0:
                print("Por favor, digite um número positivo.")
                continue
            break
        except ValueError:
            print("Entrada inválida. Por favor, digite um número.")

    # Pergunta sobre os tipos de caracteres
    maiusculas = input("Incluir letras maiúsculas? (s/n): ").lower() == 's'
    minusculas = input("Incluir letras minúsculas? (s/n): ").lower() == 's'
    numeros = input("Incluir números? (s/n): ").lower() == 's'
    simbolos = input("Incluir símbolos? (s/n): ").lower() == 's'

    senha, alfabeto = gerar_senha(tamanho, maiusculas, minusculas, numeros, simbolos)

    if senha:
        nivel_forca, _ = avaliar_forca(senha, alfabeto)
        print("\n" + "="*40)
        print(f"Sua senha personalizada é: {senha}")
        print(f"Nível de segurança: {nivel_forca}")
        print("="*40)
    else:
        print("\nErro: Você deve selecionar pelo menos um tipo de caractere para gerar a senha.")


def main():
    """Função principal que executa o menu do programa."""
    while True:
        print("\n======= GERADOR DE SENHAS ========")
        print("1. Gerar Senha Segura (Recomendado)")
        print("2. Montar Minha Senha Aleatória")
        print("3. Sair")
        
        escolha = input("Escolha uma opção (1, 2 ou 3): ")
        
        if escolha == '1':
            modo_senha_segura()
        elif escolha == '2':
            modo_montar_senha()
        elif escolha == '3':
            print("Obrigado por usar o gerador. Até logo!")
            break
        else:
            print("Opção inválida. Por favor, tente novamente.")

if __name__ == "__main__":
    main()