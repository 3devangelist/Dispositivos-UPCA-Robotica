# Suporte Camera Logitech C270

Suporte impresso em 3D para montar a webcam Logitech C270 num perfil de alumínio 45×45 de ranhura 10.

## Estado

- [x] Escolher o tipo de perfil: **45×45 ranhura 10** ([porquê](referencias/ESCOLHA-DO-PERFIL.md))
- [x] CAD do perfil: STEP Motedis 45x45L tipo B ranhura 10 (não há DXF/DWG livre; o STEP serve de referência)
- [x] Modelo do robô da célula: UR5e ([Celula UR5e](../Celula%20UR5e/))
- [ ] Importar o modelo CAD da C270
- [ ] Modelar o suporte (sketches totalmente definidos, com parâmetros)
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

## Referências

- Logitech C270 (GrabCAD): https://grabcad.com/library/logitech-c270-webcam-1
- Robô Universal Robots, STEP oficial (precisa de conta):
  - UR3e: https://universal-robots.com/download/mechanical-e-series/ur3e/robot-step-file-ur3e-e-series
  - UR5e/UR7e: https://www.universal-robots.com/download/mechanical-e-series/ur5eur7e/robot-step-file-ur5eur7e-e-series/
- Perfis de ranhura 8 (já não servem, ficam como histórico):
  - Motedis 40×40 I-Type: https://www.motedis.es/en/Profile-40x40L-I-Type-slot-8
  - KJN 40×40: https://www.aluminium-profile.co.uk/40x40-itm-aluminium-profile-ir02603/
