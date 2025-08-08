import os
import datetime
import ffmpeg

# Funções de gravação de áudio (implementação básica)
def salvar_audio(data, usuario=None, canal=False):
    pasta = "gravacoes/canal" if canal else f"gravacoes/usuarios/{usuario}"
    if not os.path.exists(pasta):
        os.makedirs(pasta)
    nome_arquivo = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    caminho = os.path.join(pasta, f"{nome_arquivo}.wav")
    with open(caminho, "wb") as f:
        f.write(data)
    return caminho
