import os
import pandas as pd
import pyautogui
from pynput import mouse, keyboard
import time
import pytesseract
from PIL import Image
import re
keyboard = keyboard.Controller()
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

planilha = pd.read_excel('Itens.xlsx',converters={'Cód. (da Família)':str})

def take_screenshot(index):
    os.makedirs('screenshots', exist_ok=True)
    time.sleep(1)
    ok = pyautogui.locateOnScreen('ok.png')
    pyautogui.screenshot(f'screenshots/item{index+1}.png', region=(ok.left - 199, ok.top - 65, 290, 65))

def extract_item_from_image(index):
    try:
        image = Image.open(f'screenshots/item{index+1}.png')
        text = pytesseract.image_to_string(image)
        text = ''.join(re.findall(r'[\d]+', text))[-15:]
        text = text[:2]+"."+text[2:4]+"."+text[4:6]+"."+text[6:14]+"-"+text[14]
        print(f'Código: {text}')
        return text
    except Exception:
        return ''

def capturar_posicoes():
    posicoes = {}
    campos = planilha.columns
    print("")
    for campo in campos:
        print(f"Clique no campo '{campo}'...")
        posicoes[campo] = None

        def on_click(x, y, button, pressed):
            if pressed:
                posicoes[campo] = x, y

        listener = mouse.Listener(on_click=on_click)
        listener.start()
        while not posicoes[campo]:
            time.sleep(1)
        listener.stop()
    print("SOLTE O MOUSE! A automação vai começar...")
    time.sleep(5)

    return posicoes

# Função para preencher o formulário com os dados da planilha
def preencher_formulario(posicoes, dados):
    itens = []
    for index, row in dados.iterrows():
        print(f'Cadastrando {index+1} de {len(dados)}: {row["Descrição Padrão"]}')
        for campo, posicao in posicoes.items():
            pyautogui.click(posicao)
            time.sleep(2)
            for s in str(row[campo]):
                keyboard.type(s)
                time.sleep(0.001)
            pyautogui.press('enter')
        pyautogui.click('write.png') # Gravar
        time.sleep(5)
        try:
            take_screenshot(index)
        except Exception:
            time.sleep(10)
            take_screenshot(index)
        itens.append(extract_item_from_image(index))
        pyautogui.click('ok.png') # OK
        time.sleep(2)
    return itens

# Capturar as posições dos campos do formulário
posicoes_campos = capturar_posicoes()

# Preencher o formulário com os dados da planilha
itens = preencher_formulario(posicoes_campos, planilha)

# salva códigos gerados
itens_criados = planilha[["Descrição Padrão"]].copy()
itens_criados.loc[:, 'Códigos Gerados'] = itens
itens_criados.to_excel("itens_criados.xlsx", index=False)