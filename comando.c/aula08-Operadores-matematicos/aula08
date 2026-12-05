from manim import *
import random
import numpy as np
import struct

config.background_color = "#1E1E1E"
MarkupText.set_default(font = "Manrope")
Text.set_default(font = "Manrope")
Circumscribe.set_default(color=WHITE)
Indicate.set_default(color="#AA77C7")
ROXO = "#AA77C7"

ESPERA = 3           
LARGURA_ZOOM = 9.5    
FONTE_CODIGO = "DejaVu Sans Mono"
 
FUNDO_CARD = {ROXO: "#8728BE", BLUE: BLUE}
 
OPERADORES_ARIT = [
    ("Adição", "+", ROXO,
     "Soma dois valores.\nFunciona como na\nmatemática.", "5 + 3 = 8"),
    ("Subtração", "-", BLUE,
     "Subtrai o segundo valor\ndo primeiro. Também como\nna matemática.", "5 - 3 = 2"),
    ("Multiplicação", "*", ROXO,
     "Multiplica dois valores\nusando o asterisco (*).", "5 * 3 = 15"),
    ("Divisão", "/", BLUE,
     "Divide o primeiro valor\npelo segundo usando\na barra (/).", "6 / 3 = 2"),
]


LOGO_PATH = "assets/icon_c.png"
 
OPERADORES = [
    "+", "-", "*", "/", "%", "++", "--", "==", "!=", "<", ">", "<=", ">=",
    "&&", "||", "!", "=", "+=", "-=", "&", "|", "^"
]
CORES = [WHITE]
 
RAIO_LIVRE = 2.5 # distância mínima do centro depois que a logo aparece
N_CENTRAIS = 4 # quantos operadores nascem no meio e precisam sair do caminho
PAD = 0.6 # folga mínima entre os operadores (em unidades do Manim)
LIM_X, LIM_Y = 6.9, 3.8 # limites da tela para as bordas dos operadores

 
def criar_coluna(titulo, simbolo, cor):
    fundo = FUNDO_CARD[cor]
 
    painel = RoundedRectangle(
        corner_radius=0.2, width=2.5, height=5.8,
        fill_color=fundo, fill_opacity=0.1,
        stroke_color=cor, stroke_width=2,
    )
    texto = Text(titulo, font_size=24, color=WHITE, line_spacing=0.9)
    if texto.width > 2.1:
        texto.scale_to_fit_width(2.1)
    texto.move_to(painel.get_top() + DOWN * 0.95)
 
    cartao = RoundedRectangle(
        corner_radius=0.2, width=1.9, height=3.1,
        fill_color=fundo, fill_opacity=0.35,
        stroke_color=cor, stroke_width=2,
    )
    cartao.move_to(painel.get_bottom() + UP * (0.35 + 1.55))
 
    simb = Text(simbolo, font_size=110, weight=BOLD, color=WHITE).move_to(cartao)
    return VGroup(painel, texto, cartao, simb)
 
 
def esmaecer(coluna, fator):
    """Cópia da coluna com todas as opacidades multiplicadas por `fator`.
    (set_opacity(1) deixaria os cards translúcidos totalmente opacos.)"""
    copia = coluna.copy()
    for m in copia.family_members_with_points():
        m.set_fill(opacity=m.get_fill_opacity() * fator)
        m.set_stroke(opacity=m.get_stroke_opacity() * fator)
    return copia
 
 
def criar_descricao(nome, explicacao, exemplo, cor):
    t_nome = Text(nome.replace("\n", " "), font_size=34, weight=BOLD, color=cor)
    t_exp = Text(explicacao, font_size=26, line_spacing=0.9, color=WHITE)
    t_ex = Text(exemplo, font=FONTE_CODIGO, font_size=30, color=YELLOW)
    texto = VGroup(t_nome, t_exp, t_ex).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    if texto.width > 4.4:
        texto.scale_to_fit_width(4.4)
    fundo = SurroundingRectangle(
        texto, buff=0.3, corner_radius=0.15,
        stroke_color=cor, stroke_width=2,
        fill_color="#1E1E1E", fill_opacity=0.95,   # cor do fundo do vídeo
    )
    return VGroup(fundo, texto).set_z_index(5)

def codigoComando(codeMedia: str, show_background=False):
    if not isinstance(codeMedia, str):
        raise TypeError("Passe uma string (o código ) como parâmetro")

    code = Code(
            code_string=codeMedia, 
            language="c",
            formatter_style="material",
            add_line_numbers=False,
            background="rectangle", 
            background_config={
                "fill_opacity": 0,
                "stroke_width": 0 if not show_background else 1
                }
        )
    code.scale(0.8)
    return code

def criaCapitulo(cena: Scene, titulo: Text, numero=1, comFade=False, duracao=1.2):
    # Esmaece o que já está na tela
    if cena.mobjects:
        cena.play(*[obj.animate.set_opacity(0) for obj in cena.mobjects])
 
    ntext = Text(
        f"Capítulo {numero}",
        color=WHITE,
        font="Segoe UI",
        weight=THIN,
        font_size=80
    ).scale(0.5)
 
    grupoCompleto = VGroup(ntext, titulo)
    grupoCompleto.arrange(DOWN, buff=0.25)
    grupoCompleto.center()
 
    if comFade:
        # Entrada e saída com a MESMA duração, o mesmo espaçamento entre os
        # dois textos e o mesmo tipo de curva (sem rate_func exagerado)
        anim = LaggedStart(
            FadeIn(ntext, shift=UP * 0.3),
            FadeIn(titulo, shift=UP * 0.3),
            lag_ratio=0.4,
            run_time=duracao,
        )
        animR = LaggedStart(
            FadeOut(titulo, shift=DOWN * 0.3),
            FadeOut(ntext, shift=DOWN * 0.3),
            lag_ratio=0.4,
            run_time=duracao,
        )
 
        cena.play(anim)
    else:
        # Número e título aparecem de uma vez, um depois do outro
        animR = AnimationGroup(FadeOut(titulo), FadeOut(ntext), run_time=duracao)
 
        cena.add(ntext)
        cena.wait(0.6)
        cena.add(titulo)
        cena.wait(0.3)
 
    cena.wait()
    cena.play(animR)
    cena.remove(grupoCompleto)
 
    # Traz de volta o que estava na tela
    if cena.mobjects:
        cena.play(*[obj.animate.set_opacity(1) for obj in cena.mobjects])
 
    cena.wait()


def get_highlight(code_obj : Code, line_index : int, color=WHITE, opacity=0.3, fill_screen = True, highlight_text_only = False) -> Rectangle:
    total_lines = len(code_obj.code_lines)
    
    anchorY = code_obj.code_lines[0].get_y()
    
    centerY = code_obj.background.get_y()
    
    mid_index = (total_lines - 1) / 2.0
    
    if mid_index != 0:
        true_step = (anchorY - centerY) / mid_index
    else:
        true_step = code_obj.code_lines.height
    
    highlight = Rectangle(
        #mesma da linha específica
        width=50 if fill_screen else (code_obj.background.width - 0.2 if not highlight_text_only else code_obj.code_lines[line_index].width + 0.05),
        height=true_step,
        color=color,
        fill_opacity=opacity,
        stroke_width=0
    )
    #Movendo rect para linha específica e ajustando fator de escala
    actual_y = anchorY - (line_index * true_step)
    
    highlight.set_y(actual_y)
    highlight.set_x(code_obj.code_lines[line_index].get_x())
    highlight.set_z_index(0.5) 
    
    return highlight
 
 
def colide(a, b):
    """a e b = (x, y, meia_largura, meia_altura). True se estiverem sobrepostos
    ou mais perto do que PAD."""
    return (abs(a[0] - b[0]) < a[2] + b[2] + PAD
            and abs(a[1] - b[1]) < a[3] + b[3] + PAD)
 
 
def sortear_final(rng, hw, hh, ocupadas):
    """Posição final de um operador: fora da área da logo, dentro da tela e
    sem encostar em nenhum outro."""
    for _ in range(5000):
        x = rng.uniform(-LIM_X + hw, LIM_X - hw)
        y = rng.uniform(-LIM_Y + hh, LIM_Y - hh)
        if np.hypot(x, y) < RAIO_LIVRE:
            continue
        caixa = (x, y, hw, hh)
        if not any(colide(caixa, o) for o in ocupadas):
            return caixa
    raise RuntimeError("Não coube")
 
 
def trajeto_livre(i, ini_i, fim_i, inicio, final, tamanhos):
    """True se o operador i, indo de ini_i até fim_i, nunca encosta em nenhum
    outro (que também pode estar em movimento) durante todo o trajeto."""
    n = len(tamanhos)
    ps = np.linspace(0, 1, 16)[:, None]                       # (16, 1)
    ini = np.array([inicio[j] for j in range(n)])             # (n, 2)
    fim = np.array([final[j] for j in range(n)])              # (n, 2)
    meias = np.array(tamanhos) / 2                            # (n, 2)
 
    a = ini_i + ps * (fim_i - ini_i)                          # (16, 2)
    b = ini[None, :, :] + ps[:, :, None] * (fim - ini)[None]  # (16, n, 2)
    dist = np.abs(a[:, None, :] - b)                          # (16, n, 2)
    limite = meias[i] + meias + PAD                           # (n, 2)
    bate = np.all(dist < limite[None], axis=2)                # (16, n)
    bate[:, i] = False
    return not bate.any()
 
 
def tentar_layout(rng, tamanhos):
    n = len(tamanhos)
 
    # 1) Posições finais (todas espalhadas e sem sobreposição)
    final, ocupadas = {}, []
    for i in range(n):
        hw, hh = tamanhos[i][0] / 2, tamanhos[i][1] / 2
        x, y, _, _ = sortear_final(rng, hw, hh, ocupadas)
        final[i] = np.array([x, y])
        ocupadas.append((x, y, hw, hh))
 
    # 2) Alguns operadores (dos mais próximos da logo) nascem no centro e
    # caminham em linha reta até a posição final
    inicio = {i: final[i].copy() for i in range(n)}
    candidatos = sorted(range(n), key=lambda i: np.hypot(*final[i]))[: N_CENTRAIS * 3]
    rng.shuffle(candidatos)
 
    moveis = []
    for i in candidatos:
        if len(moveis) == N_CENTRAIS:
            break
        ang_final = np.arctan2(final[i][1], final[i][0])
        for _ in range(300):
            ang = ang_final + np.radians(rng.uniform(-35, 35))
            r0 = rng.uniform(0.2, 2.2)
            ini_i = r0 * np.array([np.cos(ang), np.sin(ang)])
            if trajeto_livre(i, ini_i, final[i], inicio, final, tamanhos):
                inicio[i] = ini_i
                moveis.append(i)
                break
 
    if len(moveis) < N_CENTRAIS:
        raise RuntimeError("Poucos operadores no centro")
    return inicio, final, moveis
 
 
