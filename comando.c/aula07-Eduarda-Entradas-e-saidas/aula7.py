from manim import *
from customTerminal import CustomTerminal

config.background_color="#1E1E1E"
Text.set_default(font = "Manrope", disable_ligatures=True)
MarkupText.set_default(font = "Manrope", disable_ligatures=True)
Circumscribe.set_default(color=WHITE)
Indicate.set_default(color="#AA77C7")

ROXO = "#AA77C7"
VERDE = "#98C379"
FUNDO = "#2A2A2E"
FUNDO_CENA = "#1E1E1E" 
VERMELHO = "#E06C75"



def fix_cap(mob):
    for m in mob.family_members_with_points():
        m.set_cap_style(CapStyleType.BUTT)
    return mob

def TX(texto, **kwargs):
    return fix_cap(Text(texto, **kwargs))

def T2(texto, **kwargs):
    return fix_cap(Tex(texto, **kwargs))

def criaCapitulo(cena : Scene, titulo : Text, descricao = Text(""), numero = 1, comFade = False):
    if cena.mobjects:
        cena.play(*[obj.animate.set_opacity(0) for obj in cena.mobjects])
    ntext = Text(
        f"Capítulo {numero}",
        color=WHITE,
        font="Segoe UI",
        weight=THIN,
        font_size=80
    ).scale(0.5)

    grupoCompleto = VGroup(ntext, titulo, descricao)

    grupoCompleto.arrange(DOWN, buff=0.75)
    grupoCompleto[-1].move_to(grupoCompleto[-2].get_bottom()+[0,-0.25,0], aligned_edge=UP)

    grupoCompleto.center()

    if comFade:
        anim = LaggedStart(
            FadeIn(ntext, shift=UP * 0.3),
            FadeIn(titulo, shift=UP * 0.3),
            FadeIn(descricao, shift=UP * 0.3),
            lag_ratio=0.5
        )

        animR = LaggedStart(
            FadeOut(descricao, shift=DOWN * 0.3),
            FadeOut(titulo, shift=DOWN * 0.3),
            FadeOut(ntext, shift=DOWN * 0.3),
            lag_ratio=0.25
        )
    else:
        anim = Write(descricao)
        
        animR = AnimationGroup(FadeOut(descricao), FadeOut(titulo), FadeOut(ntext))

    if not comFade:
        cena.add(ntext)
        cena.wait(0.6)
        cena.add(titulo)
        cena.wait(0.3)
    cena.play(anim, rate_func=rate_functions.ease_in_out_back, run_time=1)
    cena.wait(1)
    cena.play(animR)
    cena.remove(grupoCompleto)
    cena.play(*[obj.animate.set_opacity(1) for obj in cena.mobjects])
    
    cena.wait()
 
 
def icone_teclado(cor=ROXO):
    corpo = RoundedRectangle(
        width=1.7, height=1.0, corner_radius=0.14,
        color=cor, stroke_width=3, fill_color=FUNDO, fill_opacity=1,
    )
    teclas = VGroup(*[
        RoundedRectangle(width=0.15, height=0.15, corner_radius=0.03, stroke_width=0,
                         fill_color=GRAY_B, fill_opacity=0.9)
        for _ in range(21)
    ]).arrange_in_grid(rows=3, cols=7, buff=0.07)
    espaco = RoundedRectangle(width=0.9, height=0.14, corner_radius=0.03, stroke_width=0,
                              fill_color=GRAY_B, fill_opacity=0.9)
    interior = VGroup(teclas, espaco).arrange(DOWN, buff=0.09).move_to(corpo)
    return VGroup(corpo, interior)
 
 
def icone_arquivo(L=1.0, A=1.25, D=0.3, R=0.06):
    corpo = Polygon(
        [-L / 2, A / 2, 0], [L / 2 - D, A / 2, 0], [L / 2, A / 2 - D, 0],
        [L / 2, -A / 2, 0], [-L / 2, -A / 2, 0],
        color=ROXO, stroke_width=3, fill_color=FUNDO, fill_opacity=1,
    ).round_corners(R)
    gabarito = RoundedRectangle(
        width=D + 1, height=D + 1, corner_radius=R,
    ).move_to([L / 2 - D, A / 2 - D, 0], aligned_edge=DL)
    dobra = Intersection(
        corpo, gabarito,
        color=ROXO, stroke_width=3, fill_color=ROXO, fill_opacity=0.5,
    )
    linhas = VGroup(*[
        Line(LEFT * 0.28, RIGHT * 0.28, color=GRAY_B, stroke_width=3) for _ in range(3)
    ]).arrange(DOWN, buff=0.14).move_to(corpo.get_center() + DOWN * 0.18)
    return VGroup(corpo, dobra, linhas)
 

