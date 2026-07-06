# Recebe a entrada e armazena na variável "entrada"
entrada = input()

# Função responsável por extrair os domínios dos emails
def extrair_dominios(emails):
    # Separa os emails por ponto e vírgula
    lista_emails = emails.split(';')
    
    # Lógica para extrair os domínios
    dominios = []
    for email in lista_emails:
        # Remove espaços em branco extras nas pontas
        email_limpo = email.strip()
        # Garante que a string não está vazia e contém um '@'
        if '@' in email_limpo:
            dominio = email_limpo.split('@')[1]
            dominios.append(dominio)
            
    return dominios

# Imprime a lista de strings com os domínios
print(extrair_dominios(entrada))