def calcular_layout(rng, tamanhos):
    """tamanhos = [(largura, altura), ...]. Devolve a posição inicial e a final
    de cada operador e a lista dos que se movem quando a logo aparece."""
    for _ in range(200):
        try:
            return tentar_layout(rng, tamanhos)
        except RuntimeError:
            continue
    raise RuntimeError("Não foi possível organizar: diminua PAD ou o número de operadores.")
 
 
def criar_logo():
    if LOGO_PATH:
        return ImageMobject(LOGO_PATH).scale_to_fit_height(3.2)
 
    hexagono = RegularPolygon(
        n=6, start_angle=PI / 2, radius=1.7,
        fill_color="#00599C", fill_opacity=1, stroke_width=0,
    )
    hexagono.set_sheen(0.35, UL)
    letra_c = Arc(
        radius=0.8, start_angle=PI / 5, angle=TAU - 2 * PI / 5,
        stroke_width=34, color=WHITE,
    )
    return VGroup(hexagono, letra_c)

class AulaCompleta(MovingCameraScene):
    def construct(self):

        Maquina.construct(self)
        Operadores.construct(self)
        Capitulo1.construct(self)
        OperadoresAritmeticos.construct(self)
        OperadoresFlutuantes.construct(self)
        Exemplo.construct(self)
        ExCodigos.construct(self)
        DivisaoZero.construct(self)
        CodDivZero.construct(self)
        FloatDouble.construct(self)
        Arredondamento.construct(self)
        Background.construct(self)
        Dizima.construct(self)
        FloatPrecision.construct(self)
        Escalonamento.construct(self)
        Modulo.construct(self)
        Unarios.construct(self)
        Capitulo2.construct(self)
        Atribuir.construct(self)
        Incrementar.construct(self)

        OperadorDeIncremento.construct(self)
        OperadorAritmeticoAtribuicao.construct(self)
        OrdemDePrecedencia.construct(self)
        RegrasDePrecedencia.construct(self)
        Exemplos.construct(self)
        OrdemPrecedenciaOperadores.construct(self)
        BibliotecaMath.construct(self)
        Finalizacao.construct(self)


class OperadoresFlutuantes(Scene):
    def construct(self):
        rng = random.Random(7)
 
        # Cria os textos primeiro para saber o tamanho real de cada um
        operadores = [
            Text(
                simbolo,
                weight=BOLD,
                font_size=rng.choice([48, 56, 64, 72]),
                color=CORES[i % len(CORES)],
                disable_ligatures=True,
            )
            for i, simbolo in enumerate(OPERADORES)
        ]
        tamanhos = [(op.width, op.height) for op in operadores]
        inicio, final, moveis = calcular_layout(rng, tamanhos)
 
        # --- Operadores aparecem um por vez (e ficam parados) ---
        for i, op in enumerate(operadores):
            op.move_to([inicio[i][0], inicio[i][1], 0])
            self.play(FadeIn(op, scale=0.3), run_time=0.25)
 
        self.wait(2)
 
        # --- Logo aparece e só os operadores do centro abrem espaço ---
        movimentos = [
            operadores[i].animate.move_to([final[i][0], final[i][1], 0])
            for i in moveis
        ]
        logo = criar_logo().set_z_index(10)
        self.play(*movimentos, FadeIn(logo, scale=0.2), run_time=1.8)
        self.wait()

        self.play(*[FadeOut(op) for op in operadores], run_time=1)
        self.play(logo.animate.shift(LEFT*4))
        opm = Text("• Operações matemáticas\n    básicas").scale(0.8)
        t1 = Text("- Soma").scale(0.7)
        t2 = Text("- Subtração").scale(0.7)
        etc = Text("• ...").scale(0.7)
        etc[1:4].scale(2.5).shift(RIGHT*0.2)
        g = VGroup(opm, t1, t2, etc).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(logo, RIGHT, buff=1.5)
        t1t2 = VGroup(t1, t2).shift(RIGHT)
        self.play(Write(opm))
        self.play(Write(t1))
        self.play(Write(t2))
        self.play(Write(etc))
        self.wait()
        self.play(FadeOut(*self.mobjects))

        
class Operadores(Scene):
    def construct(self):
        titulo = MarkupText("Operadores", font_size=70, color=ROXO, weight=BOLD).scale(0.8)
        self.play(FadeIn(titulo))
        # sub1 = MarkupText("- Aritméticos")
        # sub2 = MarkupText("- Atribuição")
        # sub3 = MarkupText("- Relacional")
        #grupoSub = VGroup(sub1, sub2, sub3).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        #sub2.shift(DOWN*0.08)
        itens = ["Aritméticos", "Atribuição", "Relacional"]
        linhas = VGroup()
        for texto in itens:
            linhas.add(
                VGroup(Dot(), Text(texto)).arrange(RIGHT, buff=0.3)
            )
        linhas.arrange(DOWN, aligned_edge=LEFT, buff=0.5)
        #self.play(Write(linhas))
        tituloc = titulo.copy()
        grupoTexto = VGroup(tituloc, linhas).arrange(DOWN, buff=0.6).move_to(ORIGIN)
        linhas[1].shift(DOWN*0.05)
        self.wait()
        self.play(titulo.animate.move_to(tituloc))
        #self.play(Write(linhas))
        for linha in linhas:
            self.play(Write(linha))
            self.wait(0.6)

        self.play(FadeOut(*self.mobjects))


class Capitulo1(Scene):
    def construct(self):
        titulo = Text("Operadores Aritméticos", weight=BOLD, t2c={"Operadores":"#AA77C7"}, font_size = 100).scale(0.6)
        descr = Text("", weight=BOLD, font_size = 100).scale(0.3)
        criaCapitulo(self, titulo, 1, comFade=True)   
        #self.play(FadeOut(*self.mobjects))


class Exemplo(Scene):
    def construct(self):
        operacao = Text("7 / 2 = ", font_size=70).scale(0.9)
        resultado = Text("?", font_size=70, color=ROXO).next_to(operacao, RIGHT).scale(1.1).scale(0.9)
        grupo = VGroup(operacao, resultado).move_to(ORIGIN)
        self.play(Write(operacao))
        self.wait()
        self.play(FadeIn(resultado))
        n = Text("3.5", font_size=70, color=ROXO).next_to(operacao, RIGHT).scale(0.9)
        
        self.wait()
        self.play(ReplacementTransform(resultado, n))
        self.wait()
        grupo = VGroup(operacao, n)
        #depende = Text("Depende", font_size=70, color=ROXO).next_to(grupo, UP, buff=0.4).scale(0.9)
        x = Cross(n, color=RED, stroke_width=3)
        self.play(Write(x))
        self.wait()
        #self.play(Write(depende))

        self.play(FadeOut(x), FadeOut(n))

        tres = Text("3", font_size=70, color=ROXO).next_to(operacao, RIGHT).scale(0.9)
        grupoint = VGroup(operacao, tres)
        inteiro = Text("INT", font_size=70, color=BLUE).next_to(grupoint, UP, buff=1)

        operacaoc = Text("7.0 / 2 = ", font_size=70).move_to(RIGHT*2.5).scale(0.9)
        trescinco = Text("3.5", font_size=70, color=ROXO).next_to(operacaoc, RIGHT).scale(0.9)
        grupofloat = VGroup(operacaoc, trescinco)
        f = Text("FLOAT", font_size=70, color=BLUE).next_to(grupofloat, UP, buff=1)
        gfloat = VGroup(grupofloat, f)

        self.play(Write(inteiro))
        self.wait()
        self.play(Write(tres))
        self.wait()
        gint = VGroup(grupoint, inteiro)

        gintc = gint.copy()
        tudo = VGroup(gintc, gfloat).arrange(RIGHT, buff=2.5).move_to(ORIGIN)
        
        self.play(gint.animate.move_to(gintc))
        self.wait()

       

        self.play(Write(f))
        self.wait()
        self.play(Write(operacaoc))
        self.wait()
        self.play(Write(trescinco))
        self.wait()
        self.play(FadeOut(*self.mobjects))


class ExCodigos(Scene):
    def construct(self):
        stringint = '''#include <stdio.h>

int main() {
    int a = 7;
    int b = 2;
    float resultado;

    resultado = a / b;   // divisão inteira acontece ANTES da atribuição

    printf("Resultado: %.2f\\n", resultado);
    return 0;
}'''

        stringfloat = '''#include <stdio.h>

int main() {
    float a = 7;
    float b = 2;
    float resultado;

    resultado = a / b;   // agora a divisão é feita em ponto flutuante

    printf("Resultado: %.2f\\n", resultado);
    return 0;
}'''

        codint = codigoComando(stringint).shift(UP*0.8)
        codfloat = codigoComando(stringfloat).shift(UP*0.8)

        s = Text("Saída").scale(0.4)
        saida_txt = Text(
            "Resultado: 3.00", font_size=30
        )
        saida_txt2 = Text(
            "Resultado: 3.50", font_size=30
        )
        saida_fundo = SurroundingRectangle(
            saida_txt,
            color=WHITE,          # borda branca
            buff=0.3,
            stroke_width=3,
            fill_color=BLACK,     # fundo preto
            fill_opacity=1,
        )
        saida = VGroup(saida_fundo, saida_txt).scale(0.65)
        saida.next_to(codint, DOWN, buff=0.8).align_to(codint, LEFT)
        s.next_to(saida_fundo, UP, aligned_edge=LEFT, buff=0.1)
        

        saida_fundo2 = SurroundingRectangle(
            saida_txt2,
            color=WHITE,          # borda branca
            buff=0.3,
            stroke_width=3,
            fill_color=BLACK,     # fundo preto
            fill_opacity=1,
        )
        saida2 = VGroup(saida_fundo2, saida_txt2).scale(0.65)
        saida2.next_to(codint, DOWN, buff=0.8).align_to(codint, LEFT)
        

        self.play(Write(codint[1]))
        self.wait()
        self.play(Create(saida_fundo), Write(saida_txt), FadeIn(s))
        self.wait()
        sublinhado = Underline(codint[1][3][0:3], color=WHITE, buff=0.05)
        sublinhado2 = Underline(codint[1][4][0:3], color=WHITE, buff=0.05)
        self.play(Create(sublinhado), Create(sublinhado2))
        self.play(FadeOut(sublinhado), FadeOut(sublinhado2))
        self.play(ReplacementTransform(codint[1], codfloat[1]))
        self.play(ReplacementTransform(saida, saida2))
        self.wait()
        self.play(FadeOut(*self.mobjects))


