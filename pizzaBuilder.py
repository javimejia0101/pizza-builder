import flet as ft

def main(page: ft.Page):
    page.title = "Pizza Builder"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.height = 800
    page.bgcolor = ft.Colors.BLACK

    def changeToppings(e):
        jamonBaseImage.visible = jamonSwitch.value
        pepperoniBaseImage.visible = pepperoniSwitch.value
        pinaBaseImage.visible = pinaSwitch.value
        page.update()

    pizzaBaseImage = ft.Image(src="images/pizza.png", width=300, height=300)

    jamonBaseImage = ft.Image(src="images/jamon.png",width=260, height=260, visible=False, left=20, top=20)

    pepperoniBaseImage = ft.Image(
        src="images/pepperoni.png", width=150, height=150,visible=False, left=75,  top=75)

    pinaBaseImage = ft.Image(
        src="images/piña.png",  width=140,  height=140,    visible=False,    left=60,     top=50 )
    
    areaDeLaPizza = ft.Stack(  width=300, height=300, controls=[     pizzaBaseImage,      jamonBaseImage,    pepperoniBaseImage,     pinaBaseImage     ]
    )
    jamonSwitch = ft.Switch(label="Jamón", on_change=changeToppings)
    pepperoniSwitch = ft.Switch(label="Pepperoni", on_change=changeToppings)
    pinaSwitch = ft.Switch(label="Piña", on_change=changeToppings)

    page.add(
        areaDeLaPizza,
        jamonSwitch,
        pepperoniSwitch,
        pinaSwitch
    )

ft.app(target=main, assets_dir="assets")