def T(texto, **kw):
    """Text que guarda a string original em .src (o .text do Manim pode perder os espaços)
    e sem ligaduras, para as letras baterem sempre com os índices."""
    kw.setdefault("disable_ligatures", True)       # 1 letra = 1 índice (sem "fi", "fl"...)
    t = Text(texto, **kw)
    t.src = texto
    return t


def printf_colorido(txt, escala):
    # tudo entre as aspas (aspas incluídas) fica verde
    trecho = txt[txt.index('"'): txt.rindex('"') + 1]
    return Text(
        txt,
        font_size=80,
        t2c={trecho: GREEN, "(": BLUE, ")": BLUE, ";": BLUE},
    ).scale(escala)

class Aula7(Scene):
    def construct(self):
        #cenas

        Puts.construct(self)
        Capitulo3.construct(self)
        scanfBiblioteca.construct(self)
        Scanf.construct(self)
        ResumoAula7.construct(self)
        Creditos.construct(self)
        
class Puts(Scene):
    def construct(self):
        titulo = Text("puts()", font_size = 80).scale(0.8)
        titulo.move_to(ORIGIN)

        subtitulo = Text("Função de saída", color = ROXO, font_size = 80).scale(0.42)
        subtitulo.next_to(titulo, DOWN, buff=0.26)

        self.play(Write(titulo))
        self.play(FadeIn(subtitulo, shift=UP * 0.5))
        self.wait(1)
        self.play(FadeOut(subtitulo))
        self.play(titulo.animate.move_to([0,2.5,0]))
        self.wait(0.3)

        # ---------- puts() -> put + string ----------
        Y = 2.5
        # Partes do título original
        puts_txt = titulo[:4]          # "puts"
        parenteses = titulo[4:]        # "()"

        # Palavras finais
        put = Text("put", font_size=80, color=BLUE).scale(0.8)
        string = Text("string", font_size=80, color=BLUE).scale(0.8)
        dividido = VGroup(put, string).arrange(RIGHT, buff=0.3).move_to([0, Y, 0])
        put_final = dividido[0]
        string_final = dividido[1]

        # Posição inicial do "ring" (vem de cima/lado, rápido)
        ring_start = string_final.get_center() + UP * 3

        # "string" começa como "s" + "ring" para encaixar com o "puts"
        ring = Text("ring", font_size=80, color=BLUE).scale(0.8)
        ring.move_to(ring_start)

        # 1) "()" sai por cima da tela + "ring" entra rapidamente
        self.play(
            parenteses.animate.shift(UP * 4),
            ring.animate.move_to(
                puts_txt.get_right() + RIGHT * (ring.width / 2 + 0.02)
            ),
            run_time=0.35,
            rate_func=rush_from,
        )
        self.remove(parenteses)

        # Agora temos "puts" + "ring" = "putsring"; reagrupa visualmente
        junto = VGroup(puts_txt, ring)

        # 2) Separa em "put" e "string" com ease out bounce
        self.play(
            ReplacementTransform(junto, dividido),
            run_time=0.9,
            rate_func=rate_functions.ease_out_bounce,
        )
        self.wait(0.4)

        # 3) Reverte rapidamente para puts()
        titulo = Text("puts()", font_size=80).scale(0.8).move_to([0, Y, 0])
        self.play(
            ReplacementTransform(dividido, titulo),
            run_time=0.5,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        self.titulo = titulo
        self.wait(0.3)

        # ---------- resto do código (inalterado) ----------
        editor = RoundedRectangle(
            corner_radius=0.15, width=9, height=0.9,
            fill_color="#252526", fill_opacity=1,
            stroke_color=GRAY_D, stroke_width=2,
        ).move_to([0, 1.3, 0])
 
        codigo = Text(
            'puts("Estude com o Comando");', font_size=80,
            t2c={"puts": ROXO, '"Estude com o Comando"': "#98C379"},
        ).scale(0.36).move_to(editor)

        terminal = CustomTerminal(width=9, height=2.0, font_size=28)
        terminal.move_to([0, -0.75, 0])
        terminal.cursor.stretch_to_fit_width(0.12).stretch_to_fit_height(0.34)
        terminal.cursor.set_opacity(0)
 
        self.play(FadeIn(editor))
        self.play(Write(codigo), run_time=0.7)
        self.play(FadeIn(terminal))
        self.wait(0.5)

        # Saída na primeira linha
        self.play(terminal.animate_typing("Estude com o Comando", typing_speed=0.09))
        self.wait(2)
 
        # \n surge em destaque
        saida = terminal.text_container[-1]
        nl = Text("\\n", font_size=80, color=ROXO).scale(0.36)
        nl.next_to(saida, RIGHT, buff=0.2)
        terminal.text_container.add(nl)
 
        self.play(GrowFromCenter(nl))
        self.play(Indicate(nl, color=WHITE))
        self.wait(0.5)

         # Cursor vai para a linha seguinte
        proxima = terminal.add_line("Estude com o Comando")
        proxima.set_opacity(0)
        proxima.set_y(saida.get_y() - 0.5)

        self.play(FadeOut(nl), rate_func=rate_functions.ease_in_out_cubic)
 
        aviso = Text(
            "Pulou a linha automaticamente", font_size=80, color=YELLOW
        ).scale(0.33).move_to(terminal.bg.get_bottom() + DOWN * 0.35, aligned_edge=UP)
        self.play(FadeIn(aviso, shift=UP * 0.2))

        self.wait(2)

        terminal.cursor.clear_updaters()
        terminal.cursor.set_opacity(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob is not titulo]
        )

        X_ESQ, X_DIR, Y_TOPO = -3.5, 3.5, 2.5

        printf_titulo = Text("printf()", font_size=80).scale(0.8).move_to([X_ESQ, Y_TOPO, 0])
        divisor = Line([0, 3.3, 0], [0, -3.3, 0], color=ROXO, stroke_width=20, cap_style = CapStyleType.ROUND)
 
        # Divide a tela em duas colunas
        self.play(
            titulo.animate(rate_func=rate_functions.ease_in_cubic).move_to([X_DIR, Y_TOPO, 0]),
            FadeIn(printf_titulo, shift=RIGHT * 0.5)
        )
        self.play(Create(divisor))
        self.wait(0.5)
      

        # Coluna esquerda
        def linha(spec, var):
            s = Text(spec, font_size=40, color=ROXO)
            seta = Arrow(ORIGIN, RIGHT * 0.8, buff=0, color=YELLOW,
                         stroke_width=3, tip_length=0.2)
            v = Text(var, font_size=34, color=WHITE)
            return VGroup(s, seta, v).arrange(RIGHT, buff=0.35)
 
        linhas = VGroup(linha("%d", "idade"), linha("%s", "nome"))
        linhas.arrange(DOWN, buff=0.7, aligned_edge=LEFT).move_to([X_ESQ, 0.4, 0])

        self.play(
            LaggedStart(
                *[FadeIn(l, shift=RIGHT * 3) for l in linhas],
                lag_ratio=0.35,
                run_time=1.0,
            )
        )
        self.wait(0.4)
 
                # Coluna direita
        texto = TX('"Aula de Entradas e Saídas"', font_size=80, color="#98C379").scale(0.36)
        texto.move_to([X_DIR, 0, 0])
        texto.set_y(linhas[0].get_y())
        self.play(Write(texto), run_time=0.9)
        self.wait(0.3)

        # \n entra DENTRO das aspas: a aspa final abre espaço para ele
        corpo = texto[:-1]   # Aula de Entradas e Saídas (sem a aspa final)
        aspas = texto[-1]    # aspa de fechamento

        nl2 = Text("\\n", font_size=80, color=ROXO).scale(0.36)
        extra = nl2.width + 0.1   # espaço que o \n ocupa

        # posição final do \n: logo depois do corpo, já deslocado para a esquerda
        nl2.next_to(corpo.get_right() + LEFT * extra / 2, RIGHT, buff=0.05)

        self.play(
            corpo.animate.shift(LEFT * extra / 2),
            aspas.animate.shift(RIGHT * extra / 2),
            GrowFromCenter(nl2),
            run_time=0.3,
            rate_func=rate_functions.ease_out_cubic,
        )
        self.wait(0.3)

        # "Não formata" desce de cima e a caixa é criada em seguida (lagged)
        aviso2 = Text("Não formata", font_size=80, color=YELLOW).scale(0.30)
        aviso2.next_to(texto, DOWN, buff=0.6)
        aviso2.set_x(X_DIR)

        caixa = (
            SurroundingRectangle(
                aviso2,
                corner_radius=0.3,
                buff=0.2
            )
            .set_stroke(YELLOW_E, width=2)
            .set_fill(YELLOW, opacity=0.1)
        )

        self.play(
            LaggedStart(
                FadeIn(aviso2, shift=DOWN * 0.5, rate_func=rate_functions.ease_out_cubic),
                Create(caixa, rate_func=rate_functions.ease_out_cubic),
                lag_ratio=0.5,
                run_time=0.8,
            )
        )

        self.wait(2)

        self.play(*[FadeOut(m) for m in self.mobjects])
 
