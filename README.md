📄 Unificador de PDFs

Ferramenta desenvolvida em Python para unir múltiplos arquivos PDF em um único documento, de maneira simples e rápida.

O programa possui uma interface gráfica, permitindo selecionar vários arquivos PDF pelo próprio explorador de arquivos do Windows.

🚀 Funcionalidades

- Seleção de múltiplos arquivos PDF simultaneamente.
- Organização automática dos arquivos em ordem alfabética.
- União de todos os documentos em um único PDF.
- Escolha do local e nome do arquivo final.
- Contagem automática de arquivos e páginas processadas.
- Preservação dos arquivos originais.
- Aviso em caso de documentos protegidos por senha.

📋 Requisitos

- Windows 10 ou Windows 11.
- Python 3 instalado.
- Biblioteca "pypdf".
- Tkinter (normalmente incluído na instalação padrão do Python).

⚙️ Instalação

1. Instalar o Python

Caso o Python ainda não esteja instalado, solicite a instalação por meio do suporte de TI ou utilize uma instalação autorizada pela empresa.

Para verificar se está instalado, abra o Prompt de Comando e execute:

python --version

2. Instalar a biblioteca necessária

Abra o Prompt de Comando e execute:

python -m pip install --user pypdf

Se houver restrições de instalação, consulte o suporte de TI.

▶️ Como utilizar sem VS Code

Não é necessário ter o VS Code instalado para executar o programa.

Passo 1 — Baixar o programa

1. Acesse o repositório do projeto no GitHub.
2. Abra o arquivo "juntar_pdfs.py".
3. Clique em Raw.
4. Baixe o arquivo utilizando a opção de download do navegador.
5. Salve em uma pasta de fácil acesso.

Passo 2 — Abrir o Prompt de Comando

1. Pressione "Windows + R".
2. Digite "cmd".
3. Pressione Enter.

Passo 3 — Executar o programa

Entre na pasta onde o arquivo foi salvo. Por exemplo:

cd Downloads

Execute:

python juntar_pdfs.py

Passo 4 — Unificar os documentos

1. Clique em Selecionar PDFs e Unificar.
2. Selecione todos os documentos desejados.
3. Confirme a seleção.
4. Escolha onde deseja salvar o documento final.
5. Aguarde a conclusão.

Pronto! Todos os PDFs selecionados estarão reunidos em um único arquivo.

💻 Como executar pelo VS Code

Para quem utiliza o Visual Studio Code:

1. Abra a pasta do projeto.
2. Abra o terminal integrado.
3. Instale a dependência:

python -m pip install pypdf

4. Execute:

python juntar_pdfs.py

📁 Organização dos arquivos

unificador-pdfs/
│
├── juntar_pdfs.py
└── README.md

⚠️ Observações importantes

- Os arquivos originais não são modificados.
- A ordenação é feita alfabeticamente pelo nome dos arquivos.
- Documentos protegidos por senha não são processados.
- O programa pode unir PDFs com mais de uma página.
- O tempo de processamento depende da quantidade e do tamanho dos documentos.
- Verifique o resultado antes de utilizar ou compartilhar o documento final.

🔒 Segurança e uso corporativo

Utilize a ferramenta somente com documentos que você esteja autorizado a processar.

Não envie documentos internos, dados pessoais ou informações confidenciais para repositórios públicos ou serviços externos.

👨‍💻 Projeto

Nome: Unificador de PDFs
Linguagem: Python
Biblioteca principal: pypdf
Interface gráfica: Tkinter

Desenvolvido para facilitar e agilizar a organização de documentos PDF.
