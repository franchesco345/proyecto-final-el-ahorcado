import random
import flet as ft

#1_Selección aleatoria de palabra desde un archivo .txt. 

def cargar_palabras():
    with open("palabras.txt", "r", encoding="utf-8") as archivo:
        palabras = [linea.strip().upper() for linea in archivo.read().splitlines() if linea.strip()]

    linea_al_azar = random.choice(palabras)
    
    # Separamos la palabra de la pista usando la coma como divisor
    partes = linea_al_azar.split(",")
    
    palabra = partes[0].strip().upper()
    pista = partes[1].strip()
    
    return palabra, pista
#funcion para mostrar el titulo y ventanas
def main(page: ft.Page):
    page.title = "el juego de los condenados"

    page.window.width = 400
    page.window.height = 550
    page.window.resizable = False
    page.bgcolor = ft.Colors.RED

    palabra_elegida, pista_elegida = cargar_palabras()
    estado = {
        "palabra_secreta": palabra_elegida,
        "pista": pista_elegida,
        "caracteres_adivinados": set(),
        "intentos_restantes": 3
    }

    #elementos visuales
    text_titulo = ft.Text(
        "el ahorcado juzgado",
        size=22,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE
    )

    texto_pista = ft.Text(
        f"Pista: {estado['pista']}",
        size=16,
        italic=True,
        color=ft.Colors.GREEN
    )

    texto_palabra = ft.Text(
        " ".join(["_" if l not in estado["caracteres_adivinados"] else l for l in estado["palabra_secreta"]]),
        size=24,
        color=ft.Colors.BLACK,
        weight=ft.FontWeight.BOLD
    )
    
    texto_intentos = ft.Text(
        f"Intentos restantes: {estado['intentos_restantes']}",
        size=16,
        color=ft.Colors.YELLOW
    )

    text_letra = ft.TextField(
        hint_text="Ingresa una letra",
        max_length=1,
        expand=True,
        color=ft.Colors.ORANGE
    )

    #boton inicial
    button_probar = ft.ElevatedButton(content=ft.Text("Probar"))

    #funcion para mostrar cuando es correcto o incorrecto la palabra
    def adivinar(e):
        letra = text_letra.value.upper()
        text_letra.value = ""
        
        if not letra or letra in estado["caracteres_adivinados"]:
            return

        estado["caracteres_adivinados"].add(letra)

        if letra not in estado["palabra_secreta"]:
            estado["intentos_restantes"] -= 1

        # Actualizar textos en la pantalla
        texto_palabra.value = " ".join(["_" if l not in estado["caracteres_adivinados"] else l for l in estado["palabra_secreta"]])
        texto_intentos.value = f"Intentos restantes: {estado['intentos_restantes']}"
        
        # Verificar fin del juego
        if estado["intentos_restantes"] <= 0:
            texto_intentos.value = f"¡Perdiste! Era: {estado['palabra_secreta']}"
            text_letra.disabled = True
            button_probar.disabled = True
        elif "_" not in texto_palabra.value:
            texto_intentos.value = "¡Ganaste eres un pro!"
            text_letra.disabled = True
            button_probar.disabled = True

        page.update()

    #modo para poder escribir la letra
    button_probar.on_click = adivinar
    fila_input = ft.Row(controls=[text_letra, button_probar])

    # modo para ordenar las clases en una columna
    page.add(
        ft.Column(
            controls=[text_titulo,texto_pista, texto_palabra, texto_intentos, fila_input],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

#comando para iniciar el juego
if __name__ == "__main__":
    ft.run(main)
