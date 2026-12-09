"""Peças impressas do suporte da Logitech C270, em CadQuery (Python -> STEP editável).

Redesenho das peças modeladas em Geometry Nodes no Blender (celula_ur.blend), com os
mesmos parâmetros. Gera um STEP e um STL por peça e imprime volume e caixa para
comparar com o modelo do Blender.

Uso:   python pecas_cadquery.py [pasta_de_saida]
Requer: pip install cadquery

Unidades em mm. Eixos como nos STL do repositório (orientação da montagem):
  peça laranja: X = espessura da chapa, Y = eixo da charneira, Z = para cima
  L verde:      X = ao longo do perfil, Y = largura, Z = para cima
"""
import math
import os
import sys

import cadquery as cq

# ---------------------------------------------------------------------------
# Peça laranja: charneira (C270_charneira)
# ---------------------------------------------------------------------------
CHARNEIRA = dict(
    Chapa_E=3.0,          # espessura da chapa
    Cil_D=6.0,            # diâmetro dos cilindros da charneira
    Cil_C=9.0,            # comprimento de cada cilindro, a contar da face da patilha
    Folga=0.2,            # folga axial total entre cilindros e patilha
    Folga_Paraf=0.2,      # folga radial por lado nos furos de passagem
    Paraf_D=3.0,          # M3 do eixo
    Furo_Rosca=3.0,       # furo para o M3 roscar no plástico
    Filete_R=1.5,         # filete entre cilindros e chapa
    Orelha_Paraf_D=4.0,   # M4 da orelha
    Rasgo_L=1.5,          # largura do rasgo de aperto
    Rasgo_A=9.0,          # altura do rasgo acima do eixo
    Ponte_E=0.45,         # espessura da ponte de suporte (só para imprimir)
    Ponte_Dist=0.5,       # distância da ponte ao fundo do rasgo
)
# Referência da câmara (patilha do STEP da C270, medida no Blender)
PATILHA = dict(
    Largura=7.0,          # largura da patilha ao longo do eixo
    Topo=3.036,           # topo da patilha acima do eixo
)


def charneira(p=CHARNEIRA, ref=PATILHA):
    E, R = p["Chapa_E"], p["Cil_D"] / 2
    W = ref["Largura"] + 2 * p["Cil_C"]            # largura total = altura da orelha
    Lc = p["Cil_C"] - p["Folga"] / 2               # comprimento útil de cada cilindro
    z_entalhe = ref["Topo"] + p["Folga"] / 2       # topo do entalhe por cima da patilha

    # Chapa: retângulo do eixo até meia altura + semicírculo tangente (altura = largura)
    base = cq.Workplane("YZ").workplane(offset=-E / 2)
    chapa = (base.center(W / 2, W / 4).rect(W, W / 2).extrude(E)
             .union(base.center(W / 2, W / 2).circle(W / 2).extrude(E)))
    # Entalhe para a patilha entre os cilindros
    chapa = chapa.cut(cq.Workplane("XY").box(E + 2, W - 2 * Lc, R + z_entalhe + 1, centered=(True, False, False))
                      .translate((0, Lc, -R - 1)))
    # Cilindros coaxiais com a patilha
    for y0 in (0.0, W - Lc):
        chapa = chapa.union(cq.Workplane("XY").add(
            cq.Solid.makeCylinder(R, Lc, cq.Vector(0, y0, 0), cq.Vector(0, 1, 0))))
    # Filetes entre cilindros e faces da chapa: caixa menos um cilindro de raio Filete_R
    # tangente à face da chapa e ao cilindro (o fillet automático do OCC falha nesta aresta)
    Rf = p["Filete_R"]
    cz = math.sqrt((R + Rf) ** 2 - (E / 2 + Rf) ** 2)       # altura do centro do filete
    tx, tz = (E / 2 + Rf) * R / (R + Rf), cz * R / (R + Rf)  # tangência no cilindro
    for y0 in (0.0, W - Lc):
        for s in (-1, 1):
            caixa = cq.Workplane("XY").box(tx - E / 2, Lc, cz - tz, centered=False).translate((E / 2, y0, tz))
            if s < 0:
                caixa = caixa.mirror("YZ")
            furo = cq.Workplane("XY").add(cq.Solid.makeCylinder(Rf, Lc + 2, cq.Vector(s * (E / 2 + Rf), y0 - 1, cz), cq.Vector(0, 1, 0)))
            chapa = chapa.union(caixa.cut(furo))
    # Furos do eixo: passagem com folga do lado da cabeça (y=0), Ø3 para roscar do outro lado
    d_pass = p["Paraf_D"] + 2 * p["Folga_Paraf"]
    chapa = chapa.cut(cq.Workplane("XY").add(cq.Solid.makeCylinder(d_pass / 2, Lc + 1, cq.Vector(0, -0.5, 0), cq.Vector(0, 1, 0))))
    chapa = chapa.cut(cq.Workplane("XY").add(cq.Solid.makeCylinder(p["Furo_Rosca"] / 2, Lc + 1, cq.Vector(0, W - Lc - 0.5, 0), cq.Vector(0, 1, 0))))
    # Rasgo de aperto, passante, do eixo até Rasgo_A
    chapa = chapa.cut(cq.Workplane("XY").box(E + 2, p["Rasgo_L"], p["Rasgo_A"] + R + 1, centered=(True, True, False))
                      .translate((0, W / 2, -R - 1)))
    # Ponte de suporte dentro do rasgo
    z_p = z_entalhe + p["Ponte_Dist"]
    chapa = chapa.union(cq.Workplane("XY").box(E, p["Rasgo_L"], p["Ponte_E"], centered=(True, True, False))
                        .translate((0, W / 2, z_p)))
    # Furo M4 com folga no centro do arco da orelha
    d_m4 = p["Orelha_Paraf_D"] + 2 * p["Folga_Paraf"]
    chapa = chapa.cut(cq.Workplane("XY").add(cq.Solid.makeCylinder(d_m4 / 2, E + 2, cq.Vector(-E / 2 - 1, W / 2, W / 2), cq.Vector(1, 0, 0))))
    # Eixo da charneira em (x=R, z=R), como nos STL
    return chapa.translate((R, 0, R))


