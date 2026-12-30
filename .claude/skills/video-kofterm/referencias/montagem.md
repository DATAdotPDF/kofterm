# Montagem, som e conferência

## Placa, cartela e câmera
- Cartela é uma página de 1920x1080 desenhada dentro da placa, que tem a mesma proporção (16:9). Um elemento só, um relógio só (`LC`), do início ao fim da placa.
- Chegar perto: recuo curto, dispara e freia, 0,56 s. Afastar: 0,56 s. Desfocar cenário e KOFI, nunca o texto.
- Toda volta usa o mesmo movimento com som de vento. Corte seco na volta foi recusado.
- A câmera só volta ao normal antes da próxima virada da placa: fim da volta < início da virada.
- Texto que já entrou fica parado: sem crescimento contínuo.
- Peça que gira precisa ser desenhada em volta do próprio centro. O caractere `*` não é centrado; desenhar o segredo do cofre como forma.
- Três movimentos bastam: placa vira, câmera chega e volta, KOFI empurra. Sem dissolver.

## Som
- Medir o pico do arquivo (`v5/picos.py`) e casar o pico com o quadro do acontecimento.
- Sons do mundo do vídeo: pandeiro, caixa, plim. Impacto com camada grave e estalo.
- Medir na locução o começo da palavra importante e casar imagem, som e chegada do KOFI (tolerância de 1 quadro).
- Música abaixo da voz, sem subir em pausa. Parada de música: arranhão de vinil e volta suave.
- Não ouvimos o resultado: dizer isso ao Pedro e pedir a escuta dele.

## Conferência antes de mostrar
1. Folha de contato do vídeo inteiro.
2. Todos os quadros de cada ida e volta de câmera, de 5 antes a 10 depois. Amostra não basta.
3. Comparar a placa antes e depois da cartela: mesmo texto, mesma posição.
4. KOFI: corpo virado para o assunto, sombra no chão, cabeça dentro do quadro, sem cobrir texto por muito tempo.
5. Número de quadros, duração, volume (-17 LUFS, pico abaixo de -1 dBTP).
6. Dizer com clareza o que não foi conferido.

## Comandos (em `build/video/v095` ou `video/comercial-0.9.5`)
- `bash v5/kofi.sh 2 480 20 k`: KOFI recortado, cerca de 9 min. `SO=10,20` em `v5/render.py` renderiza só alguns quadros.
- `bash v5/amostra.sh "quadros" colunas`: folha de contato rápida. `python v5/som.py`: efeitos. `bash v5/rascunho.sh N`: vídeo.
- No Blender, desligar `use_persistent_data` se a textura muda a cada quadro.

## Versão final (em `build/video/v095` ou `video/comercial-0.9.5`)
1. `bash v5/final.sh`: KOFI em 1080p. Duas filas, cerca de 20 min; três filas estouram a memória da placa de vídeo e ficam bem mais lentas.
2. `bash v5/quadros_f.sh`: compõe os 3112 quadros. `python v5/pulo.py` acusa quadro solitário diferente dos vizinhos.
3. `python audio/faixas5.py` e `python v5/som_faixa.py`: voz, música e efeitos separados.
4. `python monta_v5.py --clipes`, depois `python monta_v5.py`: cenas na linha do tempo do DaVinci. `python v5/exporta.py`: MP4.
5. Comparar o exportado com os quadros originais (imagem, cor e atraso do áudio).

**Defeito que passou pelo rascunho:** a placa sumia por 3 quadros quando o navegador reiniciava no meio da virada. A página precisa desenhar qualquer quadro partindo do zero; `bash v5/zero.sh` testa isso.
**Cor:** comparar com a matriz bt709 declarada; sem isso o amarelo parece esverdeado, mas é só a leitura.
