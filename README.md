# 🌐 Automação com Selenium - Exemplo Prático

Este projeto demonstra o uso do **Selenium WebDriver** para automação de navegação em sites.  
O script abre o navegador Firefox, acessa páginas, clica em botões, preenche formulários e manipula abas.

---

## 🚀 Tecnologias Utilizadas
- [Python 3.11+](https://www.python.org/)
- [Selenium](https://www.selenium.dev/)
- [GeckoDriver](https://github.com/mozilla/geckodriver) (para controle do Firefox)

---

## 📂 Estrutura do Projeto
```
.
├── 2cf69453-87ca-4e97-b8e7-2b56a5531efb.py   # Script principal de automação
```

---

## ⚙️ Como Executar

1. **Clone este repositório ou baixe o script.**

2. **Instale as dependências**
   ```bash
   pip install selenium
   ```

3. **Baixe o GeckoDriver** (necessário para Firefox)  
   - Linux/Mac: coloque o `geckodriver` no `/usr/local/bin`  
   - Windows: coloque o `geckodriver.exe` no mesmo diretório do script ou adicione ao PATH.  

   👉 [Download GeckoDriver](https://github.com/mozilla/geckodriver/releases)

4. **Execute o script**
   ```bash
   python 2cf69453-87ca-4e97-b8e7-2b56a5531efb.py
   ```

---

## 📖 O que o Script Faz
- Abre o site da Hashtag Treinamentos.  
- Clica em botões de navegação.  
- Abre uma nova aba e acessa outra página.  
- Preenche um formulário com **nome, e-mail e telefone**.  
- Clica em botões visíveis.  
- Usa **WebDriverWait** para garantir que elementos sejam carregados antes da interação.  

---

## 🔮 Melhorias Futuras
- Tornar os campos de formulário dinâmicos (ler de um arquivo `.csv` ou `.json`).  
- Adicionar logs de execução.  
- Suporte a outros navegadores (Chrome, Edge).  

---

## 👨‍💻 Autor
Automação desenvolvida por **João Pedro Sousa** 🖥️
