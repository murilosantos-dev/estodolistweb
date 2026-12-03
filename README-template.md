<!--
=====================================================================
TEMPLATE DE README.md - EsToDoList (Projetos de Software I)

COMO USAR:
1. Salve este arquivo como README.md, na pasta principal do projeto
   (ao lado do app.py).
2. Troque tudo que estiver entre \[colchetes] pelas suas informações.

e depois APAGUE todos eles, inclusive este bloco.
4. Salve, faça o commit e o push. O GitHub mostra o README
automaticamente na página do repositório.

DICA: o README é o cartão de visitas do seu projeto. Quem abrir o
repositório (um recrutador, um colega, você daqui a um ano) precisa
entender o que é, como rodar e o que foi feito, sem perguntar nada.
===

\-->

# EsToDoList

> \[Uma frase sobre o projeto. Exemplo: Sistema web para organizar tarefas com categoria, prazo e prioridade.]

<!-- Depois de tirar os prints (veja a seção "Telas"), você pode colocar o print da lista aqui, logo abaixo do título. -->

**Autor(a):** Murilo Marques dos Santos
**Turma:** Técnico em Desenvolvimento de Sistemas, 2 ano EM SESI/SENAI
**Unidades curriculares:** Projetos de Software I - Programação Back-end - Banco de Dados
**Professores:** João Paulo Lepinsk de Macedo | Rafael Ribas de Lima
**Escola:** SENAI/SESI Itapeva - SP

\---

## Sobre o projeto
 O EsToDoList é um sistema web desenvolvido para facilitar a organização e o gerenciamento de tarefas do dia a dia. Através dele, o usuário pode cadastrar atividades, definir categorias, prazos e prioridades, além de acompanhar o andamento de cada tarefa. O sistema também permite editar, concluir, reabrir e excluir atividades, tornando a organização mais simples e prática.

## Funcionalidades

<!-- Marque com \[x] o que o SEU sistema faz hoje. Deixe \[ ] no que ainda não faz. Seja honesto(a): é isso que mostra a evolução do projeto. -->

* [x] Entrar no sistema com login e sair (logout)
* [x] Proteger as páginas: sem login, o sistema manda para a tela de entrada
* [x] Cadastrar tarefa, com nome, descrição, categoria, prazo e prioridade
* [x] Listar as tarefas, com a prioridade e o status de cada uma
* [x] Validar o formulário (campos obrigatórios e prazo válido)
* [x] Concluir tarefa
* [x] Editar tarefa
* [x] Excluir tarefa, com tela de confirmação
* [x] Reabrir tarefa concluída (desafio da Aula 19)
* \[ ] Publicar o sistema na internet (deploy), previsto para a próxima aula
* \[ ] [Outra funcionalidade que você criou, se houver]

## Telas

**O sistema EsToDoList possui uma interface simples e intuitiva, dividida nas seguintes telas:**

* Login: permite que o usuário acesse o sistema utilizando e-mail e senha.
* Lista de tarefas: apresenta as tarefas cadastradas, seus prazos, categorias, prioridades e status.
* Cadastro e edição: permite adicionar novas tarefas ou modificar informações de tarefas existentes.
* Confirmação de exclusão: solicita a confirmação do usuário antes de excluir uma tarefa.
* Gerenciamento de tarefas: permite concluir e reabrir tarefas conforme a necessidade.

## Tecnologias usadas

|Parte|Tecnologia|
|Linguagem|Python 3|
|Framework web|Flask|
|Páginas (templates)|HTML com Jinja|
|Estilo|Tailwind CSS (pela CDN) e um `style.css`|
|Banco de dados|MySQL|
|Conexão com o banco|mysql-connector-python|
|Controle de versão|Git e GitHub|

## Como rodar no seu computador


**Requisitos**

* Python 3 (confira com `python --version`)
* MySQL Server e MySQL Workbench
* Git

## Passo a passo

**1. Baixe o projeto**

```
git clone [https://github.com/murilosantos-dev/estodolistweb.git]
cd estodolistweb
```

**2. Instale as bibliotecas**

```
pip install flask mysql-connector-python
```

**3. Crie o banco de dados**

Abra o arquivo `scriptbd.sql` no MySQL Workbench e clique no raio para executar.

> \*\*Atenção:\*\* esse script apaga o banco `estodolist` e todas as tarefas cadastradas toda vez que é executado.

**4. Confira a conexão com o banco**

No arquivo `database.py`, na função `conectar`, confira se `host`, `user`, `password` e `database` são os do **seu** MySQL.

**5. Ligue o sistema**

```
python app.py
```

**6. Abra no navegador**

