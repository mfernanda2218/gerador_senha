# Gerador de Senhas Seguras

Um script Python de linha de comando para gerar senhas aleatórias e seguras, com opções de personalização e análise de força baseada em entropia. Esta ferramenta foi projetada para ser simples, interativa e educativa, ajudando os usuários a entenderem o que constitui uma senha forte.

## ✨ Funcionalidades Principais
Geração Rápida e Segura: Crie uma senha extremamente forte com apenas um comando, usando configurações recomendadas pela indústria.

1. Criação de Senhas Personalizadas: Tenha controle total sobre a senha gerada, escolhendo:

* Comprimento exato.
* Inclusão de letras maiúsculas (A-Z).
* Inclusão de letras minúsculas (a-z).
* Inclusão de números (0-9).
* Inclusão de símbolos comuns (!@#$%^&*()-_=+).

2. Análise de Força da Senha: Após criar uma senha personalizada, o sistema calcula sua entropia e a classifica em níveis claros (Muito Fraca, Fraca, Média, Forte, Muito Forte), educando o usuário sobre a segurança de suas escolhas.

3. Interface de Linha de Comando Interativa: Um menu simples e intuitivo guia o usuário através das opções.

### 🛠️ Tecnologias Utilizadas
Python 3: Linguagem principal do projeto.

Módulos Padrão do Python:

string: Para obter rapidamente conjuntos de caracteres (letras, números).

secrets: Para geração de números aleatórios criptograficamente seguros. Essencial para a segurança das senhas.

math: Utilizado para o cálculo do logaritmo na fórmula de entropia.

Não é necessária a instalação de nenhuma biblioteca externa.


### 🔬 Estrutura do Código
O código é organizado em funções modulares para clareza e reutilização.

main(): Controla o fluxo principal do programa. É responsável por exibir o menu principal em loop e chamar as outras funções com base na escolha do usuário.

modo_senha_segura(): Ativada pela Opção 1. Gera uma senha forte com configurações padrão (18 caracteres, todos os tipos de caracteres) e exibe o resultado.

modo_montar_senha(): Ativada pela Opção 2. Guia o usuário através de uma série de perguntas para coletar suas preferências (tamanho, tipos de caracteres) e, em seguida, gera e avalia a senha.

gerar_senha(...): O núcleo da geração. Recebe os parâmetros de configuração (tamanho, etc.), constrói o conjunto de caracteres possíveis (alfabeto) e usa o módulo secrets para criar a senha de forma segura. Retorna a senha e o alfabeto utilizado.

avaliar_forca(...): A função de análise de segurança. Recebe a senha e o alfabeto, calcula sua entropia em bits e retorna uma classificação de força textual e o valor numérico.

### 🔐 Conceitos de Segurança Aplicados
A segurança é o pilar deste projeto, garantida por dois conceitos principais:

Aleatoriedade Criptográfica (Módulo secrets)
Em vez do módulo random, que é suficiente para simulações e jogos, utilizamos o secrets. Este módulo é projetado especificamente para gerar números aleatórios que são imprevisíveis o suficiente para aplicações de segurança, como a criação de senhas, tokens e chaves criptográficas. Isso protege contra ataques que tentam prever a sequência de números aleatórios de um gerador.

Análise de Força por Entropia
A força de uma senha é medida objetivamente através da entropia, calculada com a fórmula E=L
times
log_2(N), onde:

L é o comprimento (tamanho) da senha.

N é o número de caracteres únicos possíveis (o tamanho do alfabeto).

A entropia, medida em bits, representa o número de tentativas que um invasor precisaria, na pior das hipóteses, para adivinhar a senha por força bruta. O programa classifica a senha com base em padrões de mercado:

< 60 bits: Considerado fraco ou inseguro contra ataques modernos.

60-80 bits: Razoável, mas pode se tornar vulnerável no futuro.

80-120 bits: Forte e seguro para a maioria das aplicações pessoais.

> 120 bits: Extremamente forte, considerado inquebrável por força bruta com a tecnologia atual.