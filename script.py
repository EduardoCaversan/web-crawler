import requests
from bs4 import BeautifulSoup
import re
import csv
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Regex para emails e telefones
regex_email = re.compile(r"[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,6}")
regex_telefone = re.compile(r"\(?\d{2}\)?\s?-?\d{4,5}-\d{4}")

# Termos de busca para DuckDuckGo
termos_de_busca = [
    "site oficial igreja cat\u00f3lica Brasil contato",
    "site oficial igreja evang\u00e9lica Brasil telefone",
    "comunidade esp\u00edrita Brasil email contato",
    "institui\u00e7\u00e3o religiosa Brasil contato",
    "par\u00f3quia cat\u00f3lica site oficial telefone",
    "igreja batista site contato"
]

# Limite de sites a serem processados
LIMITE_SITES = 1000

# Headers para simular navegador real
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

# Setup do Selenium
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

def buscar_links(query):
    url = f"https://html.duckduckgo.com/html/?q={query}"
    res = requests.get(url, headers=HEADERS)
    soup = BeautifulSoup(res.text, 'html.parser')
    links = []
    for a in soup.select('.result__a'):
        href = a.get('href')
        if href and href.startswith("http"):
            links.append(href)
    return links

def extrair_contatos_com_selenium(url):
    try:
        print(f"\n🌐 Visitando: {url}")
        driver.get(url)
        time.sleep(5)
        html = driver.page_source
        soup = BeautifulSoup(html, 'html.parser')
        texto = soup.get_text()

        emails = set(regex_email.findall(texto))
        telefones = set(regex_telefone.findall(texto))

        return {
            "site": url,
            "emails": "; ".join(emails),
            "telefones": "; ".join(telefones)
        }
    except Exception as e:
        print(f"❌ Erro ao acessar {url}: {e}")
        return {
            "site": url,
            "emails": "",
            "telefones": ""
        }

# Coleta principal
dados = []
contador = 0
for termo in termos_de_busca:
    if contador >= LIMITE_SITES:
        break
    print(f"🔍 Buscando por: {termo}")
    links = buscar_links(termo)
    for link in links:
        if contador >= LIMITE_SITES:
            break
        contato = extrair_contatos_com_selenium(link)
        if contato["emails"] or contato["telefones"]:
            dados.append(contato)
            contador += 1

# Fecha navegador
driver.quit()

# Salvar como CSV
with open("contatos_religiosos.csv", "w", newline="", encoding="utf-8") as csvfile:
    campos = ["site", "emails", "telefones"]
    writer = csv.DictWriter(csvfile, fieldnames=campos)
    writer.writeheader()
    for item in dados:
        writer.writerow(item)

print("✅ CSV gerado com sucesso: contatos_religiosos.csv")