class Capitulo3(Scene):
    def construct(self):
        titulo = Text(" Inputs / Entradas", weight=BOLD, t2c={"/":"#AA77C7"}, font_size = 100).scale(0.6)
        descr = Text("Recebendo dados", weight=BOLD, font_size = 100).scale(0.3)

        criaCapitulo(self, titulo, descr, 3)

        
class scanfBiblioteca(Scene):
    def construct(self):
        TAM_TITULO = 80 * 0.8              # tamanho dos títulos (80 com scale 0.8)
        ESC_TITULO = TAM_TITULO / 44       # fator para o fgets virar título

        # Biblioteca stdio.h: arquivo com a aba dobrada
        L, A, D = 2.1, 2.8, 0.55    # largura, altura e tamanho da dobra
        R = 0.1                     # raio dos cantos arredondados

        corpo = Polygon(
            [-L / 2, A / 2, 0], [L / 2 - D, A / 2, 0], [L / 2, A / 2 - D, 0],
            [L / 2, -A / 2, 0], [-L / 2, -A / 2, 0],
            color=ROXO, stroke_width=3, fill_color="#2A2A2E", fill_opacity=1,
        ).round_corners(R)

        gabarito = RoundedRectangle(
            width=D + 1, height=D + 1, corner_radius=R,
        ).move_to([L / 2 - D, A / 2 - D, 0], aligned_edge=DL)

        dobra = Intersection(
            corpo, gabarito,
            color=ROXO, stroke_width=3, fill_color=ROXO, fill_opacity=0.5,
        )

        stdio = Text("stdio.h", font_size=44).move_to(corpo.get_center() + DOWN * 0.15)
         
        biblioteca = VGroup(corpo, dobra, stdio).move_to([0, 1.4, 0])

        self.play(Create(corpo), run_time=1)
        self.play(GrowFromCenter(dobra), Write(stdio), run_time=0.8)
        self.wait(0.5)

        # scanf() saí do stdio.h
        pos_scanf = np.array([-2.4, -0.9, 0])

        scanf = Text("scanf()", font_size=44)

        scanf.scale(0.5).move_to(biblioteca.get_center())

        biblioteca.set_z_index(2)
        self.add(scanf)

        self.play(
                scanf.animate(rate_func=rate_functions.ease_out_cubic)
                     .scale(1 / 0.5).move_to(pos_scanf), run_time=1.0,
        )
        self.wait(1)

        self.play(
            Indicate(scanf, scale_factor=1.3, color=ROXO),
        )
        self.play(scanf.animate.set_color(ROXO))
        self.wait(0.8)
    
        self.play(
            FadeOut(biblioteca, shift=UP * 0.3),
        )

        self.play(scanf.animate.move_to(ORIGIN).scale(2.2), run_time=1.2)
        self.wait(1)
    
        # segunda parte
        self.play(
            scanf.animate.scale(ESC_TITULO / 2.2)
            .move_to([0, 2.5, 0])
            .set_color(WHITE),
            run_time=1.2,
        )
        self.wait(0.3)

        # segunda parte da cena

        tipos = [
            ("int", BLUE_D, "42"),
            ("float", RED_E , "3.14"),
            ("double", LIGHT_PINK, "3.141592"),
             ("char", GREEN_C, "'A'"),
        ]

        def criar_card(nome, cor, exemplo):
            caixa = RoundedRectangle(
                width=2.2, height=2.4, corner_radius=0.2, color=cor, fill_color=cor, fill_opacity=0.15, stroke_width=3
            )
            rotulo_nome = Text(nome, font_size=30, color=cor, weight=BOLD, disable_ligatures=True)
            rotulo_exemplo = Text(exemplo, font_size=26)
            conteudo = VGroup(rotulo_nome, rotulo_exemplo).arrange(DOWN, buff=0.5)
            conteudo.move_to(caixa.get_center())
            return VGroup(caixa, conteudo)

        def flash_card(card, cor):
            caixa = card[0]
            contorno = (
                caixa.copy()
                .set_fill(opacity=0)
                .set_stroke(color=ManimColor(cor).darker(0.6), width=7)
            )
            return ShowPassingFlash(contorno, time_width=0.6)
        
        cards = VGroup(*[criar_card(n, c, e) for n, c, e in tipos])
        cards.arrange(RIGHT, buff=0.5).move_to(ORIGIN)

        for card in cards:
            card.shift(DOWN * 5) #posição inicial na tela
        

        scan = Text("Scan formatted", t2c = {"Scan": ROXO, "formatted": BLUE}, font_size = 80).scale(0.8).move_to([0, 2.5, 0])

        scanf_original = scanf.copy()

        self.play(
            ReplacementTransform(scanf, scan),
            run_time=0.8,
        )
        self.wait(0.5)

        self.play(
            ReplacementTransform(scan, scanf_original),
            run_time=0.8,
        )
        
        for card in cards:
            self.play(card.animate.shift(UP * 5), run_time = 0.5)
            self.wait(0.2)

        # flash nos cards, um de cada vez com um pequeno atraso entre eles
        self.play(
            LaggedStart(
                *[flash_card(card, cor) for card, (_, cor, _) in zip(cards, tipos)],
                lag_ratio=0.25,
            ),
            run_time=2,
        )

        self.wait(1)
        
        direcoes = [
            UL,     #int 
            LEFT,   #float
            DOWN,   #char
            RIGHT,  #double
            UR      #void
        ]

        animacao = [
            card.animate.shift(direcao * 8).rotate(PI / 6 * (1 if i % 2 == 0 else -1))
            for i, (card, direcao) in enumerate(zip(cards, direcoes))
        ]

        self.play(*animacao, FadeOut(scanf_original), run_time = 1.5, rate_func=rate_functions.ease_in_cubic)
      