class DivisaoZero(Scene):
    def construct(self):
        op = Text("x / 0", font_size=70)
        x = Cross(op, color=RED, stroke_width=3)
        impossivel = Text("Impossível!", font_size=70, color=RED)

        self.play(Write(op))
        self.wait()
        self.play(Create(x))
        self.wait()

        opc = op.copy()
        xc = x.copy()
        opxc = VGroup(opc, xc)
        opx = VGroup(op, x)
        opxi = VGroup(opxc, impossivel).arrange(UP, buff=1).move_to(ORIGIN)

        self.play(opx.animate.move_to(opxc), Write(impossivel))
        self.wait()

        self.play(FadeOut(x), FadeOut(impossivel))
        
        computador = ImageMobject("assets/computador.png").move_to(ORIGIN).scale(0.9)
        computador.set_z_index(2)
        opc.next_to(computador, LEFT, buff=1.5)
        self.play(op.animate.move_to(opc))
        self.play(FadeIn(computador))

        opc.scale(0.5).move_to(computador)
        self.play(Transform(op, opc))
        #self.wait()

        interrogacao = Text("?", font_size=70).next_to(computador, RIGHT, buff=1.5).scale(1.4)
        interrogacaoc = interrogacao.copy().move_to(computador).scale(0.5)
        interrogacaoc.set_z_index(1)
        self.play(Transform(interrogacaoc, interrogacao))
        self.wait()
        self.play(FadeOut(interrogacaoc), FadeOut(op))
        self.play(FadeOut(computador))


        inteiro = Text("INT", font_size=70, color=BLUE, weight=BOLD).scale(0.9)
        inteiroc = inteiro.copy()
        card = RoundedRectangle(corner_radius=0.1, color = "#8728BE",stroke_color= "#AA77C7",fill_opacity=0.1,height=1,width=3.8)
        indefinido = Text("Comportamento\n       indefinido", font_size=70).scale(0.5).move_to(card)
        indefcard = VGroup(indefinido, card).scale(1.2)
        # opindef = VGroup(op, indefcard).arrange(RIGHT, buff=1.5)
        indefint = VGroup(inteiroc, indefcard).arrange(DOWN, buff=0.6)
        flecha = Arrow(start=op.get_right()+[0.2,0,0], end=card.get_left())

        # inteiro.move_to(inteiroc)
        self.play(LaggedStart(
                    FadeIn(inteiro, shift=DOWN * 0.3),
                    lag_ratio=0.5
                ))
        # self.play(FadeIn(inteiro))
        self.wait()
        self.play(inteiro.animate.move_to(inteiroc))
        # op.scale(1.5)
        # self.play(Write(op))
        # self.play(GrowArrow(flecha))
        self.play(LaggedStart(
                    FadeIn(indefcard, shift=UP * 0.3),
                    lag_ratio=0.5
                ))
        # self.play(FadeIn(indefinido), Create(card))
        self.wait()
        self.play(FadeOut(*self.mobjects))

class CodDivZero(Scene):
    def construct(self):
        stringexcpt = '''#include <stdio.h>

int main() {
    int a = 10;
    int b = 0; // O valor está em uma variável

    int resultado = a / b; 

    printf("Resultado: %d\\n", resultado);
    return 0;
}'''

        stringwarn = '''#include <stdio.h>

int main() {
    int x = 10;

    int resultado = x / 0; // Divisão direta pela constante 0

    printf("Resultado: %d\\n", resultado);
    return 0;
}'''

        codexcpt = codigoComando(stringexcpt)
        codwarn = codigoComando(stringwarn)

        self.play(FadeIn(codexcpt))
        linhas = stringexcpt.split("\n") 
        indices = [i for i, l in enumerate(linhas) if l.strip()]

        h = get_highlight(codexcpt, indices[0])
        self.play(FadeIn(h), run_time=0.5)
        self.wait(0.5)

        for i in indices[1:5]:
            s = h
            cor = ROXO if i == indices[4] else WHITE  
            h = get_highlight(codexcpt, i, cor)
            self.play(ReplacementTransform(s, h), run_time=0.5)
            self.wait(0.5)
        self.wait(0.5)
        # self.play(codexcpt[1:].animate.set_opacity(0.4), h.animate.set_opacity(0.4))
        # h.set_z_index(-1)
        # codexcpt[1:].set_z_index(-1)

        fpexcpt = Text("Floating point exception", color=ROXO, slant=ITALIC, font_size=70)
        fpexcpt.set_z_index(2)
        
        # self.play(Write(fpexcpt))
        # self.wait()

        tela = FullScreenRectangle(color=BLACK).set_fill(opacity=0.6)
        tela.set_z_index(1)
        self.play(FadeIn(tela))
        self.play(Write(fpexcpt))
        self.wait()
        self.play(FadeOut(tela), FadeOut(fpexcpt), FadeOut(h))
        self.play(ReplacementTransform(codexcpt, codwarn))
        self.wait()
        sublinhado = Underline(codwarn[1][5][0:17], color=WHITE)
        self.play(Create(sublinhado))
        self.wait()

        erro = Text("        Warning ou\nerro na compilação", font_size=70)
        erro.set_z_index(2)
        self.play(FadeIn(tela))
        self.play(Write(erro))
        self.wait()
        self.play(FadeOut(*self.mobjects))

class FloatDouble(Scene):
    def construct(self):
        stringc = '''#include <stdio.h>
        
int main() {
    int a = 10;
    int b = 0; 

    int resultado = a / b; 

    printf("Resultado: %d\\n", resultado);
    return 0;
}'''

        cod = codigoComando(stringc)

        fstring = '''#include <stdio.h>
        
int main() {
    float a = 10;
    int b = 0; 

    int resultado = a / b; 

    printf("Resultado: %d\\n", resultado);
    return 0;
}'''

        codigof = codigoComando(fstring)

        dstring = '''#include <stdio.h>
        
int main() {
    double a = 10;
    int b = 0; 

    int resultado = a / b; 

    printf("Resultado: %d\\n", resultado);
    return 0;
}'''

        codigod = codigoComando(dstring)

        codigof[1][3][0:5].set_color(YELLOW)
        codigod[1][3][0:6].set_color(YELLOW)
        
        ieee = Text("Padrão IEEE 754", font_size=70, color=YELLOW)

        self.play(FadeIn(cod))
        self.play(ReplacementTransform(cod, codigof))
        self.wait(0.3)
        self.play(ReplacementTransform(codigof, codigod))
        self.wait()
        tela = FullScreenRectangle(color=BLACK).set_fill(opacity=0.6)
        self.play(FadeIn(tela))
        self.play(Write(ieee))
        self.wait()

        linha1 = Text("10 / 0.0", font_size=48)
        linha2 = Text("-10 / 0.0", font_size=48)
        linha3 = Text("0.0 / 0.0", font_size=48)
        inf1 = Text("= inf", font_size=48)
        inf2 = Text("= -inf", font_size=48)
        nan = Text("= -NaN", font_size=48)
        grupol = VGroup(linha1, linha2, linha3).arrange(DOWN, aligned_edge=LEFT, buff=0.4).scale(0.95)
        grupoi = VGroup(inf1, inf2, nan).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        ex = VGroup(grupol, grupoi).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)#.move_to(ORIGIN)

        ieeec = ieee.copy()
        tudo = VGroup(ieeec, ex).arrange(DOWN, buff=1).move_to(ORIGIN)
        #ieeec.next_to(ex, UP, buff=1)

        self.play(FadeOut(tela), FadeOut(codigod), ieee.animate.move_to(ieeec))

        itens = VGroup(*ex.family_members_with_points())  # letras individuais
        itens = itens.submobjects
        itens.sort(key=lambda m: m.get_center()[0] - m.get_center()[1])

        self.play(
            LaggedStart(*[FadeIn(m) for m in itens], lag_ratio=0.05),
            run_time=2
        )
        self.wait()

        nant = Text("(not a number)", slant=ITALIC).scale(0.5)

        g1 = VGroup(linha1, inf1)
        g2 = VGroup(linha2, inf2)
        g3 = VGroup(linha3, nan)
        self.play(g1.animate.scale(1.2).set_color(ROXO))
        self.wait()
        self.play(g1.animate.scale(0.8).set_color(WHITE))
        

        self.play(g2.animate.scale(1.2).set_color(ROXO))
        self.wait()
        self.play(g2.animate.scale(0.8).set_color(WHITE))
       

        self.play(g3.animate.scale(1.2).set_color(ROXO))
        nant.next_to(nan[2:5], DOWN, buff=0.15)
        self.play(FadeIn(nant))
        self.wait()
        self.play(FadeOut(nant))
        self.play(g3.animate.scale(0.8).set_color(WHITE))
        self.wait()

        
        self.play(FadeOut(*self.mobjects))

class Arredondamento(Scene):
    def construct(self):
        fed = Text("FLOAT e DOUBLE", font_size=70, t2c={'FLOAT':BLUE, 'DOUBLE':BLUE})
        desc = Text("Problema do arredondamento").scale(0.9)
        titulo = VGroup(fed, desc).arrange(DOWN, buff=0.6)

        self.play(FadeIn(fed[0:5]))
        self.play(FadeIn(fed[5]))
        self.play(FadeIn(fed[6:12]))
        self.wait()
        self.play(Write(desc))
        self.wait()

        self.play(FadeOut(*self.mobjects))

        base10 = Text("Base 10", color=ROXO).scale(1.2)
        op = Text("1 / 3 = 0,3333...")

        opex = VGroup(base10, op).arrange(DOWN, buff=0.6)

        self.play(Write(base10))
        self.play(FadeIn(op[0:4]))
        self.play(Write(op[4:13]))
        self.wait()

        self.play(FadeOut(*self.mobjects))

