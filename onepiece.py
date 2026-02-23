import flet as ft


def main(page: ft.Page):
    def mostrar_mensagem(e):
        page.add(
            ft.Text("Eu vou ser o rei dos piratas.")
        )
    page.add(
        ft.Text("Olá meu nome é Monkey D.Luffy!"),
        ft.Image(
            src="images/Monkey.webp",
            width=250,
            height=250
        ),
        def mostrar_image(e):
        page.add(
            ft.Image(
                src="images/luffy.jpg",
                width=300,
                height=300
            ),
            ft.Text("Eu vou ser o rei dos piratas.")
        )

        ft.Button(
            content="Clique Aqui",
            on_click=mostrar_mensagem
        )

    )


ft.run(main)
