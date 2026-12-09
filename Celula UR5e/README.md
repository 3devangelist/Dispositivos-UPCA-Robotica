# Célula UR5e

Esquema da célula robótica (UR5e, tapete, placa das peças, coluna da câmara) para posicionar o suporte da câmara.

## Ficheiro `celula_ur.blend` (Blender 5.2, unidades mm)

- Coleção `Robos_UR/ur5e`: UR5e com malhas oficiais e materiais (visíveis em Solid e Rendered).
- **Rig** `rig_ur5e`: 6 ossos, um por junta (`J1_base`, `J2_ombro`, `J3_cotovelo`, `J4_pulso1`, `J5_pulso2`, `J6_pulso3`).
  Cada osso roda só no eixo Y local, que é o eixo da junta; o ângulo em Y é o ângulo da junta do UR (0 = posição zero do UR).
  Pose atual: J2 = −90°, J3 = +90°, J4 = −90°, J5 = −90° (braço vertical, antebraço horizontal).
- **Controlo** `CTRL_ur5e`: cruz só de arestas na base, com seta para a frente (+X) e o nome do robô no chão. É o pai de tudo: mover ou rodar a cruz leva o robô inteiro (rig, malhas e nome). Não aparece no render.
- Coleções `ur3e`, `ur10e`, `ur16e`: os outros modelos da série e, também com rig, usados para comparar. Estão excluídas da vista (desligar a exclusão no Outliner para as ver).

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
- Fotos da célula: [../Suporte Camera Logitech C270/referencias](../Suporte%20Camera%20Logitech%20C270/referencias)