class Scanf(Scene):
    def construct(self):
        scanfVar = Text('scanf("especificadores", &variavel);', font_size=80).scale(0.44).move_to(ORIGIN)
      
        scanfIdade = Text('scanf("%d", &idade);', font_size=80).scale(0.8)
        p_d, p_i = scanfIdade[6:10], scanfIdade[12:18]
        
        scanfVar.set_color(WHITE)

        self.play(Write(scanfVar))
        self.wait(0.2)
        self.play(ReplacementTransform(scanfVar, scanfIdade), run_time=1.2)
        self.play(p_d.animate.set_color(GREEN))
        self.play(p_i.animate.set_color(ROXO))
        self.play(Indicate(scanfIdade[12], color=YELLOW))
        self.play(
            scanfIdade.animate.shift(UP * 2.5)
        )

        dados = [
            ["tipo", "printf", "scanf"],
            ["int", "%d", "%d"],
            ["float", "%f", "%f"],
            ["double", "%f", "%lf"],
            ["char", "%c", "%c"]
        ]

        # Dimensões das células
        largura = [2.4, 2.4, 2.4]
        altura = 0.75

        tabela = VGroup()
        celula_lf = None

        for i, linha_dados in enumerate(dados):
            linha = VGroup()

            for j, valor in enumerate(linha_dados):

                # Retângulo da célula
                fundo = Rectangle(
                    width=largura[j],
                    height=altura,
                    stroke_color=GREY_B,
                    stroke_width=1.5,
                    fill_color=BLUE if i == 0 else (
                        GREY_E if i % 2 == 1 else GREY_D
                    ),
                    fill_opacity=0.6
                )

                # Texto da célula
                texto = Text(
                    valor,
                    font_size=80,
                    color=WHITE
                ).scale(0.3)

                texto.move_to(fundo.get_center())

                celula = VGroup(fundo, texto)
                linha.add(celula)

                # Guarda a célula %lf
                if i == 3 and j == 2:
                    celula_lf = celula

            linha.arrange(RIGHT, buff=0)
            tabela.add(linha)

        tabela.arrange(DOWN, buff=0)
        tabela.move_to(ORIGIN + DOWN * 0.8)
        
        self.play(
            LaggedStart(
                *[FadeIn(celula) for celula in tabela[0]],
                lag_ratio=0.2
            )
        )

        for linha in tabela[1:]:
            self.play(
                LaggedStart(
                    *[FadeIn(celula) for celula in linha],
                    lag_ratio=0.15
                ),
                run_time=0.6
            )

        self.play(
            Indicate(celula_lf, color=ROXO, scale_factor=1.15)
        )
        self.play(celula_lf[0].animate.set_fill(ROXO, opacity=0.6))
        self.wait(2)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # média das 4 provas
        code = '''#include <stdio.h>

int main(){
    float p1, p2, p3, p4;
    double media;
    
    printf("Digite as notas das 4 provas: \\n");
    scanf("%f%f%f%f", &p1, &p2, &p3, &p4);
    
    media = (p1 + p2 + p3 + p4)/4.0;
    printf("\\nMEDIA: %.2f\\n", media);
    
    return 0;
}
'''
        
        codigo = Code(
            code_string=code, 
            language="c",
            formatter_style="material",
            add_line_numbers=False,
            background="rectangle", 
            background_config={
                "fill_opacity": 0,
                "stroke_width": 0
                }
        ).scale(0.8).move_to(ORIGIN)

        self.play(
            LaggedStart(
                *[Write(linha) for linha in codigo.code_lines],
                lag_ratio=0.1
            )
        )

        self.play(codigo.animate.shift(UP * 1).scale(1))

        # Criar terminal
        terminal = CustomTerminal(
            width=8,
            height=1.8,
            font_size=20
        )

        # Aumentar o espaçamento entre as linhas
        terminal._place_line = lambda line: (
            line.move_to(
                terminal.bg.get_corner(UL) + RIGHT * 0.2 + DOWN * 0.3,
                aligned_edge=UL
            ) if len(terminal.text_container) == 0 else
            line.next_to(
                terminal.text_container[-1],
                DOWN,
                buff=0.2,
                aligned_edge=LEFT
            )
        )

        terminal.move_to(DOWN * 2.3)

        self.play(FadeIn(terminal))

        # Mensagem e entrada das notas
        self.play(
            terminal.animate_typing(
                "Digite as notas das 4 provas: ",
                typing_speed=0.04
            )
        )
        self.play(
            terminal.animate_typing(
                "5.5 7.5 3.0 6.0",
                typing_speed=0.08
            )
        )

        self.wait(1)

        # Resultado
        self.play(
            terminal.animate_typing(
                "MEDIA: 5.50",
                typing_speed=0.08
            )
        )
        # Impedir que o updater reposicione o cursor
        terminal.cursor.clear_updaters()

        # Posicionar cursor abaixo da média
        self.play(
            terminal.cursor.animate.move_to(
                terminal.text_container[-1].get_left()
                + DOWN * 0.35
            )
        )

        terminal.cursor.set_opacity(1)

        # %.2f 
        linha_media = codigo.code_lines[10]
        especificador = linha_media[16:20]

        self.play(Indicate(especificador, color=ROXO, scale_factor=1.4))
        self.wait(0.3)

        terminal.cursor.set_opacity(0)   # o cursor já está sem updater

        self.play(
            codigo.animate.scale(0.6).move_to([-3.6, 1.4, 0]),
            run_time=1,
        )

        def limpar_terminal():
            antigas = list(terminal.text_container)
            if antigas:
                self.play(*[l.animate.set_opacity(0) for l in antigas], run_time=0.4)
                terminal.text_container.remove(*antigas)

        def nova_linha_terminal(txt):
            return Text(txt, font="Monospace", font_size=terminal.font_size)

        printf_f = printf_colorido('printf("%f", media);', 0.4)
        printf_f.move_to([3.3, 1.8, 0])

        self.play(Write(printf_f))

        limpar_terminal()
        self.play(terminal.animate_typing("MEDIA: 5.500000", typing_speed=0.08))
        self.wait(1)

        printf_2f = printf_colorido('printf("%.2f", media);', 0.4)
        printf_2f.move_to(printf_f.get_center())

        linha_antiga = terminal.text_container[-1]
        linha_nova = nova_linha_terminal("MEDIA: 5.50")
        linha_nova.move_to(linha_antiga.get_left(), aligned_edge=LEFT)

        # tira a linha do terminal para a transformação não desmontá-lo
        terminal.text_container.remove(linha_antiga)
        self.add(linha_antiga)

        self.play(
            TransformMatchingShapes(printf_f, printf_2f),
            TransformMatchingShapes(linha_antiga, linha_nova),
            run_time=1.2,
        )

        # devolve a linha nova para dentro do terminal
        self.remove(linha_nova)
        terminal.text_container.add(linha_nova)
        self.wait(0.3)

        ponto_dois = printf_2f[8:12]
        brace = Brace(ponto_dois, DOWN, color=ROXO, buff=0.1)
        texto_brace = Text("2 casas decimais", font_size=80, color=ROXO).scale(0.24)
        texto_brace.next_to(brace, DOWN, buff=0.15)

        self.play(GrowFromCenter(brace), run_time=0.6)
        self.play(Write(texto_brace))
        self.wait(2)

        limpar_terminal()

        # tira tudo da tela, menos o terminal
        self.play(
            *[FadeOut(m) for m in self.mobjects if m is not terminal]
        )

        self.play(terminal.animate.shift(UP * 0.5))

        printf_arred = printf_colorido('printf("%.1f", 5.78);', 0.5)
        printf_arred.move_to([0, 1.2, 0])

        self.play(Write(printf_arred))

        seta = Arrow(
            printf_arred.get_bottom() + DOWN * 0.15,
            terminal.get_top() + UP * 0.15,
            color=ROXO, buff=0, stroke_width=4, tip_length=0.2
        )
        texto_seta = Text("arredonda", font_size=80, color=ROXO).scale(0.28)
        texto_seta.next_to(seta, RIGHT, buff=0.3)

        self.play(GrowArrow(seta), run_time=0.7)
        self.play(terminal.animate_typing("5.8", typing_speed=0.1))

        self.play(Write(texto_seta))

        # cursor volta a piscar no fim da saída
        terminal.cursor.add_updater(terminal._update_cursor_position)
        self.wait(2)
        self.play(*[FadeOut(m) for m in self.mobjects])

        teclado = icone_teclado()
        teclado.scale(1.5)

        pergunta = Text("E para ler textos?", font_size=80).scale(0.6)

        tecladoPerg = VGroup(teclado, pergunta).arrange(DOWN, buff=0.5).move_to(ORIGIN)

        self.play(GrowFromCenter(teclado), run_time=0.8)
        self.play(FadeIn(pergunta, shift=UP * 0.5))
        self.wait(1.5)

        proxima = Text("Próxima aula", color=ROXO, font_size=80).scale(0.6)
        proxima.move_to(pergunta.get_center())

        self.play(ReplacementTransform(pergunta, proxima), run_time=1)
        self.play(Indicate(proxima, color=ROXO, scale_factor=1.2))
        self.wait(2)

        self.play(*[FadeOut(m) for m in self.mobjects])


