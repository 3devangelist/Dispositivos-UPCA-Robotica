# Suporte Camera Logitech C270

Suporte impresso em 3D para montar a webcam Logitech C270 num perfil de alumínio 45×45 de ranhura 10.

**Ver em 3D:** descarrega o [`vista_3d_c270.html`](vista_3d_c270.html) e abre-o no browser.

**Para os alunos:** [a jornada](#a-jornada-suporte-da-c270-vibe-modeled-no-blender-): como este suporte foi *vibe modeled* no Blender, em conversa com o Claude por MCP.

## Estado

- [x] Escolher o tipo de perfil: **45×45 ranhura 10** ([porquê](referencias/ESCOLHA-DO-PERFIL.md))
- [x] CAD do perfil: STEP Motedis 45x45L tipo B ranhura 10 (não há DXF/DWG livre; o STEP serve de referência)
- [x] Modelo do robô da célula: UR5e ([Celula UR5e](Celula%20UR5e/))
- [x] Importar o modelo CAD da C270 (corpo do STEP do GrabCAD, endireitado)
- [x] Modelar o suporte (Geometry Nodes paramétrico, ancorado na geometria do STEP)
- [x] Verificar folgas e ângulos de rotação (ver abaixo)
- [x] Exportar STL das duas peças impressas (ver [STL para imprimir](#stl-para-imprimir))
- [ ] Imprimir e testar

## Requisitos (colega, 2026-12-09)

1. O perfil da câmara prende-se à coluna vertical e tem de **subir e descer** ao longo dela. O colega desenhou-o preso à face lateral da coluna, mas aceita a montagem atual (perfil encostado à coluna com esquadro 45 por baixo).
2. A câmara prende-se a esse perfil através do suporte impresso.
3. O suporte tem de deixar **ajustar a orientação da câmara**, para o caso de a câmara não ficar perpendicular à base:
   - **pitch** e **roll** são os mais importantes;
   - **yaw** é útil.

## Montagem

Perfil horizontal em consola, preso ao topo da coluna vertical (perfil preto) com esquadro.
A C270 fica na ponta, virada para baixo, sobre o tabuleiro das peças da célula do robô UR.

![Layout da célula](referencias/layout-celula-webcam.jpg)

## Perfil medido

- Ranhura de **10 mm** de abertura (perfil de ranhura 10, preto anodizado).
- Face de **45 mm**: 17,5 mm de cada lado do rasgo; aresta → fim do rasgo 27,5 mm (leitura na foto cerca de 28).
- Modelo de referência: [perfil 45×45L tipo B, ranhura 10 (Motedis, STEP)](referencias/perfil-45x45-ranhura10/CREDITOS.md).
- Fixação com parafuso de cabeça de martelo M8 (cabeça de cerca de 18,4 mm) e esquadro fundido.
- Análise completa com fotos e tabelas: [ESCOLHA-DO-PERFIL.md](referencias/ESCOLHA-DO-PERFIL.md). A primeira hipótese (40×40) ficou em `referencias/descartado-perfil-40x40-ranhura10/`.

![Medição da ranhura](referencias/perfil-ranhura-medicao.jpg)

## Suporte (estado atual)

![Suporte montado](imagens/suporte_montado.png)

Tudo está no [`celula_ur.blend`](Celula%20UR5e/celula_ur.blend), cena `Celula_UR5e`. Cada peça é um objeto com um modificador de Geometry Nodes. As medidas de encaixe são lidas da geometria de referência (patilha do STEP da C270, perfil, parafuso martelo), por isso as peças acompanham-se umas às outras.

### Peças impressas

| Objeto | Cor | Função | Parâmetros (valor atual) |
|---|---|---|---|
| `C270_charneira` | laranja | Chapa de 3 mm que abraça a patilha da câmara com dois cilindros coaxiais e sobe até uma orelha redonda com o furo M4 | `Chapa_E` 3, `Cil_D` 6, `Cil_C` 9 (a partir das faces da patilha), `Folga` 0,2 (axial, total), `Filete_R` 1,5, `Folga_Paraf` 0,2, `Furo_Rosca` 3, `Orelha_Paraf_D` 4, `Chanfro` 0,5, `Rasgo_L` 1,5, `Rasgo_A` 9, `Ponte_E` 0,45, `Ponte_Dist` 0,5 |
| `Suporte_L` | verde | L de 8 mm: aba vertical aparafusada à orelha (M4, porca embutida), aba horizontal debaixo do perfil (M8, parafuso martelo) | `L_E` 8, `Abaixo_Furo` 6,5, `Filete_L` 4, `Folga_Paraf` 0,2, `M_Orelha` 4, `M_Martelo` 8, `Porca_S` 7, `Porca_M` 3,2, `Folga_Porca` 0,05 |

Pormenores da peça laranja:

- **Furos do eixo M3:** do lado da cabeça, Ø3,4 (folga de 0,2 por lado); do outro lado, Ø3 para o parafuso roscar no plástico.
- **Rasgo de aperto** de 1,5 mm, passante, do eixo até 9 mm acima: ao apertar o M3, a chapa fecha e prende a patilha da câmara.
- **Ponte de suporte** de 0,45 mm, 0,5 mm acima do fundo do rasgo, só para a impressão; corta-se depois de imprimir.
- **Orelha:** altura igual à largura, topo em semicírculo tangente, furo M4 com folga (Ø4,4) no centro do arco.

Na câmara (`C270_corpo_CAD`, modificador `C270_traseira`): dois furos Ø7 (`Furo_D`) com 15 de profundidade (`Furo_C`), um de cada lado da patilha, coaxiais com ela.

### Ferragens

| Objeto | Norma | Medida |
|---|---|---|
| `C270_parafuso_M3` | DIN 912 (cabeça cilíndrica, sextavado interior) | M3x25 (`Paraf_L` 25) |
| `L_parafuso_M4` | DIN 912 | M4x12 (`Comp` 12) |
| `L_anilha_M4` | DIN 125 | M4 (Ø9 × Ø4,3 × 0,8), debaixo da cabeça do M4 |
| `L_porca_M4` | ISO 4032 | M4 (s 7 × 3,2), embutida no L com folga de 0,05 por lado |
| `Perfil_camera_parafuso_martelo` | cabeça de martelo, ranhura 10 | M8x30 (`Comp` 30, `Chanfro_Ponta` 0,5), a cerca de 40 mm do centro da chapa |
| `L_porca_M8` | ISO 4032 | M8 (s 13 × 6,8), debaixo do L |

As porcas têm o chanfro de 30° nas duas faces.

### STL para imprimir

| Ficheiro | Caixa (mm) | Volume | Triângulos |
|---|---|---|---|
| [`stl/C270_charneira_laranja.stl`](stl/C270_charneira_laranja.stl) | 6 × 25 × 28 | 1745 mm³ | 2760 |
| [`stl/Suporte_L_verde.stl`](stl/Suporte_L_verde.stl) | 51 × 25 × 19,5 | 11 823 mm³ | 1370 |

- Em milímetros, na orientação da montagem, com o canto da caixa na origem: a orientação na mesa escolhe-se no slicer.
- Malhas estanques, uma peça cada, sem triângulos de área nula. Foram verificadas também fora do Blender, lendo os próprios ficheiros.
- No GitHub, abrir um STL mostra-o num visualizador 3D que se pode rodar.

### Vista 3D e CAD editável

- **[`vista_3d_c270.html`](vista_3d_c270.html): um só ficheiro com o visualizador e o modelo lá dentro.** No GitHub carrega em *Download raw file* e abre-o com duplo clique no browser (precisa de internet para o three.js). Dá para enviar por email ou pôr no Moodle.
- **Visualizador GLB** ([`vista3d/`](vista3d/)): `montagem.glb` com as cores das peças e oclusão ambiente cosida no Blender (Cycles), centrado na câmara + suporte. Abre o `vista3d/index.html` no browser (funciona com duplo clique, sem servidor), ou importa o `.glb` em qualquer programa 3D. O GitHub não mostra GLB dentro do MD.
- **[Vista 3D em STL](VISTA_3D.md)**: modelo sem cores que roda dentro da página do GitHub.
- **STEP** para editar em qualquer CAD (Fusion, FreeCAD, SolidWorks, Onshape…): [`cad/C270_charneira_laranja.step`](cad/C270_charneira_laranja.step) e [`cad/Suporte_L_verde.step`](cad/Suporte_L_verde.step).
- **Script Python** que gera os STEP com os mesmos parâmetros do Blender: [`cad/pecas_cadquery.py`](cad/pecas_cadquery.py) (CadQuery). Muda um valor no topo do ficheiro e volta a correr:

  ```powershell
  pip install cadquery
  python pecas_cadquery.py
  ```

  Volumes do STEP contra o Blender: laranja 1745,1 / 1744,8 mm³, L 11 822,5 / 11 822,6 mm³.

### Verificação

- Sem interferências entre peças (BVH com as peças afastadas 0,01 mm, para separar contacto de sobreposição).
- Furos, filetes, chanfros e o rasgo confirmados com raios.
- A peça laranja continua a ser uma só peça (o rasgo não a parte).

## Ângulos de rotação

Medidos no Blender: as peças rodam grau a grau até haver contacto com o perfil, com o suporte ou com outra peça do próprio suporte.

| Eixo | O que roda | Limite | O que bate |
|---|---|---|---|
| M3 (charneira da câmara) | câmara | **+71° / −47°** | +: cabeça do parafuso M4; −: suporte L verde |
| M4 (orelha laranja) | câmara + peça laranja | **±21°** | peça laranja contra o L verde |
| M8 (parafuso martelo, vertical) | tudo abaixo do perfil | **360°** | não bate |

![Rotação no eixo M3](imagens/rotacao_m3.gif)
![Rotação no eixo M4](imagens/rotacao_m4.gif)
![Rotação no eixo M8](imagens/rotacao_m8.gif)

Versões em MP4 com fundo branco (para WhatsApp e apresentações): [M3](imagens/rotacao_m3.mp4), [M4](imagens/rotacao_m4.mp4), [M8](imagens/rotacao_m8.mp4).

## A jornada: suporte da C270 "vibe modeled" no Blender 😃

Isto foi feito em **cerca de 2 horas** (2026-12-09, das 14:45 às 16:47 pelos commits), **a conversar**, e não a clicar. Pelo meio, o professor Ricardo esteve a fazer outras coisas: a IA trabalha enquanto tu tratas do resto.
O professor Ricardo Pereira descreveu em português o que queria (às vezes com uma foto ou um rabisco a vermelho por cima de um print), e o **Claude** (Anthropic, no Claude Code) modelou tudo **no Blender 5.2 através de MCP** (Model Context Protocol): um "cabo" que deixa a IA correr Python dentro do Blender aberto, ver o resultado e medir.

Chamamos-lhe **vibe modeling**: tu dizes a intenção, a IA modela, tu olhas e corriges. Os detalhes que contam (folgas, normas, sentido de aperto) continuam a ser teus.

![Suporte montado](imagens/suporte_montado.png)

### O problema

Uma webcam Logitech C270 tem de ficar por cima do tabuleiro das peças de uma célula com um robô UR5e, presa a um perfil de alumínio que sobe e desce numa coluna. O colega pediu que a orientação da câmara se pudesse **ajustar** (pitch e roll, de preferência também yaw).

### O caminho, passo a passo

| # | Etapa | O que aprendemos |
|---|---|---|
| 1 | Fotos do perfil e da célula; medir a ranhura nas fotos | A primeira hipótese (40×40) estava errada: a medição deu **45×45 ranhura 10**. Medir antes de modelar. |
| 2 | Descarregar o STEP do perfil (Motedis) e as malhas oficiais do UR5e, com **créditos e licenças** | Tudo o que vem de fora fica em `referencias/` com um `CREDITOS.md`. |
| 3 | Montar a célula em blocos (mesa, tapete, peças, coluna) e pôr o robô com **rig** (um osso por junta) | Um esquema simples chega para decidir onde fica a câmara. |
| 4 | Perfil com a secção real, esquadro, parafusos DIN 912, porcas martelo, "carro" que sobe e desce | As ferragens são normalizadas: modelar pela norma, não "a olho". |
| 5 | Importar o CAD da C270 e endireitá-la | A peça de referência manda: tudo o resto se ancora nela. |
| 6 | Traseira da câmara: dois furos Ø7 coaxiais com a patilha | **Só o que foi pedido.** A primeira versão tinha cortes a mais e foi deitada fora. |
| 7 | Peça laranja (charneira): chapa de 3 mm, cilindros Ø6, filetes, orelha redonda com furo M4 | Iterações rápidas: 5 → 8 → 9 mm de comprimento, em segundos, porque é paramétrico. |
| 8 | Parafuso M3 de cabeça cilíndrica (DIN 912): folga de 0,2 do lado da cabeça, Ø3 para roscar no plástico | Pensar na montagem real: por onde entra a chave, onde rosca. |
| 9 | L verde de 8 mm com filetes de 4, porca M4 embutida (folga 0,05), parafuso martelo M8 na ranhura | Folgas pequenas e explícitas, com parâmetros. |
| 10 | Rasgo de aperto de 1,5 mm e ponte de 0,45 mm para a impressão | Desenhar para a impressora: a ponte segura o rasgo enquanto imprime e corta-se depois. |
| 11 | Teste de rotação: rodar grau a grau até bater | **M3 +71°/−47°, M4 ±21°, M8 360°.** Medido, não estimado. |
| 12 | Render em EEVEE com iluminação global e HDRI de fábrica (CC0), GIF e MP4 | Comunicar o resultado também faz parte do projeto. |
| 13 | Exportar as duas peças em STL e verificar os ficheiros fora do Blender | O primeiro STL tinha 56 arestas abertas: vértices quase duplicados, soldados em coordenadas grandes (x≈700 mm) onde a precisão cai. Soldar nas coordenadas locais resolveu. Verificar o ficheiro final, não só o modelo. |
| 14 | Redesenhar as duas peças em **Python (CadQuery)** e gerar **STEP** | O Blender trabalha em malhas; para editar num CAD é preciso um sólido. O mesmo script, com os mesmos parâmetros, dá STEP com o volume a bater com o Blender (diferença inferior a 0,02%). O filete automático do OCC falhou numa aresta: fez-se como no Blender, uma caixa menos um cilindro tangente. |
| 15 | Vista 3D no GitHub | Um bloco ```` ```stl ```` num ficheiro `.md` roda dentro da página. A câmara tinha 70 mil triângulos e foi simplificada para a vista ficar leve. |
| 16 | GLB com cores e **oclusão ambiente** | O GitHub não mostra GLB no MD, por isso foi para um visualizador próprio (three.js) em `vista3d/`. A oclusão foi calculada no Blender e guardada nas cores dos vértices: qualquer programa a mostra, sem efeitos especiais. |

### Queres editar as peças?

Tens três caminhos, do mais simples ao mais poderoso:

1. **STEP** ([`cad/`](cad/)): abre no Fusion, FreeCAD, SolidWorks ou Onshape e edita como qualquer peça importada.
2. **Python** ([`cad/pecas_cadquery.py`](cad/pecas_cadquery.py)): os parâmetros estão no topo (`Chapa_E`, `Folga`, `Rasgo_L`, `L_E`, …). Muda, corre `python pecas_cadquery.py` e tens STEP e STL novos. Primeiro instala o CadQuery: `pip install cadquery`.
3. **Blender** ([`celula_ur.blend`](Celula%20UR5e/celula_ur.blend)): os mesmos parâmetros nos modificadores de Geometry Nodes, com a câmara e a célula à volta para ver folgas e ângulos.

Ver em 3D sem instalar nada: [VISTA_3D.md](VISTA_3D.md) (no GitHub) ou [vista3d/index.html](vista3d/) (descarrega a pasta e abre no browser, com cores e oclusão ambiente).

### As regras que fizeram isto funcionar

1. **Paramétrico de verdade.** Cada peça é um modificador de *Geometry Nodes* com parâmetros com nome (`Chapa_E`, `Folga`, `Rasgo_L`, …). Mudar um número refaz a peça.
2. **Ancorar na geometria de referência.** As peças leem as faces da patilha do STEP, o fundo do perfil e o parafuso martelo. Se a câmara se mexer, o suporte vai atrás.
3. **Mínimo de parâmetros, nada de extras.** A IA tende a "ajudar" com coisas que ninguém pediu. Pede-se o que se quer e corta-se o resto.
4. **Verificar com números.** Sobreposições com BVH (peças afastadas 0,01 mm para separar contacto de choque), raios para confirmar furos e filetes, contagem de peças soltas.
5. **Gravar e fazer commit muitas vezes.** A meio do dia perdeu-se uma peça no Blender aberto. Recuperou-se a partir do ficheiro gravado e de uma cópia de segurança. Desde então: gravar a cada passo, git a cada etapa.
6. **Ver os comandos.** Tudo o que mexe no computador (instalar, converter, git) corre à vista no terminal.

### Como pedir a uma IA (o que resultou melhor)

- **Seja concreto:** "chapa de 3 mm que acaba em cilindros Ø6, coaxiais com a patilha, folga axial de 0,2 no total" funciona melhor do que "faz uma dobradiça".
- **Mostre:** um print com linhas vermelhas ("corta pelas linhas vermelhas") resolveu um mal-entendido que três frases não resolveram.
- **Corrija cedo:** "não percebeste" é uma instrução válida. Quanto mais cedo, menos se refaz.
- **Peça provas:** "mostra", "mede", "faz um teste de rotação". A IA tem de devolver números e imagens, não adjetivos.

### Ferramentas

- **Blender 5.2** com o add-on MCP (Geometry Nodes, EEVEE).
- **Claude Code** (Claude Opus 5.5) a falar com o Blender por MCP.
- **CadQuery** (Python) para os STEP editáveis.
- **Git/GitHub** para o histórico (cada passo acima é um commit: `git log`).
- STEP: Motedis (perfil), GrabCAD (C270), Universal Robots (UR5e). HDRI: Poly Haven (CC0).

### O que falta

- Imprimir as duas peças ([STL aqui](stl/)), montar e testar na célula.

---

*Vibe modeled* pelo professor Ricardo Pereira com o Claude, por MCP no Blender.

## Referências

- Logitech C270 (GrabCAD): https://grabcad.com/library/logitech-c270-webcam-1
- Perfil 45×45L tipo B, ranhura 10 (Motedis): https://www.motedis.es/en/Profile-45x45L-B-type-slot-10
- Esquadro 45 tipo B, ranhura 10 (Motedis): https://www.motedis.com/en/Bracket-45-B-Type-slot-10
- Perfil 40×40 tipo B, ranhura 10 (Motedis, descartado): https://www.motedis.es/en/Profile-40x40-B-type-slot-10
- HDRI *Industrial Workshop Foundry* (Poly Haven, CC0): ver [Celula UR5e/referencias/hdri/CREDITOS.md](Celula%20UR5e/referencias/hdri/CREDITOS.md)
- Robô Universal Robots, STEP oficial (precisa de conta):
  - UR3e: https://universal-robots.com/download/mechanical-e-series/ur3e/robot-step-file-ur3e-e-series
  - UR5e/UR7e: https://www.universal-robots.com/download/mechanical-e-series/ur5eur7e/robot-step-file-ur5eur7e-e-series/
- Perfis de ranhura 8 (já não servem, ficam como histórico):
  - Motedis 40×40 I-Type: https://www.motedis.es/en/Profile-40x40L-I-Type-slot-8
  - KJN 40×40: https://www.aluminium-profile.co.uk/40x40-itm-aluminium-profile-ir02603/
