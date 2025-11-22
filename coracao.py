import os
import time
import random

def limpar_console():
    os.system("cls" if os.name == "nt" else "clear")


def main():
    arvore = [
"      ******      ******      ",
"    **********  **********    ",
"  **************************  ",
" **************************** ",
"******************************",
"******************************",
" **************************** ",
"  **************************  ",
"   ***********************    ",
"    *********************     ",
"      *****************       ",
"        *************         ",
"          *********           ",
"            *****             ",
"             ***              ",
"              *               ",



    ]

    cores = [
        "\033[31m", "\033[32m", "\033[33m",
        "\033[34m", "\033[35m", "\033[36m"
    ]

    ALT = len(arvore)
    LARG = len(arvore[0])
    neve = [[" " for _ in range(LARG)] for _ in range(ALT)]
    floco = "♥"  # coração ASCII compatível

    while True:
        limpar_console()

        # gerar novos flocos no topo
        if random.random() < 0.6:
            pos = random.randint(0, LARG - 1)
            neve[0][pos] = floco

        # mover neve para baixo
        for linha in range(ALT - 1, 0, -1):
            neve[linha] = neve[linha - 1][:]

        neve[0] = [" " for _ in range(LARG)]

        # imprimir neve + árvore
        for i in range(ALT):
            linha_out = ""
            for j in range(LARG):
                if neve[i][j] == floco:
                    linha_out += "\033[31m♥\033[0m"  # coração vermelho
                else:
                    c = arvore[i][j]
                    if c == "*":
                        cor = random.choice(cores)
                        linha_out += cor + "*" + "\033[0m"
                    else:
                        linha_out += " "
            print(linha_out)

        time.sleep(0.12)


if __name__ == "__main__":
    main()
