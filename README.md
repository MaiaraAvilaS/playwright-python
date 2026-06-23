Definições:
PIP: O pip é quem gerencia as dependencias de um projeto.
Chocolatey: Gerenciador de "apps" no windows.
Playwright: Framework de testes
venv: ambiente virtual do python (único para cada projeto)
Pytest: framework para testes do python que é utilizado pelo playwright. Para utilizá-lo, sempre nomear os arquivos iniciando com a palavra "test"

------
1) Instalar o chocolatey no windows via PS como admin:

Set-ExecutionPolicy Bypass -Scope Process -Force
[System.Net.ServicePointManager]::SecurityProtocol = [System.Net.ServicePointManager]::SecurityProtocol -bor 3072
iex ((New-Object System.Net.WebClient).DownloadString('https://community.chocolatey.org/install.ps1'))

1.1) Instalar Python pelo Chocolatey/power shell como adm: choco install python -y 

------
2) Como criar novo projeto com playwright + python:
---------
*** Instalar o playwright por projeto
1. Abrir o power shell como adm para ver a versao do python: python --version
2. criar uma pasta para o projeto
3. acessar a pasta no power shell adm ex.: PS C:\WINDOWS\system32> cd "C:\Users\maiara.santos\Desktop\curso-playwright"
4. Criar virtual environment do projeto atual (rodar no power shell adm): python -m venv .venv 
5. Ativar o venv(dentro do projeto ex.:VS): .venv\Scripts\activate
6. Instalar uma dependencia no projeto via PS no VS (o playwright é a depência): pip install pytest pytest-playwright
7. desativar tls no windows para conseguir baixar os browser do PW: set NODE_TLS_REJECT_UNAUTHORIZED=0
8. Instalar os browsers do PW via PS do VS: playwright install
9. ativar o tls do windows de volta: set NODE_TLS_REJECT_UNAUTHORIZED=1
10. gerar arquivo de dependencias do projeto no VS(mostra todas as versões que estão dentro do projeto): pip freeze > requirements.txt
11. criar o arquivo de testes
12. executar o teste(pelo python): python testes\test_google.py
13. executar o teste(pelo pytest): pytest