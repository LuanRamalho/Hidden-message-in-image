from PIL import Image

# Abre a imagem. Substitua 'bird.jpg' pelo nome do seu arquivo de imagem.
img = Image.open("bird.jpg")

# Obtém uma lista de dados de pixels (cada elemento é uma tupla RGB).
pixels = list(img.getdata())

# Itera sobre os primeiros 8 pixels (pixels[:8]).
# Para cada pixel 'p', ele pega o primeiro componente de cor (p[0])
# e executa uma operação AND bit-a-bit com 1 (& 1) para obter o LSB.
# O LSB é o bit que determina se o número é par (LSB=0) ou ímpar (LSB=1).
bits = [p[0] & 1 for p in pixels[:8]]

# Converte cada bit (que é um inteiro 0 ou 1) em string e os junta.
msg = "".join(str(b) for b in bits)

print("Hidden bits:", msg)

input()