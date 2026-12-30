---
name: video-kofterm
description: Como fazer vídeo do KofTerm com o mascote KOFI (comercial, versão nova, corte curto). Use antes de escrever roteiro, animar o KOFI, montar placa e cartelas, fazer som ou conferir rascunho. Traz as decisões do Pedro, os erros já cometidos e a lista de conferência.
---

# Vídeo do KofTerm

Leia inteiro antes de começar. Depois de cada revisão do Pedro, anote aqui o que mudou e por quê.
Detalhes: `referencias/kofi.md` (personagem e movimento), `referencias/montagem.md` (placa, câmera, som, conferência), `referencias/revisoes.md` (histórico).

## Ordem de aprovação
1. Roteiro em texto. 2. Rascunho animado leve. 3. Versão final. Nunca pular etapa nem exportar a final sem pedido.
Trocar o vídeo do site, publicar post ou mandar mensagem: só com um sim claro para aquela ação.

## O que o vídeo precisa dizer
BAIXE, USE e DEVOLVA. Cada tela mostra uma coisa que a pessoa entende sozinha.
- Termo interno não entra na tela: "corte transversal", "1 de 3", nome de cena, número de cartela.
- Afirmação técnica precisa ser verdadeira e estar no README. Ingredientes reais: KOF, BASH, LINUX. Piada não ocupa lugar de fato.
- A surpresa merece destaque: ocupa o espaço vazio, em cor forte, junto com a palavra da locução.

## Regras que mais causaram reprovação
1. **O corpo do KOFI fica voltado para o assunto.** Placa à direita, corpo à direita. O olhar só tem dois destinos: a tela ou quem assiste.
2. **Placa e cartela são um desenho só.** A câmera chega perto e se afasta. Nunca trocar o conteúdo no caminho.
3. **Toda reação tem motivo na cena.** Deslizar sem razão, olhar para o chão e girar à toa foram recusados.
4. **A ação termina antes de a câmera sair.** Ex.: ele pula no BAIXAR, volta ao lugar, e só então a câmera entra.
5. **Tempo de leitura:** letreiro curto, 3 s; tela de terminal, 6 s.
6. **Cartela cheia e KOFI se misturam.** Só KOFI ou só cartela foi recusado; alternar sem história também.

## Limites
Personagens de jogos são referência: medir e aprender pode; usar modelo, animação ou som deles no produto, não.
Gravações de tela usam o usuário fictício `aluno@linux`.

## Onde está cada coisa
- **Kit reaproveitável:** `video/` no repositório (`video/README.md` explica como começar um vídeo novo).
- **Pasta de trabalho do Pedro:** `build/video/`, fora do Git, com voz, música, quadros e o projeto final.
- **DaVinci:** projeto "KofTerm 0.9.5 - Nova Formula", linha do tempo "Comercial 0.9.5 v1".

## Publicação (depois do sim do Pedro)
1. Site: versão leve em `site/media/`, com capa e um cartão de 1200x627. O vídeo novo entra no topo da seção e os anteriores continuam.
2. Página própria (`site/nova-formula/`): é o link dos posts, porque mostra capa ao compartilhar.
3. Release: anexar o MP4 e citar o vídeo no texto. Não mexer nos arquivos de instalação nem no `SHA256SUMS`.
4. README nos dois idiomas, diário (`docs/JOURNAL.md`) e esta skill.
   Só trocar links de release, README e post depois que a página nova abrir. Em 30/12/2026 a fila do GitHub Actions parou por horas e os links deram 404.
   Plano B que não depende da fila: vídeo abaixo de 20 MB em `site/media/`, aberto por `https://cdn.jsdelivr.net/gh/DATAdotPDF/kofterm@main/site/media/ARQUIVO.mp4`.
5. Conferir no ar, sem login: o vídeo toca, a capa aparece, os links abrem.
6. O post do LinkedIn fica escrito para o Pedro publicar.
