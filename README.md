#SISTEMA DE GERENCIAMENTO DE LIVROS.

SOBRE O PROJETO:

- Este projeto consiste no desenvolvimento de um sistema para gerenciamento de livros para o Sebo Encontro do Rios.

- O sistema permite que o usuário organize o acervo de forma simples, podendo cadastrar, buscar, editar, realizar vendas, excluir livros e gerar relatórios.

- O sistema está sendo desenvolvido como atividade acadêmica do curso de Engenharia de Software, com o objetivo de colocar em prática os conhecimentos de programação em Python, manipulação de arquivos, validação de dados, persistência em JSON e trabalho em equipe.

FUNCIONALIDADES:

- Cadastro de livros.
- Listagem dos livros cadastrados no acervo.
- Busca de livros pelo código ou pelo título.
- Edição das informações dos livros.
- Exclusão de livros do acervo.
- Realização de vendas e atualização do estoque.
- Aplicação de desconto de 20% na venda de livros em estado 'Regular'  
- Geração de relatórios.
- Armazenamento e recuperação dos dados em arquivos JSON.


TECNOLOGIAS UTILIZADAS:

- Python
- JSON
- Git e GitHub
- Visual Studio Code
- Tkinter*

ESTRUTURA DO PROJETO:

Sistema-CRUD/
 - dados.py
 - crud.py
 - main.py
 - arquivo.py
 - utils.py
 - README.md
 - dados/
        acervo

COMO EXECUTAR?

1. Instale o Python no computador.
2. Clone ou baixe o repositório.
3. Abra a pasta do projeto no Visual Studio Code.
4. Execute o arquivo principal `main.py`.

INTEGRANTES:

- Integrante 1: [Whallace Rauan Soares da Costa / https://github.com/whallacewr] 
- Integrante 2: [Erik dos Santos / https://github.com/ryzer12271]

ARMAZENAMENTO DE DADOS:

- Os registros são armazenados no arquivo dados/acervo.json.

- O sistema utiliza esse arquivo para recuperar os dados ao iniciar e preservar as alterações realizadas nos livros, mesmo após o encerramento do programa.

FINALIDADE:

Projeto acadêmico desenvolvido em dupla para a disciplina de Programação I, do curso de Engenharia de Software do Centro Universitário Santo Agostinho (UNIFSA).

