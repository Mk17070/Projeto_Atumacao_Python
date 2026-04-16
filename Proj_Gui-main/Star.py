from form import chamar_Janela
from GUI import Auto

dados = chamar_Janela()  

auditor = dados.get('auditor', '')
cliente = dados.get('cliente', '')

print(f"Auditor: {auditor}")
print(f"Cliente: {cliente}")

Auto(auditor,cliente)
