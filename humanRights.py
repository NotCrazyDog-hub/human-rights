import time
import sys

def digitar(texto, atraso_normal=0.15, atraso_rapido=0.05, atraso_lento=0.3):
    for char in texto:
        if char == "$" and texto.strip("$"):
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(atraso_rapido)
        else:
            sys.stdout.write(char)
            sys.stdout.flush()
            if set(texto) == {"$"}:
                time.sleep(atraso_lento)
            else:
                time.sleep(atraso_normal)
    print()
frase = "Human rights"
for i in range(len(frase)+1):
    nova = frase[:len(frase)-i] + "$"*i
    digitar(nova)
time.sleep(3)
print(r"""
       _______
     /         \
    |  ●     ●  |
    |           |
     \  \___/  /
      `-------'
""")
time.sleep(3)