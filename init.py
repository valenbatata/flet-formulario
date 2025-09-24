# Importamos Flet
import flet as ft
# Importamos FPDF
from fpdf import FPDF


# Creamos una clase para el formulario
class FormularioApp:
    def __init__(self):
        # Solo definimos los controles aquí (sin usar self.page todavía)
        self.nombre = ft.TextField(label="Nombre", width=300)
        self.correo = ft.TextField(label="Correo", width=300)
        self.apellido = ft.TextField(label="Apellido", width=300)

        # Dropdown con opciones
        self.trabajo_dropdown = ft.Dropdown(
            label="¿A qué trabajo quiere postular?",
            width=300,
            options=[
                ft.dropdown.Option("Desarrollador Backend"),
                ft.dropdown.Option("Desarrollador Frontend"),
                ft.dropdown.Option("Diseñador UX/UI"),
                ft.dropdown.Option("Data Analyst"),
                ft.dropdown.Option("QA Tester"),
            ],
        )

        # Texto donde se mostrará el resultado
        self.resultado = ft.Text(value="", size=16)

        # Botón para enviar
        self.enviar_btn = ft.ElevatedButton("Enviar", on_click=self.enviar_click)

    # Función principal que arma la interfaz
    def main(self, page: ft.Page):
        self.page = page
        self.page.title = "Formulario de Postulación"
        self.page.vertical_alignment = ft.MainAxisAlignment.START
        self.page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        self.page.bgcolor = "gray"
        self.page.textcolor = "white"
        self.page.padding = 50

        # Agregamos todos los elementos a la página en una columna
        self.page.add(
            ft.Column(
                controls=[
                    self.nombre,
                    self.apellido,
                    self.correo,
                    self.trabajo_dropdown,
                    self.enviar_btn,
                    self.resultado,
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )

    # Función que se ejecuta cuando se presiona el botón "Enviar"
    def enviar_click(self, e):
        self.resultado.value = f"Has postulado a: {self.trabajo_dropdown.value}"
        self.resultado.update()


# Arrancamos la aplicación en el navegador
if __name__ == "__main__":
    app = FormularioApp()
    ft.app(target=app.main, view=ft.WEB_BROWSER)

    # Creamos el PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt="Formulario de Postulación", ln=1, align="C")
    pdf.cell(200, 10, txt="Nombre: " + app.nombre.value, ln=1, align="L")
    pdf.cell(200, 10, txt="Correo: " + app.correo.value, ln=1, align="L")
    pdf.cell(200, 10, txt="Apellido: " + app.apellido.value, ln=1, align="L")
    pdf.cell(200, 10, txt="Trabajo deseado: " + app.trabajo_dropdown.value, ln=1, align="L")
    # Guardar PDF en archivo
    pdf.output("postulacion.pdf")

    # Abrir PDF en navegador
    import webbrowser

    webbrowser.open("postulacion.pdf")