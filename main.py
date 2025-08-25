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
# Passar dois parametros; tipo do elemento
botao = navegador.find_element("class name", "botao-verde")


# Clicar em botão
botao.click()

