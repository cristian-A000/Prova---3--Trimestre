import flet as ft

def main(page: ft.Page):
    page.title = "Calculadora TMB"
    page.padding = 20
    page.window_width = 520

    resultado_text = ft.Text(
        "Preencha os campos e clique em CALCULAR",
        size=16,
        weight=ft.FontWeight.BOLD,
    )
    detalhe_text = ft.Text("")

    genero_radio = ft.RadioGroup(
        content=ft.Row(
            [ft.Radio(value="M", label="Masculino"), ft.Radio(value="F", label="Feminino")],
            spacing=30,
        ),
        value="M"
    )

    idade_field = ft.TextField(label="Idade (anos)", hint_text="Ex: 30", width=120, keyboard_type=ft.KeyboardType.NUMBER)
    peso_field = ft.TextField(label="Peso (kg)", hint_text="Ex: 75", width=120, keyboard_type=ft.KeyboardType.NUMBER)
    altura_field = ft.TextField(label="Altura (cm)", hint_text="Ex: 180", width=120, keyboard_type=ft.KeyboardType.NUMBER)

    calcular_btn = ft.FilledButton(
        text="CALCULAR",
        width=200,
        style=ft.ButtonStyle(color=ft.Colors.WHITE),
        bgcolor=ft.Colors.BLUE_600
    )

    form_container = ft.Container(
        content=ft.Column(
            [
                ft.Text("Gênero:", weight=ft.FontWeight.BOLD, size=24),
                ft.Row([genero_radio], alignment=ft.MainAxisAlignment.CENTER),
                ft.Row([idade_field, peso_field, altura_field], spacing=20, alignment=ft.MainAxisAlignment.CENTER),
                ft.Container(height=10),
                ft.Row([calcular_btn], alignment=ft.MainAxisAlignment.CENTER)
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=12
        ),
        alignment=ft.alignment.center,
        width=480
    )

    appbar = ft.AppBar(
        title=ft.Text("🔥 Calculadora TMB", color=ft.Colors.WHITE),
        bgcolor=ft.Colors.BLUE_600,
        actions=[
            ft.IconButton(ft.Icons.REMOVE, on_click=lambda e: page.window_minimize()),
            ft.IconButton(ft.Icons.CROP_SQUARE, on_click=lambda e: page.window_maximize()),
            ft.IconButton(ft.Icons.CLOSE, on_click=lambda e: page.window_close()),
        ]
    )

    def build_result_card():
        return ft.Card(
            content=ft.Container(
                ft.Column(
                    [
                        ft.Text("🔥 Sua Taxa Metabólica Basal é:", size=16, weight=ft.FontWeight.BOLD),
                        ft.Container(height=8),
                        ft.Text(resultado_text.value, size=22, weight=ft.FontWeight.BOLD),
                        ft.Container(height=8),
                        ft.Text(detalhe_text.value),
                    ]
                ),
                padding=20,
                width=440
            ),
            elevation=3,
            color=ft.Colors.BLUE_600
        )

    result_card = build_result_card()

    def atualizar_result_card():
        coluna = result_card.content.content  # acessar a Column dentro do Container
        coluna.controls[2].value = resultado_text.value  # resultado
        coluna.controls[4].value = detalhe_text.value    # detalhe
        page.update()

    def calcular_click(e):
        if not idade_field.value or not peso_field.value or not altura_field.value:
            resultado_text.value = "Erro: Todos os campos devem ser preenchidos!"
            detalhe_text.value = ""
            atualizar_result_card()
            return

        try:
            idade = int(float(idade_field.value.replace(",", ".")))
        except Exception:
            resultado_text.value = "Erro: Idade inválida!"
            detalhe_text.value = ""
            atualizar_result_card()
            return

        try:
            peso = float(peso_field.value.replace(",", ".")) 
        except Exception:
            resultado_text.value = "Erro: Peso inválido!"
            detalhe_text.value = ""
            atualizar_result_card()
            return

        try:
            altura = float(altura_field.value.replace(",", ".")) 
        except Exception:
            resultado_text.value = "Erro: Altura inválida!"
            detalhe_text.value = ""
            atualizar_result_card()
            return

        if idade <= 0 or peso <= 0 or altura <= 0:
            resultado_text.value = "Erro: Valores devem ser maiores que zero!"
            detalhe_text.value = ""
            atualizar_result_card()
            return

        if genero_radio.value == "M":
            tmb = 88.362 + (13.397 * peso) + (4.799 * altura) - (5.677 * idade)
        else:
            tmb = 447.593 + (9.247 * peso) + (3.098 * altura) - (4.330 * idade)

        resultado_text.value = f"{tmb:,.1f} kcal/dia".replace(",", "X").replace(".", ",").replace("X", ".")
        detalhe_text.value = "Este é seu gasto calórico em repouso (Taxa Metabólica Basal)."
        atualizar_result_card()

    calcular_btn.on_click = calcular_click

    page.add(
        appbar,
        ft.Container(height=12),
        ft.Column(
            [
                form_container,
                ft.Container(height=18),
                result_card
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

if __name__ == "__main__":
    ft.app(target=main)
