import pyautogui as auto
import pandas as pd
import aspose.words as aw

def Auto(Auditor, Cliente):
    auto.PAUSE = 1

    largura, altura = auto.size()

    df = pd.read_csv("C:\\Users\\quali\\Desktop\\Gui\\OPP vs Top of Mind Jacomar.xlsx - OPP (1).csv")
    df = df.drop(columns=["Unnamed: 8", "Unnamed: 9", "Unnamed: 10"], errors="ignore")
    df.fillna("Não informado", inplace=True)

    auto.press('win')
    auto.write('chrome')
    auto.press('ENTER')

    proporcao_x = 845 / 1920
    proporcao_y = 587 / 1080  

    x_cord = int(largura * proporcao_x)
    y_cord = int(altura * proporcao_y)

    auto.moveTo(x_cord, y_cord)
    auto.leftClick()
    auto.hotkey('ctrl', 'n')
