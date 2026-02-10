import turtle, pandas as pd

# Criando um novo objeto chamado screen usando a classe turtle.Screen
screen = turtle.Screen()
# Nomeando o título do objeto usando o método .title
screen.title("U.S. States Game")
image = "blank_states_img.gif"

# Adicionando uma nova forma ao objeto passando o caminho da imagem como parâmetro, permitindo que 
# usemos a imagem como a forma do objeto
screen.addshape(image)
turtle.shape(image)

df = pd.read_csv("50_states.csv")
# Cria uma variável para armazenar todos os estados do dataframe que por sua vez foram armazenados
# em uma lista
all_states = df.state.to_list()

correct_answers = []
score = 0

while score < 50:

    # Armazena a resposta cedida através de uma caixa pop-up, criada pelo método .textinput() do
    # objeto screen, dentro da variável. Dentro do método, se passa os parâmetros title e prompt para
    # colocar título na caixa e o prompt para colocar a pergunta.
    answer_state = (screen.textinput(title=f"{len(correct_answers)}/50 States correct", prompt= "What´s another state´s name?"))
    
    # Caso a resposta do usuário seja exit, será criado uma lista vazia dos estados que faltaram
    # adivinhar, em seguida será feito um loop for de cada estado dentro da lista de todos os estados
    # do jogo e depois será feito um if para verificar se o estado iterado não estiver dentro das
    # respostas corretas até o momento. Caso o estado não esteja, esse mesmo estado será adicionado
    # no final da lista missing_states que armazenará os estados que faltaram.

    if answer_state == "Exit":
        missing_states = []
        for state in all_states:
            if state not in correct_answers:
                missing_states.append(state)
        # Criando um dataframe para armazenar a lista de estados que não foram adivinhados
        # na tentativa do usuário
        df_arquivo = pd.DataFrame(missing_states)
        # Criando um arquivo csv a partir do dataframe acima
        df_arquivo.to_csv('Missing_states.csv')
        break
    if answer_state is None:
        break

    state_capt = answer_state.title()

    # Verifica se o input do usuário está presente nos valores da coluna states e se ele não
    # está presente nas respostas corretas, ou seja, se ele não se repete
    if state_capt in df["state"].values and state_capt not in correct_answers:
        # cria um outro dataframe para o estado que trouxe correspondencia do dataframe original
        # e também cria variáveis que buscam as coordenadas do valor do novo dataframe.
        state = df[df["state"] == state_capt]
        x = int(state["x"])
        y = int(state["y"])

        # Cria um objeto turtle que irá escrever o nome do estado
        writer = turtle.Turtle()

        # Deixa o objeto invisível
        writer.hideturtle()

        # Levanta a caneta do objeto
        writer.penup()

        # Direciona o objeto para as coordenadas baseadas nos valores das variáveis x e y
        writer.goto(x, y)

        # Escreve o nome do estado
        writer.write(state_capt, align="center", font=("Arial", 10, "normal"))

        # Adiciona o input do usuário no final da lista de respostas certas
        correct_answers.append(state_capt)

        score += 1

        print(correct_answers)

    else:
        print("Unvalid or already guessed state")

# Mantem a tela aberta
turtle.mainloop()