Acesse `http://localhost:5000`. O login de teste está definido no início do `app.py` (`E-MAIL: estodolist@gmail.com` e `SENHA: estodo`).


## Estrutura do projeto
```
EsToDoList/
├── app.py                    # Rotas do site (o "cérebro")
├── database.py               # Funções que conversam com o banco (SQL)
├── scriptbd.sql              # Cria o banco e a tabela
├── static/
│   ├── style.css             # Estilos próprios
│   └── img                   # Imagens baixadas
│       └── erro404.jfif
│
├── templates/
│   ├── base.html             # Molde de todas as páginas
│   ├── \_mensagens.html      # Mensagens (flash) de aviso
│   ├── index.html            # Lista de tarefas
│   ├── formulario.html       # Cadastrar e editar tarefa
│   ├── confirmar\_exclusao.html
│   ├── erro404.html
│   └── login.html
│
│── docs
│   ├── formulario.png        # print da pagina formulario
│   ├── lista.png             # print da pagina lista
│   ├── login.png             # print da pagina login
│   └── tarefas.png           # print da pagina tarefas
│
└── README.md
```

## Rotas do sistema

|Rota|Método|O que faz|
|-|-|-|
|`/`|GET|Mostra a lista de tarefas|
|`/login`|GET e POST|Mostra o formulário e confere e-mail e senha|
|`/logout`|GET|Encerra o acesso e volta para o login|
|`/adicionar`|GET e POST|Mostra o formulário e cadastra a tarefa|
|`/editar/<id>`|GET e POST|Mostra o formulário preenchido e salva a alteração|
|`/concluir/<id>`|POST|Muda o status da tarefa para Concluída|
|`/reabrir/<id>`|POST|Volta a tarefa concluída para Pendente|
|`/excluir/<id>`|GET e POST|Pede a confirmação e apaga a tarefa|

## Banco de dados

Tabela `tarefa`:

|Coluna|Tipo|Observação|
|-|-|-|
|`idTarefa`|INT|Chave primária, numerada sozinha pelo MySQL|
|`nomeTarefa`|VARCHAR(30)|Obrigatório|
|`descricao`|VARCHAR(100)|Opcional|
|`categoria`|VARCHAR(30)|Obrigatório|
|`dataPrazo`|DATE|Obrigatório|
|`prioridade`|ENUM|`ALTA`, `MEDIA` ou `BAIXA`|
|`status`|ENUM|`Pendente`, `Concluída` ou `Não realizada` (padrão: Pendente)|

## Desafio da Aula 19: reabrir tarefa


**O problema:** 
* Antes da implementação dessa funcionalidade, quando uma tarefa era concluída, não existia uma opção para voltar seu status para Pendente. Isso dificultava a correção de uma tarefa concluída por engano ou que precisava ser realizada novamente.

**Como resolvi:**
* Em database.py: foi criada a função reabrir_tarefa, ela atualiza o status da tarefa no banco de dados, utilizando um comando SQL UPDATE.
* Em app.py: foi criada a rota /reabrir/<id>, ela recebe o identificador da tarefa e chama a função que altera seu status. A rota utiliza o método POST para realizar essa alteração.
* Em index.html: foi adicionado um botão Reabrir, que aparece somente quando a tarefa está com o status Concluída.

**O que aprendi / maior dificuldade:** 
* Apartir do desafio 19, aprendi a como mecher sozinho com as rotas do Flask e com as funções do banco de dados, utilizando comandos SQL para atualizar informações. Minha maior dificuldade foi fazer o botão aparecer somente nas tarefas concluídas e garantir que o status fosse atualizado corretamente, além de identificação de erros iniciais para conseguir fazer essa função de reabrir.

## Limitações conhecidas

<!-- Todo projeto real tem pontos a melhorar. Listar os seus mostra maturidade. Mantenha os dois primeiros e acrescente o que você notou. -->

* A senha do MySQL e o login de teste ainda estão escritos diretamente no código. Antes de publicar o sistema na internet, essas informações precisam ser transferidas para variáveis de ambiente.
* Existe apenas um usuário, sem opção de cadastrar novos usuários.
* O sistema ainda não possui publicação na internet (deploy), sendo executado localmente.

## Próximos passos

* \[ ] Publicar o sistema na internet (deploy)
* \[ ] Mover os segredos do código para variáveis de ambiente
* \[ ] Uma ideia sua: filtrar por categoria, ordenar por prazo, buscar por nome...

## Autor(a)

**Murilo Marques dos Santos**

* GitHub: [https://github.com/murilosantos-dev/estodolistweb.git]
* E-mail: murilo.santos.senai@gmail.com

## Projeto desenvolvido para fins de estudo na disciplina de Projetos de Software I.

