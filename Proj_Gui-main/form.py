import tkinter as tk
from tkinter import messagebox

def chamar_Janela():
    resultado = {}

    def apenas_letras(char):
        return char.isalpha() or char == " "

    def salvar():
        auditor = entrada_auditor.get()
        cliente = entrada_cliente.get()

        if not auditor.strip() or not cliente.strip():
            messagebox.showerror("Erro", "Todos os campos devem ser preenchidos!")
            return

        resultado['auditor'] = auditor
        resultado['cliente'] = cliente
        janela.destroy()

    janela = tk.Tk()
    janela.withdraw()  # Oculta a janela principal temporariamente

    # Exibe o alerta antes de mostrar o formulário
    aviso = messagebox.askokcancel(
        "Aviso de Atenção",
        "Os dados inseridos serão usados na automação.\n\n"
        "⚠️ Depois de iniciar, não será possível cancelar.\n\n"
        "Confirme que você preencheu corretamente!"
    )

    if not aviso:
        janela.destroy()
        return {}  # Usuário cancelou — retornar vazio e não abrir nada

    janela.deiconify()  # Mostra a janela principal
    janela.title("Formulário")

    # Define o tamanho desejado
    largura_janela = 400
    altura_janela = 250
    largura_tela = janela.winfo_screenwidth()
    altura_tela = janela.winfo_screenheight()
    pos_x = (largura_tela - largura_janela) // 2
    pos_y = (altura_tela - altura_janela) // 2
    janela.geometry(f"{largura_janela}x{altura_janela}+{pos_x}+{pos_y}")
    janela.resizable(False, False)

    # Registro da validação
    vcmd = (janela.register(apenas_letras), '%S')

    # Campos de entrada
    tk.Label(janela, text="Auditor:", font=('Arial', 12)).pack(pady=(20, 5))
    entrada_auditor = tk.Entry(janela, font=('Arial', 12), width=30, validate='key', validatecommand=vcmd)
    entrada_auditor.pack(pady=5)

    tk.Label(janela, text="Cliente:", font=('Arial', 12)).pack(pady=(10, 5))
    entrada_cliente = tk.Entry(janela, font=('Arial', 12), width=30, validate='key', validatecommand=vcmd)
    entrada_cliente.pack(pady=5)

    # Botão de salvar
    botao_salvar = tk.Button(janela, text="Salvar", font=('Arial', 12), command=salvar)
    botao_salvar.pack(pady=20)

    janela.mainloop()

    return resultado
