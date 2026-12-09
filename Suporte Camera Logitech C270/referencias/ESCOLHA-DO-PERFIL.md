# Porque escolhemos o perfil 45×45 ranhura 10

Decisão de 2026-12-09: **perfil 45×45 com ranhura de 10 mm** (referência CAD: Motedis 45x45L tipo B, ver [perfil-45x45-ranhura10/CREDITOS.md](perfil-45x45-ranhura10/CREDITOS.md)).

Não havia paquímetro: tudo foi tirado de fotos com régua e comparado com os desenhos dos fabricantes.

## 1. Ranhura 8 ou ranhura 10?

Primeira hipótese (descartada): ranhura 8, a mais comum nos perfis 40×40 de "maker".

![Medição da ranhura](perfil-ranhura-medicao.jpg)

| Indício | Observado | Conclusão |
|---|---|---|
| Abertura do rasgo na foto | cerca de 10–11 na régua | Ranhura 10 (numa ranhura 8 leria cerca de 8–9) |
| Parafuso de cabeça de martelo | rosca M8 (cerca de 7,7 mm), pescoço cerca de 9,4 mm, cabeça cerca de 18,4 mm | Pescoço para boca de 10 mm; M8 é o parafuso típico da ranhura 10 |
| Esquadro fundido com lingueta | lingueta que encaixa no rasgo | Típico dos sistemas de ranhura 10 |

**Resultado: ranhura 10.**

## 2. Que tamanho de face: 40, 45 ou 50?

Na foto da régua, com a régua pousada sobre a face (escala cerca de 105 px/cm):

| Troço | Leitura na régua |
|---|---|
| Abertura do rasgo | cerca de 11 |
| Aresta do perfil → fim do rasgo | cerca de 28 (leitura do Ricardo) |
| Face inteira, de aresta a aresta | cerca de 42,8 (medição nos píxeis) |

Comparação com os perfis de ranhura 10 normalizados:

| Perfil | Rasgo | Aresta → início do rasgo | Aresta → fim do rasgo | Face |
|---|---|---|---|---|
| 40×40 ranhura 10 | 10 | 15 | 25 | 40 |
| **45×45 ranhura 10** | **10** | **17,5** | **27,5** | **45** |
| 50×50 ranhura 10 | 10 | 20 | 30 | 50 |
| Leitura na foto | cerca de 11 | cerca de 17 | cerca de 28 | cerca de 42,8 |

- A leitura **aresta → fim do rasgo (cerca de 28)** é a que melhor bate, e bate com o **45** (27,5).
- A leitura da face inteira (cerca de 42,8) fica entre o 40 e o 45. Como a régua não estava encostada a toda a face e a foto tem perspetiva, esta leitura é a menos fiável.
- O 50×50 fica de fora: a face inteira cabe na foto e lê muito menos do que 50.

**Resultado: 45×45 ranhura 10.** É um pormenor para o suporte da câmara: a peça impressa encosta à face e centra-se na boca de 10 mm, e quem prende é o parafuso de martelo M8, que serve nos dois tamanhos. Se um dia se medir a face com paquímetro e der 40, basta mudar o parâmetro da largura da face.

## 3. O interior do rasgo

Por cima só se vê a boca; o interior fica escondido pelo lábio. Valores dos modelos CAD da Motedis (medidos na secção do STEP):

| Perfil Motedis tipo B ranhura 10 | Boca | Interior máximo | Lábio |
|---|---|---|---|
| 40×40 (descartado) | 10 | cerca de 23,5 | cerca de 4,5 |
| **45×45L** | **10** | **cerca de 23,1** | **cerca de 4–5,8** |

A cabeça de martelo de cerca de 18,4 mm roda e prende em qualquer um destes interiores.

## Fotos e ficheiros

- [perfil-ranhura-medicao.jpg](perfil-ranhura-medicao.jpg) — régua sobre a face, rasgo e esquadro
- [layout-celula-webcam.jpg](layout-celula-webcam.jpg) — esquema da célula e posição da câmara
- [perfil-45x45-ranhura10/](perfil-45x45-ranhura10/) — STEP escolhido, com créditos
- [descartado-perfil-40x40-ranhura10/](descartado-perfil-40x40-ranhura10/) — primeira hipótese, guardada como histórico
