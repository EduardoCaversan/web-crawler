
# 🕵️‍♂️ WebCrawler - Coletor de Contatos de Instituições Religiosas

Este projeto realiza uma busca automatizada por **emails** e **telefones** de instituições religiosas no Brasil (igrejas, paróquias, comunidades, centros espirituais, entre outros), utilizando **web scraping com DuckDuckGo** e **navegação automatizada com Selenium**. Os dados extraídos são salvos em um arquivo CSV.

---

## 🚀 Funcionalidades

- Busca por palavras-chave relacionadas a diferentes denominações religiosas.
- Extração de contatos (emails e telefones) de páginas públicas.
- Navegação com Selenium para lidar com sites dinâmicos (JavaScript).
- Geração de CSV com os contatos encontrados.

---

## 🧠 Termos de Busca Utilizados

Os termos são pesquisados automaticamente no DuckDuckGo para alcançar uma grande variedade de instituições:

- site oficial igreja católica Brasil contato
- site oficial igreja evangélica Brasil telefone
- comunidade espírita Brasil email contato
- instituição religiosa Brasil contato
- paróquia católica site oficial telefone
- igreja batista site contato
- centro espírita site email telefone
- templo religioso Brasil contato oficial
- igreja pentecostal email telefone site
- organização cristã Brasil telefone e email
- sinagoga Brasil contato
- igreja metodista site oficial email
- igrejas reformadas telefone Brasil
- espiritualidade Brasil instituições religiosas contato

_(Sinta-se livre para editar e expandir conforme necessário.)_

---

## 📦 Tecnologias Utilizadas

- Python 3
- [Requests](https://docs.python-requests.org/)
- [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/)
- [Selenium](https://www.selenium.dev/)
- [WebDriver Manager](https://pypi.org/project/webdriver-manager/)
- Regex para emails e telefones

---

## 📁 Estrutura do CSV Gerado

| site                   | emails                 | telefones       |
| ---------------------- | ---------------------- | --------------- |
| https://exemplo.com.br | contato@exemplo.com.br | (11) 91234-5678 |

---

## 🔧 Instalação

1. Clone o repositório:

```bash
git clone https://github.com/EduardoCaversan/web-crawler.git
cd web-crawler
```
````

2. Crie um ambiente virtual (opcional):

```bash
python -m venv venv
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate      # Windows
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

> **Crie o arquivo `requirements.txt` com:**
>
> ```
> requests
> beautifulsoup4
> selenium
> webdriver-manager
> ```

---

## ▶️ Como Executar

Execute o script principal:

```bash
python script.py
```

- O script irá buscar páginas usando termos religiosos no DuckDuckGo.
- Visitará os links usando Selenium.
- Extrairá e salvará contatos válidos em `contatos_religiosos.csv`.

---

## ⚠️ Observações Importantes

- O script está configurado para extrair até **1000 sites com contatos válidos** (valor definido em `LIMITE_SITES`).
- O tempo de execução pode ser elevado, pois há um `sleep` de 5 segundos para cada site (para permitir o carregamento e evitar bloqueios).
- Por favor, utilize com responsabilidade, respeitando os termos de uso dos sites visitados.

---

## 👤 Autor

Desenvolvido por [Eduardo Caversan](mailto:educaversan.dev@gmail.com)
GitHub: [@EduardoCaversan](https://github.com/EduardoCaversan)

---

## 🤝 Contribuições

Contribuições são bem-vindas!
Sinta-se livre para abrir uma issue ou enviar um pull request com sugestões e melhorias.
