
# Cadastra Itens Simpas

Automação para cadastro de itens no sistema **Simpas** usando **PyAutoGUI** e **Tesseract OCR**. 

O script:
1. Pede que você **clique** nos campos do formulário (um por vez) para **mapear** as posições de clique.
2. Lê os dados da planilha **`Itens.xlsx`**.
3. Preenche os campos no sistema, grava cada item e captura o código gerado via OCR.
4. Salva a planilha **`itens_criados.xlsx`** com os códigos gerados por item.

---

## Pré‑requisitos
- Windows 10/11
- Python 3.11+ (funciona em 3.13; se usar 3.12/3.13, prefira `pynput` atualizado)
- Acesso ao sistema **Simpas** aberto e visível na tela

---

## Instalação

### 1) Clonar o projeto (ou baixar os arquivos)
```powershell
# via Git
git clone https://github.com/dgesgi/simpas-cadastra-itens.git
cd simpas-cadastra-itens

# ou coloque os arquivos em uma pasta local
```

### 2) Criar e ativar o ambiente virtual
```powershell
# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1

# ou no CMD
python -m venv .venv
.venv\Scripts\activate.bat
```


### 3) Instalar dependências do `requirements.txt`
```powershell
pip install --upgrade pip
pip install -r requirements.txt
```

> Se tiver erro com `pynput`, atualize: `pip install --upgrade pynput`.

---

## Instalação do Tesseract OCR (Windows)
O `pytesseract` é apenas um wrapper; você precisa do executável do **Tesseract OCR**.

1. Baixe o instalador 64 bits para Windows a partir do projeto [UB Mannheim](https://github.com/UB-Mannheim/tesseract/wiki).
2. Instale em `C:\Program Files\Tesseract-OCR`.
3. Durante a instalação habilite o idioma Português

### Verificação
Após instalar, teste no terminal:
```powershell
tesseract --version
```
Deve exibir a versão instalada.


## Planilha de entrada
- O arquivo **Itens.xlsx** contém os dados dos itens que serão preenchidos no formulário, por exemplo:
  - `Cód. (da Família)`
  - `Descrição Padrão`
  - e outros atributos de cadastro do item


---

## Execução
Abra o SIMPAS na rotina `Catálogo > Atualizar Catálogo`

Com o venv ativo e o Tesseract instalado:
```powershell
python script.py
```

Fluxo:
1. O script solicitará: *“Clique no campo 'X'...”*. **Clique com o botão esquerdo** no campo correspondente no sistema.
2. Repita para todos os campos listados da planilha.
3. Ao finalizar o mapeamento, o script aguardará alguns segundos e **iniciará a automação**:
   - posiciona o cursor, digita os valores de cada coluna, confirma (`Enter`), clica em **Gravar** (`write.png`), captura a tela ao detectar **OK** (`ok.png`), extrai o **código** via OCR, confirma **OK** e segue para o próximo item.
4. Ao término, será gerado o arquivo **`itens_criados.xlsx`** com:
   - `Descrição Padrão`
   - `Códigos Gerados`

---

## Avisos
- Não use o computador durante a automação.
- Tenha certeza de que o **Simpas** está aberto e que os campos estão visíveis sem rolagem.
