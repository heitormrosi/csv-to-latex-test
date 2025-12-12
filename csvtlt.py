from csv import reader

def main() -> None:
    # Adquire os dados iniciais.
    title = input("Título: ")
    filepath = input("Caminho do CSV: ")

    latex_text = str()
    with open("latex-test-format.txt") as f:
        latex_text = f.read()
    latex_text = \
            latex_text.split("BEGINOFQUESTIONS")

    # Configura o título.
    latex_text[0] = \
            latex_text[0].replace("Titulo", title)

    # Adiciona as questões do arquivo CSV.
    with open(filepath) as f:
        r = reader(f)
        for line in r:
            question = str()
            question += "\\question "
            question += line[0]
            question += "\n"
            question += "\\begin{choices}\n"
            for alt in line[1:]:
                question += "\\choice "
                question += alt
                question += "\n"
            question += "\\end{choices}\n"

            latex_text.insert(-1, question)

    # Transforma todas as informações da lista em um texto.
    latex_text = \
            "".join(latex_text)

    # Retorna o texto no terminal.
    # O texto é o LaTeX.
    print(latex_text)


if __name__ == "__main__":
    main()