# ---------------------------------------------------------------------------
# Peça verde: suporte em L (Suporte_L)
# ---------------------------------------------------------------------------
SUPORTE_L = dict(
    L_E=8.0,              # espessura do L
    Abaixo_Furo=6.5,      # quanto a aba vertical desce abaixo do centro do furo M4
    Filete_L=4.0,         # filetes (canto interior, arestas de baixo e da ponta)
    Folga_Paraf=0.2,      # folga radial por lado nos furos
    M_Orelha=4.0,         # parafuso da orelha (M4)
    M_Martelo=8.0,        # parafuso martelo (M8)
    Porca_S=7.0,          # porca M4 ISO 4032: medida entre faces
    Porca_M=3.2,          # porca M4 ISO 4032: altura
    Folga_Porca=0.05,     # folga por lado no alojamento da porca
)
# Referências da montagem (medidas no Blender)
MONTAGEM = dict(
    Largura=25.0,         # largura da peça laranja (o L tem a mesma)
    Furo_ao_Perfil=13.04, # do centro do furo M4 da orelha ao fundo do perfil
    Martelo_X=38.497,     # da face da orelha ao eixo do parafuso martelo
)


def suporte_l(p=SUPORTE_L, ref=MONTAGEM):
    E, W, R = p["L_E"], ref["Largura"], p["Filete_L"]
    zf = p["Abaixo_Furo"]                          # centro do furo M4 (z=0 no fundo da aba vertical)
    zp = zf + ref["Furo_ao_Perfil"]                # face de cima, encostada ao perfil
    zh = zp - E                                    # face de baixo da aba horizontal
    xm = ref["Martelo_X"]
    x1 = xm + W / 2                                # ponta da aba horizontal

    vert = cq.Workplane("XY").box(E, W, zp, centered=False)
    hori = cq.Workplane("XY").box(x1, W, E, centered=False).translate((0, 0, zh))
    l = vert.union(hori)
    # Filete côncavo no canto interior (aresta paralela a Y em x=E, z=zh)
    l = l.edges(cq.selectors.BoxSelector((E - 0.1, -0.1, zh - 0.1), (E + 0.1, W + 0.1, zh + 0.1))).fillet(R)
    # Arestas de baixo da aba vertical (paralelas a X em z=0) e da ponta (paralelas a Z em x=x1)
    l = l.edges(cq.selectors.BoxSelector((-0.1, -0.1, -0.1), (E + 0.1, W + 0.1, 0.1))).edges("|X").fillet(R)
    l = l.edges(cq.selectors.BoxSelector((x1 - 0.1, -0.1, zh - 0.1), (x1 + 0.1, W + 0.1, zp + 0.1))).edges("|Z").fillet(R)
    # Furo M4 com folga, ao longo de X
    d4 = p["M_Orelha"] + 2 * p["Folga_Paraf"]
    l = l.cut(cq.Workplane("XY").add(cq.Solid.makeCylinder(d4 / 2, E + 2, cq.Vector(-1, W / 2, zf), cq.Vector(1, 0, 0))))
    # Alojamento sextavado da porca M4, a partir da face interior (x=E)
    s = p["Porca_S"] + 2 * p["Folga_Porca"]
    prof = p["Porca_M"] + p["Folga_Porca"]
    hexa = (cq.Workplane("YZ").workplane(offset=E - prof).center(W / 2, zf)
            .polygon(6, 2 * s / math.sqrt(3)).extrude(prof + 1))   # vértices em ±Y, faces planas em cima e em baixo
    l = l.cut(hexa)
    # Furo M8 com folga, vertical, para o parafuso martelo
    d8 = p["M_Martelo"] + 2 * p["Folga_Paraf"]
    l = l.cut(cq.Workplane("XY").add(cq.Solid.makeCylinder(d8 / 2, E + 2, cq.Vector(xm, W / 2, zh - 1), cq.Vector(0, 0, 1))))
    return l


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
    os.makedirs(out, exist_ok=True)
    for nome, peca in (("C270_charneira_laranja", charneira()), ("Suporte_L_verde", suporte_l())):
        cq.exporters.export(peca, os.path.join(out, nome + ".step"))
        cq.exporters.export(peca, os.path.join(out, nome + "_cadquery.stl"), tolerance=0.01, angularTolerance=0.1)
        sol = peca.val()
        bb = sol.BoundingBox()
        print(f"{nome}: volume {sol.Volume():.1f} mm3, caixa {bb.xlen:.2f} x {bb.ylen:.2f} x {bb.zlen:.2f}, "
              f"solidos {len(peca.solids().vals())}, valido {sol.isValid()}")