class ResumoAula7(Scene):
    def construct(self):
        titulo = Text("Resumo da aula", font_size=80).scale(0.7).move_to([0, 2.5, 0])
        self.play(Write(titulo))
        self.wait(0.4)
 

        itens = [
            ("Escape sequences", "Representam caracteres especiais", BLUE),
            ("Especificadores", "Definem o formato dos dados", YELLOW),
            ("stdio.h", "Entrada e saída padrão", PINK),
            ("puts()", "Imprime e pula linha", ROXO),
            ("printf()", "Saída formatada", VERDE),
            ("scanf()", "Recebe dados pelo teclado", ORANGE)
        ]
        cartoes = VGroup()
        for nome, legenda, cor in itens:
            c = RoundedRectangle(width=4.2, height=1.5, corner_radius=0.2, color=cor,
                                    fill_color=cor, fill_opacity=0.15, stroke_width=3)
            n = Text(nome, font_size=80, color=cor, weight=BOLD, disable_ligatures=True).scale(0.4)
            l = Text(legenda, font_size=80, color=WHITE).scale(0.23)
            cartoes.add(VGroup(c, VGroup(n, l).arrange(DOWN, buff=0.2).move_to(c)))
        cartoes.arrange_in_grid(rows=2, cols=3, buff=0.4).move_to(ORIGIN)

        self.play(LaggedStart(*[GrowFromCenter(c) for c in cartoes], lag_ratio=0.2), run_time=2.4)
        self.wait(1)

        animacao = []
        for i, card in enumerate(cartoes):
            # direção: do centro da tela para onde o cartão está (sai "para fora")
            direcao = normalize(card.get_center())
            giro = PI / 6 * (1 if i % 2 == 0 else -1)
            animacao.append(
                card.animate.shift(direcao * 9).rotate(giro)
            )

        self.play(*animacao, FadeOut(titulo), run_time=1.5, rate_func=rate_functions.ease_in_cubic)

        pdf = SVGMobject("svgs/pdf.svg")        
        exercicios = Text("Checar exercícios", t2c={"exercícios": PURPLE}, font_size=80).scale(0.44)
        grupo =  VGroup(pdf, exercicios).arrange(DOWN, buff=0.3).move_to(ORIGIN)
        self.play(GrowFromCenter(pdf))
        self.play(FadeIn(exercicios, shift=UP * 0.5))
        self.wait()
        self.play(FadeOut(*self.mobjects))


        #FINAL
        text = Text("Para a próxima aula:", font_size = 45)
        text2 = Text("Operadores matemáticos", t2c={"Operadores": PURPLE}, font_size=50)
        rawTitle = VGroup(text, text2).arrange(DOWN, aligned_edge = LEFT, buff = 0.2)

        self.play(Write(text), run_time = 1.5)
        self.play(Write(text2), run_time = 1.5)
        self.wait()

