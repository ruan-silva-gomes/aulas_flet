import flet as ft
import random


def main(page: ft.Page):
    page.bgcolor = "WHITE"
    page.title = "Jogo de Escolha"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # Lista de animais (Nome e Caminho da Imagem)
    # Certifique-se de que as imagens existam na sua pasta /images
    animais = [
        {"nome": "Cachorro", "path": "images/cachorro.jpg"},
        {"nome": "Gato", "path": "images/GATOS.jpg"},
        {"nome": "Leão", "path": "images/leao.jpg"},
        {"nome": "Pássaro", "path": "images/passaro.webp"},
    ]

    # Variáveis de estado do jogo
    item_alvo = random.choice(animais)
    containers_opcoes = []

    # Texto de instrução
    mensagem = ft.Text(
        f"Onde está o {item_alvo['nome']}?",
        size=24,
        color=ft.Colors.BLACK,
        weight="bold",
        text_align=ft.TextAlign.CENTER
    )

    feedback = ft.Text("", size=20)

    def jogar(e):
        nonlocal item_alvo
        escolha = e.control.data  # Pegamos o nome do animal que guardamos no 'data'

        # Desabilita todos os cliques após a escolha
        for c in containers_opcoes:
            c.on_click = None

        if escolha == item_alvo['nome']:
            e.control.bgcolor = ft.Colors.GREEN_200
            e.control.content.value = "❤️"
            e.control.content.size = 40
            feedback.value = "Parabéns😁! Você acertou."
            feedback.color = ft.Colors.GREEN
        else:
            e.control.bgcolor = ft.Colors.RED_200
            e.control.content.value = "😿"
            e.control.content.size = 40
            feedback.value = f"Ops! Era o {item_alvo['nome']}."
            feedback.color = ft.Colors.RED

        e.control.image.opacity = 0.3
        btn_jogar_novamente.visible = True
        page.update()

    def reiniciar(e):
        nonlocal item_alvo
        item_alvo = random.choice(animais)
        mensagem.value = f"Onde está o {item_alvo['nome']}?"
        feedback.value = ""
        btn_jogar_novamente.visible = False

        # Limpa e reconstrói a linha de imagens
        linha_opcoes.controls.clear()
        containers_opcoes.clear()
        criar_opcoes()
        page.update()

    def criar_opcoes():
        # Embaralha a lista para as posições mudarem sempre
        random.shuffle(animais)
        for animal in animais:
            container = ft.Container(
                # Texto invisível para lógica
                content=ft.Text(animal["nome"], size=0),
                # Guardamos o nome aqui para conferir depois
                data=animal["nome"],
                image=ft.DecorationImage(
                    src=animal["path"],
                    fit=ft.BoxFit.COVER
                ),
                width=120,
                height=120,
                bgcolor=ft.Colors.GREY_200,
                border_radius=10,
                alignment=ft.Alignment(0, 0),
                ink=True,
                on_click=jogar
            )
            containers_opcoes.append(container)
            linha_opcoes.controls.append(container)

    linha_opcoes = ft.Row(alignment=ft.MainAxisAlignment.CENTER, wrap=True)

    btn_jogar_novamente = ft.ElevatedButton(
        "Jogar Novamente",
        on_click=reiniciar,
        visible=False
    )

    # Inicia o jogo pela primeira vez
    criar_opcoes()

    page.add(
        mensagem,
        linha_opcoes,
        feedback,
        btn_jogar_novamente
    )


ft.app(target=main)