class Background(Scene):
    def construct(self):
        base2 = Text("Base 2", color=ROXO).scale(1.2)
        self.play(Write(base2))

        # ======== CONTROLES ========
        PC_SCALE = 1.8
        PC_POS = ORIGIN            # centro do conjunto (texto + computador)
        DEBUG = False

        # Tela do SVG relativa ao computador (escala 1, PC centralizado na origem)
        SCREEN_OFFSET = np.array([-0.3, 0.43, 0])
        SCREEN_W, SCREEN_H = 1.0, 0.67

        num_lines = 25
        chars_per_line = 8
        scroll_speed = 0.5         # em unidades do PC (escala 1)

        # ======== COMPUTADOR + TELA ========
        computador = SVGMobject("assets/Computador.svg").set_color(WHITE)

        screen = Rectangle(width=SCREEN_W, height=SCREEN_H)
        screen.move_to(computador.get_center() + SCREEN_OFFSET)
        screen.set_stroke(RED if DEBUG else WHITE, 2 if DEBUG else 0)

        # ======== BLOCOS DE 0s E 1s ========
        def make_block():
            rows = VGroup(*[
                Text("".join(random.choice("01") for _ in range(chars_per_line)),
                     font="DejaVu Sans Mono")
                for _ in range(num_lines)
            ])
            rows.arrange(DOWN, buff=0.15)
            rows.scale_to_fit_width(SCREEN_W * 0.9)
            return rows

        block1 = make_block()
        block2 = block1.copy()
        gap = block1[0].height * 0.5
        block1.move_to(screen.get_center())
        block2.next_to(block1, DOWN, buff=gap)
        scrolling_group = VGroup(block1, block2)
        scrolling_group.set_opacity(0)

        loop_distance = block1.height + gap
        fade_margin = block1[0].height * 2
        opacity = ValueTracker(0)

        # ======== ESCALA (em torno do centro do computador) ========
        pc = VGroup(computador, screen, scrolling_group)
        pc.scale(PC_SCALE, about_point=computador.get_center())

        # ======== LAYOUT: texto em cima, computador embaixo ========
        basec = base2.copy()
        old_center = computador.get_center()
        # arrange só com texto + computador (sem o binário, que é muito alto)
        VGroup(basec, computador).arrange(DOWN, buff=0.5).move_to(PC_POS)
        delta = computador.get_center() - old_center
        # a tela e o binário acompanham o computador
        screen.shift(delta)
        scrolling_group.shift(delta)

        # ======== VALORES REAIS (depois de escalar e posicionar) ========
        real_top = screen.get_top()[1]
        real_bottom = screen.get_bottom()[1]
        real_loop = loop_distance * PC_SCALE
        real_fade = fade_margin * PC_SCALE
        real_speed = scroll_speed * PC_SCALE
        origin_y = scrolling_group.get_y()

        def background_scroll(mob, dt):
            mob.shift(UP * real_speed * dt)
            if mob.get_y() - origin_y >= real_loop:
                mob.shift(DOWN * real_loop)

            global_op = opacity.get_value()
            for block in mob:
                for row in block:
                    y = row.get_center()[1]
                    d = min(y - real_bottom, real_top - y)
                    row.set_opacity(global_op * np.clip(d / real_fade, 0, 1))

        scrolling_group.add_updater(background_scroll)

        # O binário entra na cena invisível (opacidade 0); o computador aparece no Write
        self.add(scrolling_group)
        if DEBUG:
            self.add(screen)

        # ======== ANIMAÇÃO ========
        self.play(base2.animate.move_to(basec))
        self.play(Write(computador), run_time=1.5)
        self.play(opacity.animate.set_value(1), run_time=1)
        self.wait(1)
        self.play(opacity.animate.set_value(0), run_time=0.5)
        scrolling_group.remove_updater(background_scroll)
        self.remove(scrolling_group)
        self.play(FadeOut(*self.mobjects))

class Dizima(Scene):
    def construct(self):
        zeroum = Text("0,1", font_size=60)
        binario = Text("binário").scale(0.6)
        dizima = Text("0.000110011001100…", font_size=60)
        grupo = VGroup(zeroum, dizima).arrange(RIGHT, buff=2)
        
        seta = Arrow(start=zeroum.get_right(), end=dizima.get_left(), color=ROXO)
        binario.next_to(seta, UP, buff=0.2)

        self.play(FadeIn(zeroum))
        self.play(GrowArrow(seta), FadeIn(binario))
        self.play(Write(dizima))
        self.wait()

        
        ieee = Text("Padrão IEEE 754", font_size=70, color=YELLOW).to_edge(UP, buff=1)
        self.play(FadeIn(ieee, shift=DOWN * 0.3))
        self.wait()
        self.play(FadeOut(*self.mobjects))

class Escalonamento(Scene):
    def construct(self):
        titulo = Text("Método do escalonamento", color=ROXO)
        t1 = Text("1.   Multiplicar o valor por uma potência de 10\n     (100 para 2 casas decimais)").scale(0.8)
        t2 = Text("2.   Trabalhar exclusivamente com o tipo int").scale(0.8)

        self.play(Write(titulo))
        tituloc = titulo.copy()
        topicos = VGroup(t1, t2).arrange(DOWN, buff=0.5, aligned_edge=LEFT) 
        grupo = VGroup(tituloc, topicos).arrange(DOWN, buff=0.8)

        self.play(titulo.animate.move_to(tituloc))
        self.play(Write(t1))
        self.wait()
        self.play(Write(t2))
        self.play(FadeOut(*self.mobjects))

        escalonamento = Text("Escalonamento", font_size=70)
        dinheiro = ImageMobject("assets/dinheiro.png")
        #g = Group(escalonamento, dinheiro).arrange(DOWN, buff=1)
        #self.play(Write(escalonamento))
        self.play(FadeIn(dinheiro))
        self.wait()
        tolerancia = Text("Método da tolerância", weight=BOLD)
        # dinheiroc = dinheiro.copy() 
        # g = Group(dinheiroc, tolerancia).arrange(DOWN, buff=0.25).move_to(ORIGIN)
        self.play(FadeOut(dinheiro))
        self.play(Write(tolerancia))
        self.wait()
        self.play(FadeOut(*self.mobjects))

class Modulo(Scene):
    def construct(self):
        modulo = Text("Módulo (%)", font_size=70, weight=BOLD)
        desc = Text("Retorna o resto da divisão\n      entre dois valores").scale(0.9)
        moduloc = modulo.copy()
        gmodulo = VGroup(moduloc, desc).arrange(DOWN, buff=0.2)
        self.play(FadeIn(modulo))
        self.play(modulo.animate.move_to(moduloc))
        self.play(Write(desc))
        self.wait()
        self.play(FadeOut(*self.mobjects))

        ex = Text("17%5 = 2", font_size=70)
        self.play(Write(ex[0:5]))
        self.wait()
        self.play(Write(ex[5]))
        self.wait()
        self.play(FadeOut(*self.mobjects))

        util = Text("O módulo é útil para:", t2c={'módulo': ROXO})
        t1 = Text("- verificar se um número é divisível pelo outro").scale(0.8)
        t2 = Text("- verificar se um valor vai ser par ou ímpar").scale(0.8)
        t3 = Text("- etc").scale(0.8)

        topicos = VGroup(t1, t2, t3).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        utilg = VGroup(util, topicos).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        topicos.shift(RIGHT*0.2)
        self.play(Write(util))
        self.play(FadeIn(t1))
        self.play(FadeIn(t2))
        self.play(FadeIn(t3))
        self.wait()
        self.play(FadeOut(*self.mobjects))

class Unarios(Scene):
    def construct(self):
        unario = Text("Operadores Unários", font_size=70, weight=BOLD)
        t1 = Text("- Trabalham com quais quer tipos de dados").scale(0.8)
        t2 = Text("- Operam com somente um único operando").scale(0.8)
        topicos = VGroup(t1, t2).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        unarioc = unario.copy()
        tudo = VGroup(unarioc, topicos).arrange(DOWN, buff=0.4).move_to(ORIGIN)
        self.play(FadeIn(unario))
        self.play(unario.animate.move_to(unarioc))
        self.play(Write(t1))
        self.play(Write(t2))
        self.wait()
        self.play(FadeOut(*self.mobjects))
        menos = Text("Menos unário (-)").scale(0.8)
        self.play(Write(menos))
        menosc = menos.copy()
        exp = Text("inverte o sinal de algum valor").scale(0.8)
        g = VGroup(menosc, exp).arrange(RIGHT, buff=1)
        flecha = Arrow(start=menosc.get_right(), end=exp.get_left(), color=ROXO)
        self.play(menos.animate.move_to(menosc))
        self.play(GrowArrow(flecha))
        self.play(Write(exp))
        self.wait()
        self.play(FadeOut(*self.mobjects))

class Capitulo2(Scene):
    def construct(self):
        titulo = Text("Operadores de Atribuição", weight=BOLD, t2c={"Operadores":"#AA77C7"}, font_size = 100).scale(0.6)
        descr = Text("", weight=BOLD, font_size = 100).scale(0.3)
        criaCapitulo(self, titulo, 2, comFade=True)   

class Atribuir(Scene):
    def construct(self):
        atribui = Text("Operador de atribuição (=)", weight=BOLD, font_size=48)
        self.play(FadeIn(atribui))
        self.wait()
        self.play(FadeOut(atribui))

        stringcode = '''#include <stdio.h>

int main()
{
    int x = 3000;
}'''

        codigo = codigoComando(stringcode).scale(1.4)
        linha = codigo[1][4]  

        sublinhado_int_x = Underline(linha[0:4], color=WHITE)
        sublinhado_valor = Underline(linha[5:9], color=WHITE)  

        self.play(Write(codigo[1]))
        self.wait()

        self.play(Create(sublinhado_int_x))
        self.wait(0.5)
        self.play(FadeOut(sublinhado_int_x))

        self.play(Circumscribe(linha[4], fade_out=True))   

        self.play(Create(sublinhado_valor))
        self.wait(0.5)
        self.play(FadeOut(sublinhado_valor))

        self.wait()
        self.play(FadeOut(*self.mobjects))

class Incrementar(Scene):
    def construct(self):
        atribui = Text("Operador de incremento (++)", weight=BOLD, font_size=48)
        self.play(FadeIn(atribui))
        self.wait()
        self.play(FadeOut(atribui))

        stringcode = '''#include <stdio.h>

int main()
{
    int x = 1;
    x++;
    int y = 1;
    y = y + 1;
    printf("Valor de x: %i\\n", x);
    printf("Valor de y: %i\\n", y);
    return 0;
}'''

        codigo = codigoComando(stringcode)

        

        self.play(Write(codigo[1]))
        self.play(Circumscribe(codigo[1][4][0:4], fade_out=True, buff=0.07), Circumscribe(codigo[1][6][0:4], fade_out=True, buff=0.07))
        self.wait()
        self.play(codigo.animate.shift(UP*0.8))

        s = Text("Saída").scale(0.4)
        saida_txt = Text(
            "valor de x: 2\nvalor de y: 2", font="Monospace", font_size=30
        )
        saida_fundo = SurroundingRectangle(
            saida_txt,
            color=WHITE,          # borda branca
            buff=0.3,
            stroke_width=3,
            fill_color=BLACK,     # fundo preto
            fill_opacity=1,
        )
       
        saida = VGroup(saida_fundo, saida_txt).scale(0.65)
        saida.next_to(codigo, DOWN, buff=0.8).align_to(codigo, LEFT)
        s.next_to(saida_fundo, UP, aligned_edge=LEFT, buff=0.1)
        self.play(Create(saida_fundo), Write(saida_txt), FadeIn(s))

        sublinhado1 = Underline(codigo[1][5], color=WHITE, buff=0)
        sublinhado2 = Underline(codigo[1][7], color=WHITE,buff=0) 
        self.play(Create(sublinhado1))
        self.wait(0.5)
        self.play(FadeOut(sublinhado1))
        self.wait()
        self.play(Create(sublinhado2))
        self.wait(0.5)
        self.play(FadeOut(sublinhado2))
        self.wait()
        self.play(FadeOut(*self.mobjects))
        igual = Text("x++ = x + 1").scale(2)
        self.play(Write(igual))
        self.wait()
        self.play(FadeOut(*self.mobjects))

