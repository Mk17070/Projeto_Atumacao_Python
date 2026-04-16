import pyautogui as py

py.hotkey('alt','tab')


def encontrar_descricao_por_cor(cor_alvo):
  
    largura, altura = py.size()  
    screenshot = py.screenshot() 
    
    for x in range(0, largura, 5): 
        for y in range(0, altura, 5): 
            if screenshot.getpixel((x, y)) == cor_alvo:
                return x, y  
            elif screenshot.getpixel((x, y)) == (255, 188, 0):
                return x, y  
         
    return None

def mover_mouse_para_descricao(cor_alvo):
    
    posicao = encontrar_descricao_por_cor(cor_alvo)
    if posicao:
        py.moveTo(posicao[0], posicao[1], duration=0.5)  # Move o mouse suavemente
        print(f"Mouse movido para {posicao}")
    else:
        print("Descrição não encontrada com a cor especificada.")

cor_desejada = (10, 207, 151)  
for _ in range(30):  
    py.scroll(-455)
    mover_mouse_para_descricao(cor_desejada) 
