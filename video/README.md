# Kit de vídeo do KofTerm

Tudo que faz o comercial da 0.9.5, para reaproveitar no próximo. As regras de criação (personagem, ritmo, revisões, conferência) ficam na skill [video-kofterm](../.claude/skills/video-kofterm/SKILL.md).

| Pasta | O que tem |
|---|---|
| `mascote/` | KOFI com esqueleto: `KOFI.blend`, `kofi_rig.py` (corpo, olhos, pálpebras) e `kofi_vida.py` (olhar e bandeirinha) |
| `comercial-0.9.5/v5/cena.py` | A atuação: poses, pulos, olhares, quique na música |
| `comercial-0.9.5/v5/render.py` e `3d/` | Cenário e KOFI no Blender |
| `comercial-0.9.5/arte/e.html` | Placa, cartelas, câmera e letreiros |
| `comercial-0.9.5/telas/` | Gravações reais do terminal, com o usuário fictício `aluno@linux` |
| `comercial-0.9.5/audio/` e `v5/som.py` | Guia de áudio, voz do KOFI e efeitos |
| `comercial-0.9.5/monta_v5.py` | Montagem no DaVinci Resolve |

## O que não está aqui
- **Locução e música:** foram geradas em serviços com licença própria.
- **Fonte Inter:** baixe em <https://rsms.me/inter/> e salve como `comercial-0.9.5/fonte/InterVariable.ttf`.
- **Quadros, sons e vídeos gerados:** os scripts refazem.

## Como usar
Foi feito no Windows, com Git Bash, Blender 5.2, Node, Microsoft Edge, FFmpeg e DaVinci Resolve. Os scripts `.sh` procuram o Blender em `D:/Blender`; troque se o seu estiver em outro lugar.

```bash
cd video/comercial-0.9.5
python v5/cena.py                        # atuação -> v5/poses.json
bash v5/kofi.sh 2 480 20 k               # KOFI para o rascunho
bash v5/amostra.sh "1816,2226" 2         # folha de contato rápida
bash v5/rascunho.sh 1                    # rascunho em vídeo (precisa do áudio)
bash v5/final.sh && bash v5/quadros_f.sh # versão final, quadro a quadro
```

Para um vídeo novo, copie a pasta `comercial-0.9.5`, mude `cena.py` (o que o KOFI faz) e as listas `RP`, `LC` e `CHEIO` em `e.html` (o que a placa mostra e quando a câmera chega perto).