# class Funcionamento(Scene):
#     def construct(self):
    

class FloatPrecision(Scene):
    def construct(self):
        como = Text("Como isso funciona na prática?")
        self.play(Write(como))
        self.play(FadeOut(como))
        self.wait()
        # --- Título e expressão ---
        title = Text("Ponto flutuante: 0.1 + 0.2", font_size=36).to_edge(UP)
        # self.play(Write(title))
 
        expr = Text("0.1 + 0.2 = ?", font_size=44).next_to(title, DOWN, buff=0.6)
 
        # --- Sequência de bits de 0.1 (0.0001100110011...) ---
        label = Text("0.1 em binário (sequência infinita):", font_size=32)
        label.to_edge(LEFT, buff=0.5).shift(UP * 0.5)
        self.play(FadeIn(label))
 
        bits = "0." + "0" + "0011" * 30  # 0.1 = 0.0 0011 0011 0011 ...
        kept_str = bits[:34]   # parte que "cabe" na mantissa (esquemático)
        tail_str = bits[34:]   # parte que continua além do limite
 
        kept = Text(kept_str, font="Monospace", font_size=38)
        kept.next_to(label, DOWN, buff=0.4).align_to(label, LEFT)
        tail = Text(tail_str, font="Monospace", font_size=38)
        tail.next_to(kept, RIGHT, buff=0)
 
        # Bits aparecendo e saindo para a direita da tela
        self.play(AddTextLetterByLetter(kept, time_per_char=0.01))
        self.play(AddTextLetterByLetter(tail, time_per_char=0.01))
        #self.wait(0.3)
 
        # --- Corte no limite da mantissa ---
        cut_x = kept.get_right()[0]
        cut_line = DashedLine(
            start=[cut_x, kept.get_top()[1] + 0.5, 0],
            end=[cut_x, kept.get_bottom()[1] - 0.5, 0],
            color=ROXO,
        )
        cut_label = Text("limite de memória", font_size=28, color=ROXO)
        cut_label.next_to(cut_line, DOWN, buff=0.2)
 
        self.play(Create(cut_line), FadeIn(cut_label))
        self.play(tail.animate.set_color(ROXO))
        self.play(FadeOut(tail, shift=DOWN * 0.5))
        self.wait(0.5)
 
        self.play(FadeIn(expr, shift=UP * 0.3))
        self.wait(0.5)
 
        # --- Resultado aproximado ---
        result = Text("0.1 + 0.2 = 0.30000000000000004", font_size=40)
        result.move_to(expr)
        self.play(
            FadeOut(label), FadeOut(kept), FadeOut(cut_line), FadeOut(cut_label)
        )
        self.play(Transform(expr, result))
        self.wait(0.5)
 
        warning = Text(
            "Não representa o valor exato da expressão", font_size=32, color=WHITE
        ).next_to(expr, DOWN, buff=1)
        box = SurroundingRectangle(expr, color=ROXO, buff=0.25)
        self.play(Create(box), Write(warning))
        self.wait(2)
        self.play(FadeOut(*self.mobjects))

        incorreto = Text("1.0 + 2.0 != 3.0")
        self.play(Write(incorreto))
        self.play(incorreto.animate.set_color(RED))
        self.play(Wiggle(incorreto))
        self.wait()
        self.play(FadeOut(*self.mobjects))
 
 
class OperadoresAritmeticos(MovingCameraScene):
    def construct(self):
        colunas = VGroup(
            *[criar_coluna(nome, simb, cor) for nome, simb, cor, _, _ in OPERADORES_ARIT]
        ).arrange(RIGHT, buff=0.18).move_to(ORIGIN)
 
        self.camera.frame.save_state()
        for c in colunas:
            c.save_state()
 
        # --- Todos os operadores aparecem juntos ---
        self.play(
            LaggedStart(
                *[FadeIn(c, shift=UP * 0.3) for c in colunas],
                lag_ratio=0.12,
            ),
            run_time=1.5,
        )
        self.wait(1)
 
        # --- Zoom em cada operador, com a descrição ---
        for i in range(len(OPERADORES_ARIT)):
            nome, _, cor, explicacao, exemplo = OPERADORES_ARIT[i]
            coluna = colunas[i]
            centro = coluna.get_center()
 
            animacoes = []
            for k, c in enumerate(colunas):
                if k == i:
                    animacoes.append(Restore(c))
                else:
                    c.save_state()  # garante o estado atual antes de esmaecer
                    animacoes.append(Transform(c, esmaecer(c, 0.25)))
 
            self.play(
                self.camera.frame.animate.set(width=LARGURA_ZOOM).move_to(
                    centro + RIGHT * 2.1
                ),
                *animacoes,
                run_time=1.2,
            )
 
            desc = criar_descricao(nome, explicacao, exemplo, cor)
            desc.next_to(coluna, RIGHT, buff=0.35)
 
            self.play(FadeIn(desc, shift=RIGHT * 0.3))
            self.wait(ESPERA)
            self.play(FadeOut(desc, shift=RIGHT * 0.3))
 
            # volta tudo ao normal antes do próximo (evita acumular esmaecimento)
            self.play(*[Restore(c) for c in colunas], run_time=0.3)
 
        # --- Volta para a visão geral ---
        self.play(Restore(self.camera.frame), run_time=1.2)
        self.wait(1)
        self.play(FadeOut(*self.mobjects))



class Maquina(MovingCameraScene):
    def construct(self):

        # ---- Layout constants ----
        line_start_x = -5.0
        line_end_x = 5.0
        y = -1.0
 
        line = Line([line_start_x, y, 0], [line_end_x, y, 0], color=WHITE)

        entrada = Text("Entrada").scale(0.8).next_to(line.get_start(), DOWN, buff=0.2)
        saida   = Text("Saída").scale(0.8).next_to(line.get_end(), DOWN, buff=0.2)

        
        # 3 quadradinhos igualzinho o Rainier pediu
        sq_side = 1
        square1 = Square(side_length=sq_side, color=YELLOW, fill_color=YELLOW, fill_opacity=1)
        square1.set_z_index(1)
        # labelSquare1 = Text("1", font_size=55, color=WHITE)
        # labelSquare1.set_z_index(2)
        # labelSquare1.move_to(square1.get_center())
        # groupSquare1 = VGroup(square1, labelSquare1)

        # square2 = Square(side_length=sq_side, color='#58C4DD', fill_color='#58C4DD', fill_opacity=1)
        # square2.set_z_index(1)
        # labelSquare2 = Text("2", font_size=55, color=WHITE)
        # labelSquare2.set_z_index(2)
        # labelSquare2.move_to(square2.get_center())
        # groupSquare2 = VGroup(square2, labelSquare2)

        square3 = Square(side_length=sq_side, color=ROXO, fill_color=ROXO, fill_opacity=1)
        square3.set_z_index(1)
        # labelSquare3 = Text("3", font_size=55)
        # labelSquare3.set_z_index(3)
        # labelSquare3.move_to(square3.get_center())
        # groupSquare3 = VGroup(square3, labelSquare3)
 

        # O retangulo da função
        rect_w, rect_h = 4.0, 2.0
        rect = Rectangle(width=rect_w, height=rect_h, color=BLUE_E, fill_color=BLUE_E, fill_opacity=1)
        rect.move_to([0, y+1, 0])
        rect.set_z_index(4)
        label = Text("Processo", font_size=55, color=WHITE)
        label.move_to(rect.get_center())
        label.set_z_index(5)


        # entry position for square1: just left of the line start
        entry_x = line_start_x
        square1.move_to([entry_x+0.5, y+0.5, 0])
        # square3.move_to([entry_x+2, y+0.5, 0])
 
        # left arrow, pointing right, sitting right before the line start
        left_arrow = Arrow(
            start=[line_start_x - 1.6, y+1, 0],
            end=[line_start_x - 0.7, y+1, 0],
            color=WHITE,
            buff=0,
            stroke_width=4,
            max_tip_length_to_length_ratio=0.35,
        )
 
        # right arrow, pointing right, sitting right after the line end
        right_arrow = Arrow(
            start=[line_end_x + 0.7, y+1, 0],
            end=[line_end_x + 1.6, y+1, 0],
            color=WHITE,
            buff=0,
            stroke_width=4,
            max_tip_length_to_length_ratio=0.35,
        )
 
        # ---- Static setup ----
        self.play(Create(line), Create(left_arrow), Create(right_arrow))
        self.play(Create(rect))
        self.wait(0.3)
 
        # ---- Square 1 appears at entry and travels behind the rectangle ----
        self.play(FadeIn(square1,shift=RIGHT * 0.3), FadeIn(entrada))
        #self.play(Write(saida))
        #self.play(FadeIn(groupSquare2,shift=RIGHT * 0.3))
        self.play(square1.animate.move_to([-0.75, y+0.5, 0]))

        # square1 is now hidden behind the (higher z-index) rectangle
        self.remove(square1)
        # self.remove(groupSquare2)
        self.wait(0.3)
 
        # ---- Square 3 emerges from behind the rectangle and exits to the right ----
        square3.move_to([0, y+0.5, 0])
        self.add(square3)
        exit_x = line_end_x
        self.play(square3.animate.move_to([exit_x-0.5, y+0.5, 0]),FadeIn(saida), run_time=2)
        self.play(FadeOut(square3, shift=RIGHT * 0.3))
        self.camera.frame.save_state()
        self.play(self.camera.frame.animate.move_to(rect).scale(0.5), Write(label))
        
        # soma_part = label[0:4]                      # "soma"
        # parens_part = VGroup(label[4], label[8])    # "(" e ")"

        # self.play(Indicate(soma_part, scale_factor=1.4))
        # self.wait(0.2)
        # self.play(Indicate(parens_part, scale_factor=1.6))
        
        self.wait()

        self.play(Restore(self.camera.frame),Uncreate(square3), Uncreate(line), Uncreate(left_arrow), Uncreate(right_arrow), Uncreate(rect), Unwrite(label), Unwrite(entrada), Unwrite(saida))
        self.wait()


