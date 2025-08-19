# JobInsights

Projeto desenvolvido para análise de dados de empregos, salários e setores de atuação no mercado brasileiro.

## Sumário

- [Descrição](#descrição)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Como Executar](#como-executar)
- [Testes](#testes)
- [Autores](#autores)

## Descrição

O JobInsights é uma aplicação que realiza análise de dados de vagas de emprego, setores e salários, utilizando Python. O projeto foi desenvolvido como parte do curso da Trybe, com o objetivo de aplicar conceitos de manipulação de dados, testes automatizados e boas práticas de desenvolvimento.

## Estrutura do Projeto

```
.gitignore
dev-requirements.txt
docker-compose.yml
Dockerfile
pyproject.toml
README.md
requirements.txt
setup.cfg
data/
    jobs.csv
src/
    __init__.py
    insights/
        industries.py
        jobs.py
        salaries.py
    pre_built/
        brazilian_jobs.py
        counter.py
tests/
    __init__.py
    conftest.py
    brazilian/
        __init__.py
        test_brazilian_jobs.py
    counter/
        __init__.py
        test_counter.py
```

## Como Executar

1. Instale as dependências:

   ```sh
   pip install -r requirements.txt
   ```

2. Para ambiente de desenvolvimento, instale também:

   ```sh
   pip install -r dev-requirements.txt
   ```

3. Execute os scripts conforme instruções do [pyproject.toml](pyproject.toml) ou diretamente os módulos em [src/](src).

4. Para rodar em ambiente Docker:
   ```sh
   docker-compose up
   ```

## Testes

Para rodar os testes automatizados:

```sh
pytest
```

Os testes estão localizados na pasta [tests/](tests).

## Autores

- **Eduardo Klein** - Desenvolvimento dos módulos em [src/insights/](src/insights/) e testes em [tests/](tests).
- **Trybe** - Fornecimento dos dados, estrutura inicial do projeto e módulos em [src/pre_built/](src/pre_built/).

---

Este projeto foi desenvolvido como parte do curso da Trybe.
