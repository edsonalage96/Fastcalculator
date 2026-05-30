import reflex as rx

class EstadoCalculadora(rx.State):
    """Gere os dados, a seguranca matematica e o bloco de notas da aplicacao."""
    expressao: str = ""
    historico: list[str] = []

    def pressionar_botao(self, valor: str):
        if self.expressao == "Erro":
            self.expressao = ""
        self.expressao += valor

    def limpar(self):
        self.expressao = ""

    def apagar_ultimo(self):
        if self.expressao and self.expressao != "Erro":
            self.expressao = self.expressao[:-1]

    def calcular(self):
        if not self.expressao or self.expressao == "Erro":
            return
        try:
            expressao_limpa = self.expressao.replace("x", "*").replace("÷", "/")
            caracteres_validos = set("0123456789+-*/.")
            if not set(expressao_limpa).issubset(caracteres_validos):
                raise ValueError("Invalido")
            resultado = str(eval(expressao_limpa, {"__builtins__": None}, {}))
            self.historico.append(f"{self.expressao} = {resultado}")
            self.expressao = resultado
        except Exception:
            self.expressao = "Erro"

    def limpar_bloco_notas(self):
        self.historico = []

def criar_botao(texto: str, acao, cor: str = "gray") -> rx.Component:
    return rx.button(texto, on_click=acao, width="60px", height="60px", font_size="1.4em", color_scheme=cor, border_radius="10px")

def index() -> rx.Component:
    return rx.center(
        rx.hstack(
            # --- PAINEL ESQUERDO: CALCULADORA ---
            rx.vstack(
                rx.heading("FastCalculator", font_size="1.8em", color="#2d3748", margin_bottom="10px"),
                rx.input(value=EstadoCalculadora.expressao, is_read_only=True, text_align="right", font_size="1.8em", width="260px", height="60px", background_color="#edf2f7", border_color="#cbd5e0", border_width="2px", border_radius="10px", padding="10px", margin_bottom="10px"),
                rx.grid(
                    criar_botao("C", EstadoCalculadora.limpar, cor="red"),
                    criar_botao("<-", EstadoCalculadora.apagar_ultimo, cor="amber"),
                    criar_botao("÷", lambda: EstadoCalculadora.pressionar_botao("÷"), cor="blue"),
                    criar_botao("x", lambda: EstadoCalculadora.pressionar_botao("x"), cor="blue"),
                    criar_botao("7", lambda: EstadoCalculadora.pressionar_botao("7")),
                    criar_botao("8", lambda: EstadoCalculadora.pressionar_botao("8")),
                    criar_botao("9", lambda: EstadoCalculadora.pressionar_botao("9")),
                    criar_botao("-", lambda: EstadoCalculadora.pressionar_botao("-"), cor="blue"),
                    criar_botao("4", lambda: EstadoCalculadora.pressionar_botao("4")),
                    criar_botao("5", lambda: EstadoCalculadora.pressionar_botao("5")),
                    criar_botao("6", lambda: EstadoCalculadora.pressionar_botao("6")),
                    criar_botao("+", lambda: EstadoCalculadora.pressionar_botao("+"), cor="blue"),
                    criar_botao("1", lambda: EstadoCalculadora.pressionar_botao("1")),
                    criar_botao("2", lambda: EstadoCalculadora.pressionar_botao("2")),
                    criar_botao("3", lambda: EstadoCalculadora.pressionar_botao("3")),
                    criar_botao("=", EstadoCalculadora.calcular, cor="green"),
                    criar_botao("0", lambda: EstadoCalculadora.pressionar_botao("0")),
                    criar_botao(".", lambda: EstadoCalculadora.pressionar_botao(".")),
                    columns="4", spacing="3"
                ),
                padding="25px", border_radius="20px", background_color="white", box_shadow="0px 10px 25px rgba(0,0,0,0.1)"
            ),
            # --- PAINEL DIREITO: BLOCO DE NOTAS ---
            rx.vstack(
                rx.hstack(
                    rx.heading("Bloco de Notas", font_size="1.4em", color="#4a5568"),
                    rx.button("Limpar", on_click=EstadoCalculadora.limpar_bloco_notas, size="1", color_scheme="gray"),
                    width="100%", justify="between", margin_bottom="10px"
                ),
                rx.scroll_area(
                    rx.vstack(
                        rx.foreach(EstadoCalculadora.historico, lambda op: rx.text(op, font_family="monospace", font_size="1.1em", color="#2d3748", border_bottom="1px dashed #e2e8f0", padding_y="5px", width="100%")),
                        align_items="start", width="100%"
                    ),
                    width="240px", height="320px", background_color="#fffaf0", border_radius="10px", padding="15px", border="1px solid #fbd38d"
                ),
                padding="25px", border_radius="20px", background_color="white", box_shadow="0px 10px 25px rgba(0,0,0,0.1)", height="435px"
            ),
            spacing="5"
        ),
        height="100vh", background_color="#f7fafc"
    )

app = rx.App()
app.add_page(index)