class OperadorDeIncremento(Scene):
    def construct(self):

        operador_de_incremento1 = Text('++')
        operador_de_incremento1.scale(3)

        operador_de_incremento2 = Text('++')
        operador_de_incremento2.scale(3)

        pergunta = Text('E o operador de decremento (--)?')

        exemplo_inc = Text('x++ == x + 1')
        exemplo_inc.scale(2)

        exemplo_dec = Text('x-- == x - 1')
        exemplo_dec.scale(2)

        self.play(FadeIn(operador_de_incremento1),
                  FadeIn(operador_de_incremento2))
        self.wait(0.4)
        self.play(operador_de_incremento1.animate.move_to([-3.3, 0, 0]).scale(0.8),
                  operador_de_incremento2.animate.move_to([3.3, 0, 0]).scale(0.8))

        variavel1 = Text('x')
        variavel1.scale(3)
        variavel1.next_to(operador_de_incremento1, RIGHT)

        self.play(Write(variavel1))

        conjunto_op1 = VGroup(variavel1, operador_de_incremento1)

        prefixado = Text('Prefixado', color=YELLOW)
        prefixado.scale(0.6)
        prefixado.next_to(conjunto_op1, DOWN)

        self.play(Write(prefixado))
        self.wait()

        variavel2 = Text('x')
        variavel2.scale(3)
        variavel2.next_to(operador_de_incremento2, LEFT)

        self.play(Write(variavel2))

        conjunto_op2 = VGroup(variavel2, operador_de_incremento2)

        posfixado = Text('Pós-fixado', color=YELLOW)
        posfixado.scale(0.6)
        posfixado.next_to(conjunto_op2, DOWN)

        self.play(Write(posfixado))
        self.wait()
        self.play(FadeOut(*self.mobjects))
        self.play(Write(pergunta))
        self.wait(0.5)
        self.play(FadeOut(pergunta))
        self.play(Write(exemplo_inc))
        self.wait(0.6)
        self.play(Transform(exemplo_inc, exemplo_dec))
        self.wait()
        self.play(FadeOut(*self.mobjects))
        self.wait()

class OperadorAritmeticoAtribuicao(Scene):
    def construct(self):

        op_aritmetico = Text('Operadores Aritméticos de Atribuição', color="#AA77C7")

        op_soma = Text('x += 5')

        op_subtracao = Text('x -= 5')
        op_subtracao.next_to(op_soma, DOWN, buff=0.6)

        op_multiplicacao = Text('x *= 5')
        op_multiplicacao.next_to(op_subtracao, DOWN, buff=0.6)

        op_divisao = Text('x /= 5')
        op_divisao.next_to(op_multiplicacao, DOWN, buff=0.6)

        op_resto = Text('x %= 5')
        op_resto.next_to(op_divisao, DOWN, buff=0.6)

        conjunto_op = VGroup(op_soma, op_subtracao, op_multiplicacao, op_divisao, op_resto)
        conjunto_op.move_to(UP * 0.1)

        chave_soma = Brace(op_soma, RIGHT, color=YELLOW, buff=-2)

        chave_subtracao = Brace(op_subtracao, RIGHT, color=YELLOW, buff=-2)

        chave_multiplicacao = Brace(op_multiplicacao, RIGHT, color=YELLOW, buff=-2)

        chave_divisao = Brace(op_divisao, RIGHT, color=YELLOW, buff=-2)

        chave_resto = Brace(op_resto, RIGHT, color=YELLOW, buff=-2.2)

        conjunto_chaves = VGroup(chave_soma, chave_subtracao, chave_multiplicacao, chave_divisao, chave_resto)

        somar = Text('Somar 5 à variável')
        somar.next_to(chave_soma, RIGHT, buff=-0.7)
        somar.scale(0.7)

        subtrair = Text('Subtrai 5 da variável')
        subtrair.next_to(chave_subtracao, RIGHT, buff=-0.8)
        subtrair.scale(0.7)

        multiplicar = Text('Multiplica a variável por 5')
        multiplicar.next_to(chave_multiplicacao, RIGHT, buff=-1)
        multiplicar.scale(0.7)

        dividir = Text('Divide a variável por 5')
        dividir.next_to(chave_divisao, RIGHT, buff=-0.8)
        dividir.scale(0.7)

        resto = Text('Calcula o  resto da variável por 5')
        resto.next_to(chave_resto, RIGHT, buff=-1.3)
        resto.scale(0.7)

        conjunto_escrita = VGroup(somar, subtrair, multiplicar, dividir, resto)

        exemplo_antes = Text('x += 10')
        exemplo_antes.scale(2)

        exemplo_depois = Text('x = x + 10')
        exemplo_depois.scale(2)

        exemplo_prioridade = Text('x *= a + b')
        exemplo_prioridade.scale(2)

        exemplo_marcado1 = MarkupText('<span foreground="#AA77C7">x *=</span> a + b')
        exemplo_marcado1.scale(2)

        exemplo_marcado2 = MarkupText('x *= <span foreground="#AA77C7">a + b</span>')
        exemplo_marcado2.scale(2)

        exemplo_prioridade_detalhado = Text('x = x * a + b')
        exemplo_prioridade_detalhado.scale(2)

        erro = Cross(exemplo_prioridade_detalhado)
        erro.set_color(YELLOW)

        exemplo_certo = Text('x = x * (a + b)', color="#AA77C7")
        exemplo_certo.scale(2)


        self.play(Write(op_aritmetico))
        self.wait(0.4)
        self.play(FadeOut(op_aritmetico))
        self.play(FadeIn(conjunto_op))
        self.play(conjunto_op.animate.move_to([-3, 0.1, 0]))
        self.play(Write(conjunto_chaves),
                  Write(conjunto_escrita))
        self.wait()
        self.play(FadeOut(*self.mobjects))
        self.play(Write(exemplo_antes))
        self.wait(0.7)
        self.play(FadeTransform(exemplo_antes, exemplo_depois))
        self.wait()
        self.play(FadeOut(*self.mobjects))
        self.play(Write(exemplo_prioridade))
        self.wait(0.8)
        self.play(FadeTransform(exemplo_prioridade, exemplo_marcado1))
        self.play(FadeTransform(exemplo_marcado1, exemplo_marcado2))
        self.play(FadeTransform(exemplo_marcado2, exemplo_prioridade))
        self.wait(0.7)
        self.play(FadeTransform(exemplo_prioridade, exemplo_prioridade_detalhado))
        self.wait(0.6)
        self.play(Create(erro))
        self.wait(0.5)
        self.play(FadeOut(erro),
                  FadeOut(exemplo_prioridade_detalhado))
        self.play(Write(exemplo_certo))
        self.wait()
        self.play(FadeOut(*self.mobjects))
        self.wait()

class OrdemDePrecedencia(Scene):
    def construct(self):

        ordem_titulo = Text('Ordem de precedência')
        ordem_titulo.scale(1.8)
        ordem_titulo.set_color("#AA77C7")

        sinal_mult = Text('*')
        sinal_mult.scale(2)
        sinal_mult.move_to([-4.5, -0.6, 0])

        sinal_div = Text('/')
        sinal_div.scale(2)
        sinal_div.move_to([-3.5, -0.6, 0])

        sinal_resto = Text('%')
        sinal_resto.scale(2)
        sinal_resto.move_to([-2, -0.6, 0])

        seta1 = Arrow(start=([-1.4, -0.6, 0]), end=([1.4, -0.6, 0]), color=YELLOW)

        sinal_soma = Text('+')
        sinal_soma.scale(2)
        sinal_soma.move_to([1.8, -0.6, 0])

        sinal_sub = Text('-')
        sinal_sub.scale(2)
        sinal_sub.move_to([2.8, -0.6, 0])

        exemplo = Text('5 + 2 - 4 == 3')
        exemplo.scale(2)

        seta2 = Arrow(start=([-4.5, -1, 0]), end=([4.5, -1, 0]), color=YELLOW)

        conjunto_sinais = VGroup(sinal_mult, sinal_div, sinal_resto, seta1, sinal_soma, sinal_sub)
        conjunto_sinais.move_to(RIGHT * 0.1)

        self.play(Write(ordem_titulo))
        self.wait()
        self.play(ordem_titulo.animate.move_to([0, 2.5, 0]).scale(0.7))
        self.wait(0.4)
        self.play(Write(sinal_mult))
        self.play(Write(sinal_div))
        self.play(Write(sinal_resto))
        self.play(Create(seta1), run_time=1.2)
        self.play(Write(sinal_soma))
        self.play(Write(sinal_sub))
        self.wait()
        self.play(FadeOut(*self.mobjects))
        self.play(Write(exemplo), run_time=1.2)
        self.wait(0.5)
        self.play(Create(seta2), run_time=1.8)
        self.wait(0.4)
        self.play(FadeOut(*self.mobjects))
        self.wait()

class RegrasDePrecedencia(Scene):
    def construct(self):

        titulo = Text('Regras de precedência: ', color="#AA77C7")
        titulo.move_to([-2.6, 2.5, 0])

        topicos = VGroup(
            Text('•'),
            Text('•'),
            Text('•'),
        ).arrange(DOWN, aligned_edge=LEFT, buff=1)
        topicos.set_color("#AA77C7")
        topicos.move_to([-5.8, -0.4, 0])

        frase1 = Text('x *= a + b')
        frase1.next_to(topicos[0], RIGHT * 0.1)
        frase1.scale(0.8)

        seta1 = Arrow(start=([-2, 1.5, 0]), end=([0, 1.5, 0]), color=YELLOW)
        seta1.next_to(frase1, RIGHT * 0.6)

        frase2 = Text(' x = x * (a + b)')
        frase2.next_to(seta1, RIGHT * 0.1)
        frase2.scale(0.8)

        frase3 = Text('x *= ++a + b')
        frase3.next_to(topicos[1], RIGHT * 0.1)
        frase3.scale(0.8)

        seta2 = Arrow(start=([-2, 1.5, 0]), end=([0, 1.5, 0]), color=YELLOW)
        seta2.next_to(frase3, RIGHT * 0.6)

        frase4 = Text('x = x * (++a + b)')
        frase4.next_to(seta2, RIGHT * 0.1)
        frase4.scale(0.8)

        frase5 = Text('b++ + a = b + a')
        frase5.next_to(topicos[2], RIGHT * 0.1)
        frase5.scale(0.8)

        seta3 = Arrow(start=([-2, 1.5, 0]), end=([0, 1.5, 0]), color=YELLOW)
        seta3.next_to(frase5, RIGHT * 0.6)

        frase6 = Text('em seguida b = b + 1')
        frase6.next_to(frase5, RIGHT * 4.5)
        frase6.scale(0.7)


        self.play(Write(titulo), run_time=0.9)
        self.wait(0.4)
        self.play(Create(topicos[0]),
                         FadeIn(frase1), run_time=1.2)
        self.play(Create(seta1), run_time=1.2)
        self.play(Write(frase2), run_time=1.2)
        self.wait(0.5)
        self.play(Create(topicos[1]),
                  FadeIn(frase3), run_time=1.2)
        self.play(Create(seta2), run_time=1.2)
        self.play(Write(frase4), run_time=1.2)
        self.wait(0.5)
        self.play(Create(topicos[2]),
                  FadeIn(frase5), run_time=1.2)
        self.play(Create(seta3), run_time=1.2)
        self.play(Write(frase6), run_time=1.2)
        self.wait(0.5)
        self.play(FadeOut(*self.mobjects))
        self.wait()

