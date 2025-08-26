# Como abrir um navegador controlável.
# Importação do modulo webdriver
from selenium import webdriver

# Atribuir a uma variavel
# variavel = modulo.NomeNavegador()
navegador = webdriver.Firefox()

# Acessar um site
navegador.get("https://www.hashtagtreinamentos.com/")

# Exibir navegador em tela cheia
navegador.maximize_window()

# Selecionar um elemento da tela
# Passar dois parametros; tipo do elemento, nome do elemento.

"""
botao = navegador.find_element("class name", "botao-verde")

# Clicar em botão
botao.click()
"""

# Selecionar uma lista de elementos, para casos de elementos que tenham classes compartilhadas
lista_botoes = navegador.find_elements("class name", "header__titulo")

# Percorre os botoes;
for botao in lista_botoes:
    # Passa como parametro para "clicar" a palavra "Assinatura";
    if "Assinatura" in botao.text:
        botao.click()
        break
