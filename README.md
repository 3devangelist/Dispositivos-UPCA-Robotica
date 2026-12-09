# Dispositivos UPCA Robótica

Dispositivos e suportes para impressão 3D usados em robótica.

**Para os alunos:** [a jornada](#a-jornada-suporte-da-c270-vibe-modeled-no-blender-): como este suporte foi *vibe modeled* no Blender, em conversa com o Claude por MCP.

## Projetos

- [Celula UR5e](Celula%20UR5e/) — esquema da célula em Blender, com o UR5e (malhas oficiais, materiais e rig).
- [Suporte Camera Logitech C270](Suporte%20Camera%20Logitech%20C270/) — suporte da webcam Logitech C270 para perfil de alumínio 45×45 de ranhura 10: peças impressas articuladas (charneira M3, orelha M4, parafuso martelo M8), com os ângulos de rotação em GIF e MP4.

## A jornada: suporte da C270 "vibe modeled" no Blender 😃

Este repositório foi feito num só dia (2026-12-09) **a conversar**, e não a clicar.
O Ricardo Pereira descreveu em português o que queria (às vezes com uma foto ou um rabisco a vermelho por cima de um print), e o **Claude** (Anthropic, no Claude Code) modelou tudo **no Blender 5.2 através de MCP** (Model Context Protocol): um "cabo" que deixa a IA correr Python dentro do Blender aberto, ver o resultado e medir.

Chamamos-lhe **vibe modeling**: tu dizes a intenção, a IA modela, tu olhas e corriges. Os detalhes que contam (folgas, normas, sentido de aperto) continuam a ser teus.

![Suporte montado](Suporte%20Camera%20Logitech%20C270/imagens/suporte_montado.png)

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

1. **STEP** ([`cad/`](Suporte%20Camera%20Logitech%20C270/cad/)): abre no Fusion, FreeCAD, SolidWorks ou Onshape e edita como qualquer peça importada.
2. **Python** ([`cad/pecas_cadquery.py`](Suporte%20Camera%20Logitech%20C270/cad/pecas_cadquery.py)): os parâmetros estão no topo (`Chapa_E`, `Folga`, `Rasgo_L`, `L_E`, …). Muda, corre `python pecas_cadquery.py` e tens STEP e STL novos. Primeiro instala o CadQuery: `pip install cadquery`.
3. **Blender** ([`celula_ur.blend`](Celula%20UR5e/celula_ur.blend)): os mesmos parâmetros nos modificadores de Geometry Nodes, com a câmara e a célula à volta para ver folgas e ângulos.

Ver em 3D sem instalar nada: [VISTA_3D.md](Suporte%20Camera%20Logitech%20C270/VISTA_3D.md) (no GitHub) ou [vista3d/index.html](Suporte%20Camera%20Logitech%20C270/vista3d/) (descarrega a pasta e abre no browser, com cores e oclusão ambiente).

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

- Imprimir as duas peças ([STL aqui](Suporte%20Camera%20Logitech%20C270/stl/)), montar e testar na célula.

---

*Vibe modeled* por Ricardo Pereira com o Claude, por MCP no Blender.