class Exemplos(Scene):
    def construct(self):

        enunciado = Text('Considere a = 2 e b = 3')
        enunciado.move_to([-1.7, 2.6, 0])
        enunciado.scale(1.2)

        frase1 = Text('x = a * b++')
        frase1.move_to([-3.6, 0.3, 0])
        frase1.scale(1.2)

        frase2 = Text('x = a * ++b')
        frase2.move_to([-3.6, -1.5, 0])
        frase2.scale(1.2)

        frase1_nova = MarkupText('x = <span foreground="#AA77C7">2</span> * b++')
        frase1_nova.move_to([-3.6, 0.3, 0])
        frase1_nova.scale(1.2)

        frase1_nova2 = MarkupText('x = 2 * <span foreground="#AA77C7">3</span>++')
        frase1_nova2.move_to([-3.6, 0.3, 0])
        frase1_nova2.scale(1.2)

        seta1 =  Arrow(start=([-1.5, 0.3, 0]), end=([0.4, 0.3, 0]), color=YELLOW)

        resultado1 = Text('x=6')
        resultado1.next_to(seta1, RIGHT)
        resultado1.scale(1.1)

        frase1_nova3 = Text('x = 2 * 3++')
        frase1_nova3.move_to([-3.6, 0.3, 0])
        frase1_nova3.scale(1.2)

        resultado1_novo = Text(', b = 3+1 = 4')
        resultado1_novo.move_to([3.9, 0.2, 0])
        resultado1_novo.scale(1.1)

        frase2_nova = MarkupText('x = <span foreground="#AA77C7">2</span> * ++<span foreground="#AA77C7">3</span>')
        frase2_nova.move_to([-3.6, -1.5, 0])
        frase2_nova.scale(1.2)

        frase2_nova2 = MarkupText('x = 2 * ++<span foreground="#AA77C7">4</span>')
        frase2_nova2.move_to([-3.6, -1.5, 0])
        frase2_nova2.scale(1.2)

        seta2 = Arrow(start=([-1.5, -1.5, 0]), end=([0.4, -1.5, 0]), color=YELLOW)

        resultado2 = Text('x=8')
        resultado2.next_to(seta2, RIGHT)
        resultado2.scale(1.1)

        exemplo1 = MarkupText('<span foreground="#AA77C7">(</span>3 + 2<span foreground="#AA77C7">)</span> x 4 = 20')
        exemplo1.scale(1.8)

        exemplo2 = Text(' 3 + 2  x 4 = 20')
        exemplo2.scale(1.8)

        exemplo3 = Text(' 3 + 2  x 4 = 11')
        exemplo3.scale(1.8)

        enunciado2 = Text('Considere a = 2, b = 3, c = 4')
        enunciado2.move_to([-0.8, 2.6, 0])
        enunciado2.scale(1.2)

        frase3 = Text('x = a * b + c')
        frase3.move_to([-3.6, 0.3, 0])
        frase3.scale(1.2)

        frase4 = Text('x = a * (b + c)')
        frase4.move_to([-3.3, -1.5, 0])
        frase4.scale(1.2)

        frase3_nova = MarkupText('x = <span foreground="#AA77C7">2</span> * <span foreground="#AA77C7">3</span> +'
                                 ' <span foreground="#AA77C7">4</span>')
        frase3_nova.move_to([-3.6, 0.3, 0])
        frase3_nova.scale(1.2)

        seta3 =  Arrow(start=([-1.2, 0.3, 0]), end=([0.7, 0.3, 0]), color=YELLOW)

        resultado3 = Text('x=10')
        resultado3.next_to(seta3, RIGHT)
        resultado3.scale(1.1)

        frase3_nova2 = Text('x = 2 * 3 + 4')
        frase3_nova2.move_to([-3.6, 0.3, 0])
        frase3_nova2.scale(1.2)

        frase4_nova = MarkupText('x = <span foreground="#AA77C7">2</span> * (<span foreground="#AA77C7">3</span>'
                                 ' + <span foreground="#AA77C7">4</span>)')
        frase4_nova.move_to([-3.3, -1.5, 0])
        frase4_nova.scale(1.2)

        seta4 = Arrow(start=([-0.5, -1.5, 0]), end=([1.4, -1.5, 0]), color=YELLOW)

        resultado4 = Text('x=14')
        resultado4.next_to(seta4, RIGHT)
        resultado4.scale(1.1)

        frase4_nova2 = Text('x = 2 * (3 + 4)')
        frase4_nova2.move_to([-3.3, -1.5, 0])
        frase4_nova2.scale(1.2)


        self.play(Write(enunciado), run_time=1.2)
        self.play(Write(frase1),
                  Write(frase2), run_time=1.2)
        self.wait()
        self.play(TransformMatchingShapes(frase1, frase1_nova), run_time=1.2)
        self.wait(0.5)
        self.play(TransformMatchingShapes(frase1_nova, frase1_nova2), run_time=1.2)
        self.play(Create(seta1),run_time=1.2)
        self.play(Write(resultado1),
                  TransformMatchingShapes(frase1_nova2, frase1_nova3),run_time=1.2)
        self.wait(0.7)
        self.play(Write(resultado1_novo), run_time=1.2)
        self.wait(0.5)
        self.play(TransformMatchingShapes(frase2,frase2_nova), run_time=1.2)
        self.wait(0.3)
        self.play(TransformMatchingShapes(frase2_nova, frase2_nova2), run_time=1.2)
        self.play(Create(seta2),run_time=1.2)
        self.play(Write(resultado2))
        self.wait(0.5)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.5)
        self.play(FadeIn(exemplo1))
        self.wait()
        self.play(TransformMatchingShapes(exemplo1, exemplo2), run_time=1.2)
        self.play(FadeTransform(exemplo2, exemplo3), run_time=1.2)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.4)
        self.play(Write(enunciado2), run_time=1.2)
        self.play(Write(frase3),
                  Write(frase4), run_time=1.2)
        self.wait(0.8)
        self.play(TransformMatchingShapes(frase3, frase3_nova), run_time=1.2)
        self.play(Create(seta3),run_time=1.2)
        self.play(Write(resultado3),run_time=1.2)
        self.play(TransformMatchingShapes(frase3_nova, frase3_nova2), run_time=1.2)
        self.wait(0.5)
        self.play(TransformMatchingShapes(frase4, frase4_nova), run_time=1.2)
        self.wait(0.5)
        self.play(Create(seta4),
                  TransformMatchingShapes(frase4_nova, frase4_nova2),run_time=1.2)
        self.play(Write(resultado4),run_time=1.2)
        self.wait(0.5)
        self.play(FadeOut(*self.mobjects))
        self.wait()

class OperadoresRelacionais(Scene):
    def construct(self):

        frase = Text('Operadores Relacionais', color="#AA77C7")
        frase.scale(1.5)

        op_maioridade = Text('> e <')
        op_maioridade.move_to([-5, 0.7, 0])
        op_maioridade.scale(0.8)

        chaves1 = Brace(op_maioridade, RIGHT, color=YELLOW)

        explicacao = Text('comparação e maioridade/menoridade')
        explicacao.scale(0.8)
        explicacao.move_to([0.7, 0.7, 0])

        op_maior_igual = Text('>= e <=')
        op_maior_igual.move_to([-5.4, -0.5, 0])
        op_maior_igual.scale(0.6)

        chaves2 = Brace(op_maior_igual, RIGHT, color=YELLOW)

        explicacao2 = Text('comparação de maioridade/menoridade ou de igualdade')
        explicacao2.scale(0.6)
        explicacao2.move_to([0.8, -0.5, 0])

        op_igualdade =  Text('==')
        op_igualdade.scale(0.7)
        op_igualdade.move_to([-3.9, -1.7, 0])

        chaves3 = Brace(op_igualdade, RIGHT, color=YELLOW)

        explicacao3 = Text('comparação se dois valores são iguais')
        explicacao3.scale(0.7)
        explicacao3.move_to([0.9, -1.7, 0])

        igual = Text('=')
        igual.scale(0.8)
        igual.move_to([-3.9, -1.7, 0])

        erro = Cross(igual)
        erro.set_color(YELLOW)
        erro.scale(1.5)

        op_diferenca = Text('!=')
        op_diferenca.scale(0.7)
        op_diferenca.move_to([-4.8, -2.9, 0])

        chaves4 = Brace(op_diferenca, RIGHT, color=YELLOW)

        explicacao4 = Text('comparação se dois valores são diferentes um do outro')
        explicacao4.scale(0.6)
        explicacao4.next_to(chaves4, RIGHT)

        conjunto = VGroup(op_maioridade, chaves1, explicacao,op_maior_igual, chaves2, explicacao2,
                          op_igualdade, chaves3, explicacao3, igual, erro, op_diferenca, chaves4, explicacao4)
        conjunto.move_to([0, -0.5, 0])


        self.play(Write(frase))
        self.wait(0.5)
        self.play(frase.animate.move_to([0, 2.5, 0]).scale(0.8))
        self.play(Write(op_maioridade), run_time=1.2)
        self.play(Write(chaves1),
                  Write(explicacao), run_time=1.4)
        self.wait()
        self.play(Write(op_maior_igual), run_time=1.2)
        self.play(Write(chaves2),
                  Write(explicacao2), run_time=1.4)
        self.wait()
        self.play(Write(op_igualdade), run_time=1.2)
        self.play(Write(chaves3),
                  Write(explicacao3), run_time=1.4)
        self.wait(0.6)
        self.play(FadeTransform(op_igualdade, igual), run_time=1.2)
        self.wait(0.6)
        self.play(Create(erro))
        self.wait(0.8)
        self.play(FadeTransform(igual, op_igualdade),
                  FadeOut(erro), run_time=1.2)
        self.wait(0.5)
        self.play(Write(op_diferenca), run_time=1.2)
        self.play(Write(chaves4),
                  Write(explicacao4), run_time=1.4)
        self.wait()
        self.play(FadeOut(*self.mobjects))
        self.wait()

