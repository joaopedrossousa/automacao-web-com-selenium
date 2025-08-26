# Como abrir um navegador controlável.
# Importação do modulo webdriver
from selenium import webdriver
from time import sleep

# Atribuir a uma variavel
# variavel = modulo.NomeNavegador()
navegador = webdriver.Firefox()

# Acessar um site
navegador.get("https://www.hashtagtreinamentos.com/")

# Exibir navegador em tela cheia
navegador.maximize_window()

# Selecionar um elemento da tela
# Passar dois parametros; tipo do elemento, nome do elemento.


botao_verde = navegador.find_element("class name", "botao-verde")

# Clicar em botão
botao_verde.click()


# Selecionar uma lista de elementos, para casos de elementos que tenham classes compartilhadas
lista_botoes = navegador.find_elements("class name", "header__titulo")

# Percorre os botoes;
for botao in lista_botoes:
    # Passa como parametro para "clicar" na palavra "Assinatura";
    if "Assinatura" in botao.text:
        botao.click()
        break

# Navegar entre abas
# Abriu o novo link no da segunda aba, indice [1]
# Os indices das abas funcionam como o de uma lista
abas = navegador.window_handles
navegador.switch_to.window(abas[1])

# Navegar para outro site/link
navegador.get(
    "https://www.hashtagtreinamentos.com/curso-python?utm_source=site&utm_medium=header&utm_content=link-header-cursos&utm_campaign=programacao&conversion=lcto-lpy24-set25"
)

# Escrever e um campo / formulário
navegador.find_element("id", "firstname").send_keys("João Pedro")
navegador.find_element("id", "email").send_keys("jpsousa.ti@gmail.com")
navegador.find_element("id", "phone").send_keys("63984216017")

# Clicar em botão
# Lembrando que a automação só vai clicar em um botão que estiver vísivel
navegador.find_element("id", "_form_2475_submit").click()

# Scrolar a tela (Colocar um elemento na tela)
# Executando um script em Java para executar uma ação
# Lembrando que o script pode ser mutavel de acordo com a linguagem que o site foi desenvolvido.
botao_garantir_vaga = navegador.find_element("class name", "elementor-button-text")
navegador.execute_script(
    "arguments[0].scrollIntoView({block: 'center'})", botao_garantir_vaga
)
# O Selenim ira tentar executar essa função antes da tela carregar, oque vai retornar um erro.
# Como corrigir
# Opção 1:
# sleep(3)
# Opção 2:
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Primeiro criamos a "espeera"
# nome_variavel = função(objeto_pai, tempo_de_espera)
espera = WebDriverWait(navegador, 10)

# Deixar o "botão" visivel na tela
espera.until(EC.element_to_be_clickable(botao_garantir_vaga))

botao_garantir_vaga.click()
