import os
import time
import random

def limpar_console():
    os.system("cls" if os.name == "nt" else "clear")


def main():
    arvore = [
        "        *        ",
        "       ***       ",
        "      *****      ",
        "     *******     ",
        "    *********    ",
        "   ***********   ",
        "  *************  ",
        "       ***       ",
        "       ***       "
    ]

    cores = [
        "\033[31m", "\033[32m", "\033[33m",
        "\033[34m", "\033[35m", "\033[36m"
    ]

    ALT = len(arvore)
    LARG = len(arvore[0])

    # matriz de neve (mesma altura da árvore)
    neve = [[" " for _ in range(LARG)] for _ in range(ALT)]

    while True:
        limpar_console()

        # --- 1. gerar novos flocos no topo ---
        if random.random() < 0.7:
            pos = random.randint(0, LARG - 1)
            neve[0][pos] = "*"  # novo floco

        # --- 2. mover neve para baixo ---
        for linha in range(ALT - 1, 0, -1):
            neve[linha] = neve[linha - 1][:]

        # limpar topo (pois os flocos já foram copiados para baixo)
        neve[0] = [" " for _ in range(LARG)]

        # --- 3. imprimir neve + árvore ---
        for i in range(ALT):
            nova_linha = ""

            for j in range(LARG):
                if neve[i][j] == "*":  
                    # floco de neve branco
                    nova_linha += "\033[37m*\033[0m"
                else:
                    c = arvore[i][j]
                    if c == "*":
                        cor = random.choice(cores)
                        nova_linha += cor + "*" + "\033[0m"
                    else:
                        nova_linha += " "

            print(nova_linha)

        time.sleep(0.1)


if __name__ == "__main__":
    main()