class OrdemPrecedenciaOperadores(Scene):
    def construct(self):

        ordem_precedencia = Text('Ordem de precedência')
        ordem_precedencia.set_color("#AA77C7")
        ordem_precedencia.scale(1.6)

        aritmeticos_frase = Text('Operadores aritméticos')
        aritmeticos_frase.scale(0.8)
        aritmeticos_frase.set_color("#AA77C7")
        aritmeticos_frase.move_to([-3, 2, 0])

        aritmeticos_ops = Text('+ , -, /, *, %')
        aritmeticos_ops.scale(0.8)
        aritmeticos_ops.next_to(aritmeticos_frase, DOWN * 3)

        conjunto_aritmeticos = VGroup(aritmeticos_frase, aritmeticos_ops)
        conjunto_aritmeticos.move_to([-3.2, -0.2, 0])

        relacionais_frase = Text('Operadores relacionais')
        relacionais_frase.scale(0.8)
        relacionais_frase.set_color("#AA77C7")
        relacionais_frase.move_to([3, 2, 0])

        relacionais_ops = Text('>,<,>=,<=,==,!=')
        relacionais_ops.scale(0.8)
        relacionais_ops.next_to(relacionais_frase, DOWN * 3)

        conjunto_relacionais = VGroup(relacionais_frase, relacionais_ops)
        conjunto_relacionais.move_to([3.2, -0.2, 0])

        exemplo = Text('x + 2 > 5')
        exemplo.scale(1.5)

        exemplo2 = MarkupText('x <span foreground="#AA77C7">+</span> 2 > 5')
        exemplo2.scale(1.5)

        exemplo3 = MarkupText('x + 2 <span foreground="#AA77C7">></span> 5')
        exemplo3.scale(1.5)

        exemplo4 = Text('int resultado = 2 + 2 > 2 * 3')
        exemplo4.scale(1.2)

        exemplo5 = MarkupText('int resultado = <span foreground="#AA77C7">2 + 2</span> > 2 * 3')
        exemplo5.scale(1.2)

        exemplo6 = MarkupText('int resultado = 2 + 2 > <span foreground="#AA77C7">2 * 3</span>')
        exemplo6.scale(1.2)

        exemplo7 = Text('int resultado =   4   >   6  ')
        exemplo7.scale(1.2)

        zero = Text('0')
        zero.scale(1.8)
        zero.move_to([-2, 0, 0])

        seta = Arrow(start=([-1, 0, 0]), end=([1, 0, 0]), color=YELLOW)
        seta.next_to(zero, RIGHT)

        falso = Text('Falso')
        falso.scale(1.8)
        falso.set_color("#AA77C7")
        falso.next_to(seta, RIGHT)


        self.play(Write(ordem_precedencia), run_time=0.9)
        self.wait(0.4)
        self.play(FadeOut(ordem_precedencia))
        self.play(Write(aritmeticos_frase), run_time=0.7)
        self.play(Write(aritmeticos_ops), run_time=0.7)
        self.wait(0.4)
        self.play(Write(relacionais_frase), run_time=0.7)
        self.play(Write(relacionais_ops), run_time=0.7)
        self.wait(0.4)
        self.play(conjunto_aritmeticos.animate.set_opacity(0.3),
                  conjunto_relacionais.animate.set_opacity(0.3))
        self.wait(0.5)
        self.play(conjunto_aritmeticos.animate.set_opacity(1))
        self.wait(0.5)
        self.play(conjunto_aritmeticos.animate.set_opacity(0.3),
                  conjunto_relacionais.animate.set_opacity(1))
        self.wait(0.5)
        self.play(conjunto_aritmeticos.animate.set_opacity(1))
        self.wait(0.5)
        self.play(FadeOut(*self.mobjects))
        self.play(Write(exemplo))
        self.play(TransformMatchingShapes(exemplo, exemplo2), run_time=1.2)
        self.play(TransformMatchingShapes(exemplo2, exemplo3), run_time=1.2)
        self.play(TransformMatchingShapes(exemplo3, exemplo))
        self.wait(0.4)
        self.play(FadeOut(*self.mobjects))
        self.play(Write(exemplo4))
        self.wait()
        self.play(TransformMatchingShapes(exemplo4, exemplo5), run_time=1.2)
        self.play(TransformMatchingShapes(exemplo5, exemplo6), run_time=1.2)
        self.play(TransformMatchingShapes(exemplo6, exemplo4), run_time=1.2)
        self.wait()
        self.play(TransformMatchingShapes(exemplo4, exemplo7), run_time=1.2)
        self.wait(0.5)
        self.play(FadeOut(*self.mobjects),
                  FadeIn(zero))
        self.play(Create(seta))
        self.play(Write(falso))
        self.wait(0.8)
        self.play(FadeOut(*self.mobjects))
        self.wait()

class BibliotecaMath(Scene):
    def construct(self):

        frase = Text('Operações e regras matemáticas')
        frase.set_color("#AA77C7")
        frase.scale(1.2)

        math = Text('math.h')
        math.scale(2)
        math.move_to([0, 0, 0])

        pow_texto = Text('pow()')
        pow_texto.scale(1.5)
        pow_texto.move_to([-1.5, 0, 0])

        pow_texto2 = Text('pow(x, y) = x ^ y')
        pow_texto2.scale(1.5)
        pow_texto2.move_to([0, 0, 0])

        pow_texto3 = Text('pow(2, 2) = 2 ^ 2')
        pow_texto3.scale(1.5)
        pow_texto3.move_to([0, 0, 0])

        pow_texto4 = Text('pow(2, 2) =  4 ')
        pow_texto4.scale(1.5)
        pow_texto4.move_to([0, 0, 0])

        sqrt_texto = Text('sqrt()')
        sqrt_texto.scale(1.5)
        sqrt_texto.move_to([-1.5, 0, 0])

        sqrt_texto2 = Text('sqrt(x²) = x')
        sqrt_texto2.scale(1.5)
        sqrt_texto2.move_to([0, 0, 0])

        sqrt_texto3 = Text('sqrt(9) = 3')
        sqrt_texto3.scale(1.5)
        sqrt_texto3.move_to([0, 0, 0])

        metodo_tolerancia = Text('Método da tolerância')
        metodo_tolerancia.scale(1.1)
        metodo_tolerancia.set_color("#AA77C7")
        metodo_tolerancia.move_to([0, 2.5, 0])

        fabs_texto = Text('fabs()')
        fabs_texto.scale(1.5)
        fabs_texto.move_to([-1.5, 0, 0])

        fabs_texto2 = Text('fabs(x) = |x|')
        fabs_texto2.scale(1.5)
        fabs_texto2.move_to([0, 0, 0])

        fabs_texto3 = Text('fabs(5.0 - 5.00002)')
        fabs_texto3.scale(1.5)
        fabs_texto3.move_to([0, 0, 0])

        fabs_texto4 = Text('fabs = |5.0 - 5.00002|')
        fabs_texto4.scale(1.5)
        fabs_texto4.move_to([0, 0, 0])

        fabs_texto5 = Text('fabs = |0.00002|')
        fabs_texto5.scale(1.5)
        fabs_texto5.move_to([0, 0, 0])

        fabs_texto6 = Text('|0.00002| < 0.0001')
        fabs_texto6.scale(1.5)
        fabs_texto6.move_to([0, 0, 0])

        chaves = Brace(fabs_texto6, DOWN, color=YELLOW)

        texto_chaves = Text('5.0 = 5.00002')
        texto_chaves.scale(1.2)
        texto_chaves.next_to(chaves, DOWN)


        self.play(Write(frase))
        self.wait(0.6)
        self.play(frase.animate.scale(0.8).move_to([0, 2.2, 0]))
        self.wait(0.8)
        self.play(AddTextLetterByLetter(math),
                  FadeOut(frase), run_time=2)
        self.wait(0.6)
        self.play(FadeOut(math))
        self.play(FadeIn(pow_texto))
        self.wait(0.8)
        self.play(TransformMatchingShapes(pow_texto, pow_texto2))
        self.wait(0.8)
        self.play(TransformMatchingShapes(pow_texto2, pow_texto3), run_time=1.2)
        self.wait(0.4)
        self.play(TransformMatchingShapes(pow_texto3, pow_texto4), run_time=1.2)
        self.wait(0.6)
        self.play(FadeOut(*self.mobjects))
        self.play(FadeIn(sqrt_texto))
        self.wait(0.8)
        self.play(TransformMatchingShapes(sqrt_texto, sqrt_texto2))
        self.wait(0.8)
        self.play(TransformMatchingShapes(sqrt_texto2,sqrt_texto3), run_time=1.2)
        self.wait(0.8)
        self.play(FadeOut(*self.mobjects))
        self.wait(0.8)
        self.play(Write(metodo_tolerancia))
        self.wait(0.8)
        self.play(FadeIn(fabs_texto))
        self.wait(0.8)
        self.play(TransformMatchingShapes(fabs_texto, fabs_texto2))
        self.wait()
        self.play(TransformMatchingShapes(fabs_texto2, fabs_texto3), run_time=1.2)
        self.wait()
        self.play(TransformMatchingShapes(fabs_texto3, fabs_texto4))
        self.wait()
        self.play(TransformMatchingShapes(fabs_texto4, fabs_texto5), run_time=1.2)
        self.wait()
        self.play(TransformMatchingShapes(fabs_texto5, fabs_texto6), run_time=1.2)
        self.wait()
        self.play(Write(chaves),
                  FadeIn(texto_chaves))
        self.wait()
        self.play(FadeOut(*self.mobjects))
        self.wait()

class Finalizacao(Scene):
    def construct(self):

        frase = Text('Operadores na linguagem C')
        frase.scale(1.3)
        frase.set_color("#AA77C7")

        erros = Text('Erros')
        erros.move_to([0, 2, 0])
        erros.scale(1.5)

        warnings = Text('Warnings')
        warnings.scale(1.5)

        comentarios = Text('Comentários')
        comentarios.move_to([0, -2, 0])
        comentarios.scale(1.5)


        self.play(Write(frase))
        self.wait()
        self.play(FadeOut(frase))
        self.play(Write(erros))
        self.wait(0.6)
        self.play(Write(warnings))
        self.wait(0.6)
        self.play(Write(comentarios))
        self.wait()
        self.play(FadeOut(*self.mobjects))
        self.wait()