class Creditos(Scene):
    def construct(self):
        #creditos
        logo = ImageMobject("images/icon_c.png").scale(0.2)
        logoOrigin=logo.copy().move_to(UP*8).rotate(PI)
        cursor=ImageMobject("images/cursor.png").move_to(DOWN*6+LEFT*2).scale(0.05)
        titulo=Text("Créditos", font_size=80)
        titulo.color="#AA77C7"

   
        diretor = VGroup(T2("Diretor", color = "#AA77C7", font_size=60), T2("Rainier R. Waki", font_size=50)).arrange(DOWN, buff=0.3)
        tutor = VGroup(T2("Tutor", color = "#AA77C7", font_size=60), T2("Alyson V. Isaluski", font_size=50)).arrange(DOWN, buff=0.3)
        animadores = VGroup(
            T2("Animadores", color = "#AA77C7", font_size=60),
            VGroup(
                T2("Eduarda dos R. Mendes", font_size=50),
                T2("Leandro M. M. Hyeda", font_size=50)
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        editor = VGroup(T2("Editor", color = "#AA77C7", font_size=60), T2("Felipe O. Camargo", font_size=50)).arrange(DOWN, buff=0.3)
        roteirista = VGroup(
            T2("Roteiristas", color = "#AA77C7", font_size=60),
            VGroup(
                T2("Alyson V. Isaluski", font_size=50),
                T2("Pedro H. M. Staichaka", font_size=50)
            ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        redator = VGroup(T2("Redator", color = "#AA77C7", font_size=60), T2("Rainier R. Waki", font_size=50)).arrange(DOWN, buff=0.3)
        utfpr = ImageMobject("images/utfpr.png").scale(0.7)
        
        creditos = VGroup(diretor, tutor, redator, animadores).scale(0.6)
        creditos2= VGroup(editor, roteirista).scale(0.6)

        for bloco in creditos:
            if isinstance(bloco, VGroup):
                bloco.arrange(DOWN, aligned_edge=LEFT)

        for bloco in creditos2:
            if isinstance(bloco, VGroup):
                bloco.arrange(DOWN, aligned_edge=LEFT)

        creditos.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        creditos.to_edge(LEFT, buff=0.5).shift(UP*0.2)

        creditos2.arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        creditos2.to_edge(LEFT, buff=0.5).shift(UP*0.2)

        utfpr.scale(0.4)
        utfpr.move_to(DOWN*3.5)
        utfpr.to_edge(LEFT, buff=0.5)

        self.play(
            logoOrigin.animate.become(logo),
            run_time=2
        )

        # Cursor aparece e se move
        self.play(cursor.animate.move_to(ORIGIN+RIGHT*0.25+DOWN*0.45))
        self.play(cursor.animate.scale(0.8), run_time=0.1, rate_func=linear)  # Clica
        self.play(cursor.animate.scale(1.2), run_time=0.1, rate_func=linear)  #

        # Vinheta Puxada
        self.play(
            GrowFromCenter(Rectangle(color="#0A0A0A", fill_opacity=1, width=20, height=10), run_time=0.5)
        )

        # Nomes e Cargos
        self.play(Write(creditos),FadeIn(utfpr))
        self.wait()
        self.play(FadeOut(creditos))
        self.play(Write(creditos2))
        self.wait()
        self.play(FadeOut(creditos2),FadeOut(utfpr))