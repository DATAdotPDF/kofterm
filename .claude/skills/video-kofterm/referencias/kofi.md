# KOFI: personagem e movimento

**Corpo:** caixinha de software azul com raios, nome KOFTERM, mini terminal sem texto, faixa verde, amarela e azul. Sem boca, braços ou pernas.
**Olhos:** os lisos de `mascote/kofi_rig.py`. A versão de poucos polígonos (`kofi_n64.py`) foi testada no rascunho 3 e recusada: brilho excessivo, ficou estranha.
**Personalidade:** saidinho, feliz, esperto, irônico com bom humor. Quase não fala.

## Olhar
- `mascote/kofi_vida.py: olhar(rig, alvo)` calcula a direção do olho até o alvo no mundo. Para encarar quem assiste, o alvo é a posição da câmera, mesmo com o corpo virado.
- Limitar o ângulo para a íris nunca sumir na borda.
- Ritmo: vê o fato, reage, olha para nós (0,3 a 0,5 s), volta para a tela.
- Olhar para dentro de um objeto só vale se algo acontece lá.

## Corpo (medido na referência, régua em `v5/vida.py`)
- Preparar para o lado contrário por 0,1 a 0,3 s; chegar rápido (0,13 s), passar do ponto e segurar.
- Olhos antes, corpo depois, topo atrasado em relação à base.
- Susto: encolhe e depois estica.
- Meta: quase parado em até 10% do tempo. Rascunho 1 tinha 45%, o 3 tinha 25% e o Pedro achou sem vida; o 4 tem 9%, igual à referência.
- **A música contagia:** ele quica na batida (`QUICA` em `v5/cena.py`), amassando ao tocar o chão. Pausar quando a ação pede o corpo livre (`CALMA`) e quando a música para.
- Giro do corpo (`yaw`) entre 6 e 34 enquanto houver placa.

## Expressões só com pálpebras
Feliz: a de baixo sobe. Dor: tudo fechado. Tonto: o olhar roda. Safadinho: as de cima sobem duas vezes.
Piscadinha para quem assiste: um olho só, 0,35 s, com som próprio (`audio/sfx/pisca.wav`). É a única hora em que os olhos fazem coisas diferentes.

## Itens
Itens ampliam a reação quando têm relação com o assunto. Já existe a bandeirinha do Brasil (`kofi_vida.bandeira`), usada em "KOF, a linguagem brasileira" e no final. Um item por vez.

## Fala
Sílabas inventadas, uma vogal e uma curva de tom por sílaba (`audio/voz_kofi.py`). O corpo pulsa junto com cada sílaba.
Usar quando a cena pede: ao explicar um comando, ele "explica" falando.
