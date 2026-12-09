# Célula UR5e

Esquema da célula robótica (UR5e, tapete, placa das peças, coluna da câmara) para posicionar o suporte da câmara.

## Ficheiro `celula_ur.blend` (Blender 5.2, unidades mm)

- Coleção `Robos_UR/ur5e`: UR5e com malhas oficiais e materiais (visíveis em Solid e Rendered). Fonte: [Universal Robots, ficheiros STEP da série e](https://www.universal-robots.com/download/mechanical-e-series/ur5eur7e/robot-step-file-ur5eur7e-e-series/).
- **Rig** `rig_ur5e`: 6 ossos, um por junta (`J1_base`, `J2_ombro`, `J3_cotovelo`, `J4_pulso1`, `J5_pulso2`, `J6_pulso3`).
  Cada osso roda só no eixo Y local, que é o eixo da junta; o ângulo em Y é o ângulo da junta do UR (0 = posição zero do UR).
  Pose atual: J2 = −90°, J3 = +90°, J4 = −90°, J5 = −90° (braço vertical, antebraço horizontal).
- **Controlo** `CTRL_ur5e`: cruz só de arestas na base, com seta para a frente (+X) e o nome do robô no chão. É o pai de tudo: mover ou rodar a cruz leva o robô inteiro (rig, malhas e nome). Não aparece no render.
- Coleções `ur3e`, `ur10e`, `ur16e`: os outros modelos da série e, também com rig, usados para comparar. Estão excluídas da vista (desligar a exclusão no Outliner para as ver).

## Cenas

- **`Modelos_UR`**: os robôs originais (UR3e, UR5e, UR10e, UR16e) com rig e controlo, na origem.
- **`Celula_UR5e`**: esquema da célula a partir das fotos, em blocos simples (coleção `Celula`). O robô é uma **instância** da coleção `ur5e` (`UR5e_instancia`): mexer no rig na cena `Modelos_UR` muda também a célula.

Medidas estimadas das fotos (mm, a confirmar):

| Elemento | Medida |
|---|---|
| Tampo da mesa do robô | 900 × 900, chapa de 10 com o topo a 850 (base do robô). Pernas 45×45 cortadas a 795, por baixo das travessas de cima; travessas X a todo o comprimento, as Y e as de baixo (a 150) entre perfis |
| Tapete (belt) | Correia fechada à volta de 2 rolos Ø60 com 1200 entre eixos (eixo a 920, topo da correia a 953), largura 220, atrás do robô. Rolo motor na ponta direita, com o motorredutor laranja alinhado com o eixo; rolo de reenvio na ponta esquerda; laterais em chapa de alumínio |
| Placa preta das peças | 450 × 320, a 870, centro a 700 do robô |
| Peças | 3 × Ø64 × 24, cada uma com 4 rebites de cabeça redonda (Ø10, 3 de altura, sem furo), um por quadrante a 15 do centro em X e Y. Uma cor por peça, RGB puro: `Peca_1` **vermelho** (1,0,0), `Peca_2` **verde** (0,1,0), `Peca_3` **azul** (0,0,1) |
| Coluna preta 45×45 | até 2000 de altura, a 260 do centro da placa |
| Perfis (todos) | Secção real do 45×45L B ranhura 10 da Motedis, tirada do STEP do fabricante (área 573 mm², com núcleo e furo central), esticada ao comprimento de cada perfil. A malha-molde é `Perfil45L_molde` |
| Perfil da câmara (o que falta) | 45×45, 295 em consola, encostado à face da coluna (sem a atravessar). Fixo com **1 esquadro 45 ranhura 10 por baixo** (Motedis S10BBR45, abas de 9,5) e, em cada aba, 1 parafuso DIN 912 M8x20 de sextavado interior, 1 anilha DIN 9021 M8 e 1 porca martelo M8. Tudo está preso ao comando `Carro_camera`, que só sobe e desce na coluna (Z entre 1150 e 1977,5) |
| C270 | por cima do centro da placa, cerca de 1020 acima das peças |

**Câmara virtual `Cam_C270`**: campo de visão como a C270 (cerca de 55° na diagonal, 48,8° na horizontal), 1280×720. É a câmara ativa da cena `Celula_UR5e`; a vista dela:

![Vista da C270](vista_c270.png)

## Medidas do UR5e (cinemática oficial)

| | mm |
|---|---|
| Altura do ombro (d1) | 162,5 |
| Braço (a2) | 425 |
| Antebraço (a3) | 392,2 |
| d4 / d5 / d6 | 133,3 / 99,7 / 99,6 |
| Alcance | 850 |

## Referências

- Robô: [referencias/ur5e/CREDITOS.md](referencias/ur5e/CREDITOS.md)
- Iluminação da cena `Celula_UR5e` (mundo `HDRI_fabrica`): [referencias/hdri/CREDITOS.md](referencias/hdri/CREDITOS.md). HDRI "Industrial Workshop Foundry" 1k do Poly Haven (CC0), embutido no .blend e com cópia em `referencias/hdri/`. O mundo antigo (`World`) continua no ficheiro.
- Fotos da célula: [../referencias](../referencias)
