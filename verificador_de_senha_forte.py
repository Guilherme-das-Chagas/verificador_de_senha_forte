import re

def verificar_forca_senha(senha):
    pontuacao = 0
    comentarios = []
    
    
    if len(senha) >= 8:
        pontuacao += 1
    else:
        comentarios.append("A senha deve ter pelo menos 8 caracteres.")
    
    
    if re.search('[a-z]', senha):
        pontuacao += 1
    else:
        comentarios.append("Adicione letras minúsculas.")
    
    
    if re.search('[A-Z]', senha):
        pontuacao += 1
    else:
        comentarios.append("Adicione letras maiúsculas.")
    
   
    if re.search('\d', senha):
        pontuacao += 1
    else:
        comentarios.append("Adicione números.")
    
    
    if re.search('[!@#$%^&*(),.?":{}|<>]', senha):
        pontuacao += 1
    else:
        comentarios.append("Adicione símbolos especiais (ex.: !, @, #).")
    
    
    if pontuacao == 5:
        return "Senha muito forte!", comentarios
    elif pontuacao >= 3:
        return "Senha média.", comentarios
    else:
        return "Senha fraca.", comentarios

def principal():
    senha = input("Digite uma senha para verificar: ")
    forca, sugestoes = verificar_forca_senha(senha)
    print(f"Força da senha: {forca}")
    if sugestoes:
        print("Sugestões para melhorar:")
        for sug in sugestoes:
            print(f"- {sug}")

if __name__ == "__main__":
    principal()