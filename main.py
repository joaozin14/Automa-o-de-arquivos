#Importando a lib pathlib
from pathlib import Path

#Caminho da pasta de downloads
caminho_downloads = Path.home() / "Downloads"

#Contador para contar os eventos ocorridos
contador_eventos = 0

#Iterando os arquivos na pasta downloads e pegando apenas os PDFs, JPEGs e PNGs
for arquivos in caminho_downloads.iterdir():

    if arquivos.suffix.lower() == ".pdf":

        #Criando a pasta de PDFs caso não exista
        caminho_pasta_pdf = Path.home() / "Documents" / "Meus_PDFs"
        caminho_pasta_pdf.mkdir(parents=True, exist_ok=True)
 
        #Criando um novo caminho e movendo os arquivos
        novo_caminho = caminho_pasta_pdf / arquivos.name
        arquivos.replace(novo_caminho)

        contador_eventos += 1

    elif arquivos.suffix.lower() == ".jpeg" or arquivos.suffix.lower() == ".png":

        #Criando a pasta de IMGs caso não exista
        caminho_pasta_img = Path.home() / "Documents" / "Minhas_imagens"
        caminho_pasta_img.mkdir(parents=True, exist_ok=True)
        
        #Criando um novo caminho e movendo os arquivos
        novo_caminho = caminho_pasta_img / arquivos.name
        arquivos.replace(novo_caminho)

        contador_eventos += 1

#Para verificar se houve arquivos movidos
if contador_eventos == 0:
    print("Não houve arquivos com essas extensões!")
else:
    print("Pastas criadas e arquivos movidos!")