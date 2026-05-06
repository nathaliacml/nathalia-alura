# Trabalho-Agrinho 2022

Trabalho para a competição do Agrinho 2022,Londrina - PR

Representando o Colégio Estadual Nilo Peçanha

SITE FEITO COM TEMA DE MINHA PRÓPRA CRIAÇÃO!

-As imagens usadas foram retiradas do banco de imagens do Google;

-Nome do projeto de minha própria autoria;

Os conhecimentos que tenho sobre HTML, JavaScript, CSS são de cursos que faço nas plataformas:

https://www.cursoemvideo.com/

https://www.origamid.com/

https://alura.com.br/

## Módulo Python + PostgreSQL (pgAdmin 4)

Foi adicionado um módulo em Python (Flask + SQLAlchemy) para armazenar:
- **Agendas** (modelo calendário de consultas);
- **Dados confidenciais de médicos**;
- **Categorias dinâmicas de armazenamento** (nova opção criada pela interface);
- **Registros dinâmicos** em JSON por categoria.

### Como usar

1. Crie um banco no **pgAdmin 4** com nome `clinic_data`.
2. Copie `.env.example` para `.env` e ajuste usuário/senha do PostgreSQL.
3. Instale dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Inicialize as tabelas:
   ```bash
   cd app
   flask --app app.py init-db
   ```
5. Rode a aplicação:
   ```bash
   flask --app app.py run
   ```

A interface web permite cadastrar médicos, eventos de agenda, categorias e registros flexíveis.
