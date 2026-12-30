<p align="center">
  <img src="docs/images/banner.png" width="100%" alt="KOFTERM: seus problemas com o terminal acabaram! Terminal Linux que explica cada comando, 100% offline, feito em KOF. Grátis e open source.">
</p>

<h1 align="center">KOFTERM</h1>

<p align="center"><b>O terminal Linux que te ensina enquanto você usa.</b><br>
Explica cada comando enquanto você digita, sugere o resto da linha e entende pedidos em português.<br>
Open source, 100% offline e escrito em <a href="https://koflang.github.io">KOF</a>, uma linguagem brasileira.</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/Licen%C3%A7a-GPLv3-blue?style=flat-square" alt="Licença GPLv3"></a>
  <a href="https://github.com/KofLang/Kof4j"><img src="https://img.shields.io/badge/Feito_com-KOF_0.9.0-f59e0b?style=flat-square" alt="Feito com KOF 0.9.0"></a>
  <img src="https://img.shields.io/badge/Plataforma-Linux_x86__64-FCC624?style=flat-square&logo=linux&logoColor=black" alt="Linux x86_64">
  <img src="https://img.shields.io/badge/Rede-nenhuma-22c55e?style=flat-square" alt="Sem rede">
  <a href="https://github.com/DATAdotPDF/kofterm/releases/latest"><img src="https://img.shields.io/github/v/release/DATAdotPDF/kofterm?style=flat-square&label=Release&color=8b5cf6" alt="Última versão publicada"></a>
  <a href="https://github.com/DATAdotPDF/kofterm/actions/workflows/ci.yml"><img src="https://github.com/DATAdotPDF/kofterm/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/DATAdotPDF/kofterm/labels/good%20first%20issue"><img src="https://img.shields.io/github/issues/DATAdotPDF/kofterm/good%20first%20issue?style=flat-square&label=good%20first%20issue&color=7057ff" alt="good first issue"></a>
</p>

<p align="center">
  <a href="https://datadotpdf.github.io/kofterm/"><b>Site</b></a> ·
  <a href="README.md">English</a> ·
  <a href="CONTRIBUTING.md">Como contribuir</a> ·
  <a href="docs/COMO_FOI_FEITO.md">Como foi feito</a> ·
  <a href="docs/JOURNAL.md">Diário</a>
</p>

<h3 align="center"><a href="https://github.com/DATAdotPDF/kofterm/releases/latest">⬇️ Baixar a versão mais nova</a></h3>
<p align="center">
  Todas as versões e o que mudou em cada uma ficam em <a href="https://github.com/DATAdotPDF/kofterm/releases"><b>Releases</b></a>.<br>
  Não precisa saber usar git nem ter conta no GitHub.
</p>

<p align="center">
  <b>O KofTerm é e sempre vai ser de graça.</b> Nenhuma função fica atrás de pagamento.<br>
  Mas se ele te ajudou e você sentir vontade de me pagar um cafézin (ou um Monster) pra eu virar<br>
  mais noites estudando e criando coisas legais pra comunidade, fico muito feliz &lt;3
</p>
<p align="center">
  <a href="https://www.buymeacoffee.com/dotpdf"><img src="https://img.buymeacoffee.com/button-api/?text=Doe%20um%20caf%C3%A9zin!&emoji=&slug=dotpdf&button_colour=5F7FFF&font_colour=ffffff&font_family=Lato&outline_colour=000000&coffee_colour=FFDD00" alt="Buy Me a Coffee: dotpdf" height="40"></a><br>
  <sub>ou Pix (Itaú), chave aleatória: <code>a6a35680-c2cd-4e0e-ab3d-8c601cc159c4</code></sub>
</p>

<p align="center">
  <a href="https://cdn.jsdelivr.net/gh/DATAdotPDF/kofterm@main/site/media/kofterm_nova_formula.mp4"><img src="site/media/kofterm_nova_formula_card.jpg" width="640" alt="KOFI, o mascote do KofTerm, com a bandeirinha do Brasil ao lado de uma placa: 100% offline, feito em KOF"></a><br>
  <a href="https://cdn.jsdelivr.net/gh/DATAdotPDF/kofterm@main/site/media/kofterm_nova_formula.mp4"><b>▶ Assista ao comercial da 0.9.5</b></a> (1:44) · <a href="https://datadotpdf.github.io/kofterm/#primeiro-comercial">o primeiro comercial</a>
</p>

---

```text
                                                                          │ Índice · F2 fecha · F1 busca
┌──(aluno㉿kali)-[~]                                                      │
└─$ sudo cat /etc/shadow                                                  │ cat
                                                                          │ Mostra o conteúdo de arquivos (ou
                                                                          │ junta vários).
                                                                          │
                                                                          │ TAMBÉM NA LINHA
                                                                          │ sudo
                                                                          │   "Super-user do": roda UM comando
                                                                          │   como administrador (root). Pede a
                                                                          │   SUA senha, não a do root, e só
                                                                          │   funciona se você estiver no grupo
                                                                          │   sudo. Tudo fica registrado no
                                                                          │   journal.
                                                                          │ /etc/shadow
                                                                          │   Os hashes das senhas e as regras
                                                                          │   de validade. Só o root lê: sem
                                                                          │   sudo dá "Permissão negada".
```
<p align="center"><sub>Tela real do KofTerm no Kali: à esquerda o seu Bash de sempre, à direita a coluna do índice explicando a linha (F2 mostra ou esconde).</sub></p>

## Instalar

Precisa de Linux x86_64 (uma VM serve). O programa depende só da `libc` do sistema.

### Jeito mais fácil: baixar pronto

1. Abra a página de [**Releases**](https://github.com/DATAdotPDF/kofterm/releases/latest). A versão mais nova aparece com o selo **Latest**.
2. Em **Assets**, no fim do texto, clique em `kofterm-0.9.5-linux-x86_64.tar.gz` e depois em `SHA256SUMS`. Os dois vão para a sua pasta de downloads. Se já houver um `SHA256SUMS` antigo nela, apague antes: com ele, um pacote pode ser instalado sem ser conferido.
3. Abra o terminal, digite `cd ~/Downloads` e aperte Enter. Depois, cole o comando abaixo e aperte Enter. Ele confere o arquivo, abre o pacote e instala. Cada página de release traz esse comando com o número certo da versão.

```bash
sha256sum -c SHA256SUMS --ignore-missing && tar -xzf kofterm-0.9.5-linux-x86_64.tar.gz && ./kofterm-0.9.5-linux-x86_64/kofterm install
```

### Pelo código, para quem usa git

O instalador compila com o KOF 0.9.0. Se o KOF faltar, ele pergunta antes de baixar e confere o SHA-256.

```bash
git clone https://github.com/DATAdotPDF/kofterm.git && cd kofterm && ./install.sh
```

### Abrir

Depois de instalar por qualquer um dos dois jeitos:

```bash
kofterm
```

Se aparecer "comando não encontrado", digite `~/.local/bin/kofterm`. Depois de sair da sua conta no computador e entrar de novo, deve bastar `kofterm`.

### Atualizar

Rode `kofterm update`: ele mostra o comando certo para o seu caso, sem baixar nem executar nada. Em resumo, você instala a versão nova por cima da antiga. Seu histórico e o que o KofTerm aprendeu com você ficam em `~/.local/share/kofterm` e continuam lá.

**Se baixou pronto**, repita os três passos de [Jeito mais fácil](#jeito-mais-fácil-baixar-pronto) com os arquivos da versão nova.

**Se instalou pelo código**, dentro da pasta onde clonou:

```bash
cd ~/kofterm && git pull && ./install.sh
```

Depois, feche e abra de novo as janelas do KofTerm que estavam abertas: cada uma continua na versão antiga até ser reaberta. Para conferir: `kofterm version`. O que mudou em cada versão está no [CHANGELOG](CHANGELOG.md). O KofTerm nunca se atualiza sozinho, porque não acessa a internet.

## Primeiros passos

| Tecla | O que faz |
| --- | --- |
| **TAB** ou **→** | Aceita a sugestão em cinza (**Ctrl+→** aceita uma palavra) |
| **F2** | Mostra ou esconde a coluna do índice |
| **F1** ou **Ctrl+T** | Busca no índice em tela cheia |
| **?** + o seu pedido | `? instalar o htop`, `? quem usa a porta 22`. **TAB** coloca o comando na linha; Enter roda |
| **↑ / ↓** | Comandos anteriores |
| **Ctrl+R** | Busca no histórico: digite um pedaço do comando, a coluna lista tudo que bate, **↑/↓** escolhe, Enter coloca na linha (sem rodar), Esc volta |
| **TAB** sem sugestão em cinza | Quando o nome pode ser vários arquivos, a coluna lista todos: **TAB** vai para o próximo, Enter escolhe |
| **Roda do mouse** ou **Shift+PgUp/PgDn** | Rola a saída antiga (as últimas 2.000 linhas); qualquer tecla volta. Para selecionar texto com o mouse, segure **Shift**. **F3** desliga a roda |
| **Ctrl-L** | Limpa a tela e mantém o que você estava digitando |

Experimente nesta ordem: digite `ls -la` devagar e olhe a coluna; rode `cat /etc/shadow` e veja a linha seguinte; peça `? qual meu ip`. Para testar tudo com calma, siga o [roteiro de teste](docs/TESTE_HUMANO.md).

**Em inglês:** rode `kofterm lang en` e abra uma janela nova do KofTerm. O índice, todas as telas e as receitas do `?` passam para o inglês (`? install htop`). `kofterm lang pt` volta.

Outros comandos: `kofterm doctor` confere a instalação, `kofterm uninstall` remove o programa (o seu histórico fica; `--purge` apaga tudo).

## O que ele faz

| | |
| --- | --- |
| **Coluna do índice** | Enquanto você digita, a coluna à direita explica o comando, cada opção usada (`-ld` vira `-l` + `-d`), o `sudo` e os caminhos da linha (`/etc/shadow`). São 150 comandos e caminhos, escritos em português para quem está começando. **F1** abre a busca. |
| **Peça do seu jeito** | `? qual o gateway` sugere `ip r`; `? quanto espaço sobrou` sugere `df -h`. São 142 receitas revisadas por pessoas, com tolerância a acentos, sinônimos e erros de digitação. Ele nunca inventa comando. |
| **Sugestão em cinza** | O resto da linha aparece em cinza, como no VS Code, e o **TAB** aceita. Ele aprende com o que você roda, só na sua máquina. |
| **Lê o contexto** | "Permissão negada" sugere o mesmo comando com `sudo`; `gti status` vira `git status`; programa que falta vira `sudo apt install` com o pacote certo. |
| **Funciona como root** | Depois de `sudo -i`, tudo continua funcionando, e as sugestões saem sem `sudo`. |
| **Risco pelo contexto** | Olha todos os comandos da linha, o `sudo` (ou se você é root) e a pasta atual. **PERIGO** (`rm -rf /`, `> /etc/passwd`, `dd` num disco) fica vermelho e nunca é sugerido; **Atenção** (`sudo rm -rf /etc/nginx`, `curl … \| sh`, `reboot`) aparece em amarelo, sempre com o motivo. |

## Por que o KofTerm existe

Quem começa no Linux abre o terminal e encontra um cursor piscando. Para saber o que `ls -ld` faz é preciso garimpar o `--help`; para descobrir o comando de "ver o gateway" é preciso sair do terminal e pesquisar; um "Permissão negada" ou um "comando não encontrado" não diz o que fazer em seguida.

O KofTerm nasceu de quem estuda redes na Cisco e precisava aprender Bash numa VM Kali. Ele fica **ao lado do seu prompt** como um professor paciente: você continua no seu Bash de sempre, e ele explica, sugere e corrige enquanto você digita. Nada roda sem o seu Enter.

**É para você se:** está estudando Linux, redes ou cibersegurança (cursos da Cisco, laboratórios em VM, Codecademy, Hack The Box) e quer aprender o terminal usando o terminal.

## Seguro por regra

O KofTerm vê o que você digita, por isso segue regras que não mudam:

- **100% offline.** O programa não abre conexões de rede, e o CI recusa código de rede. Confira: dentro do KofTerm, `ls -l /proc/$PPID/fd | grep -c socket` mostra `0`.
- **Nada roda sozinho.** Sugestões e receitas só preenchem a linha.
- **Seus dados ficam com você,** em `~/.local/share/kofterm` (pasta 0700). Senhas do `sudo` não passam pelo editor. Linhas com cara de senha, token ou chave rodam, mas ficam fora do histórico do KofTerm. Nenhum filtro conhece todos os programas: para ter certeza, comece a linha com um espaço. O Bash guarda o próprio histórico em `~/.bash_history`, que o KofTerm não filtra.
- **Estudo com ética.** Ferramentas de varredura e captura vêm com o aviso: só na sua rede de laboratório ou com autorização por escrito.
- **Não instala nada.** Quando falta uma ferramenta, ele explica como instalar; a decisão é sua.

Detalhes e como relatar uma falha: [SECURITY.md](SECURITY.md).

## Feito em KOF

O terminal, o emulador de tela, o modelo que aprende, o instalador e os 119 testes unitários são escritos em [KOF](https://koflang.github.io), linguagem brasileira criada por Mel Santos. O que falta na linguagem vira uma biblioteca KOF paralela, nunca outra linguagem; a única fronteira é a libc do sistema. No caminho, oito problemas do compilador foram encontrados e [reportados ao KOF](docs/KOF_FINDINGS.md). O KofTerm abre usando cerca de 8 MB de memória.

Como tudo foi construído, fase por fase: [docs/COMO_FOI_FEITO.md](docs/COMO_FOI_FEITO.md).

## Como ajudar

O KofTerm é open source e feito para **ajudar, cooperar e somar**. Você **não precisa saber KOF**: as contribuições mais valiosas são texto em português simples.

| Quero... | Comece por |
| --- | --- |
| Ensinar um pedido novo ao modo `?` | [Receita nova](CONTRIBUTING.md#receita-nova-o-caminho-mais-rápido-para-o-seu-primeiro-pr) em `recipes/pt_BR.txt` |
| Explicar melhor um comando | [Entrada no índice](CONTRIBUTING.md#entrada-no-índice) em `index/pt_BR.txt` |
| Testar e contar o que achei | [Roteiro de teste](docs/TESTE_HUMANO.md) e uma [issue](https://github.com/DATAdotPDF/kofterm/issues/new/choose) |
| Programar em KOF | Issues [`good first issue`](https://github.com/DATAdotPDF/kofterm/labels/good%20first%20issue) e [`help wanted`](https://github.com/DATAdotPDF/kofterm/labels/help%20wanted) |
| Deixar o modelo mais esperto | `kofterm contribute --preview` mostra o que o seu modelo aprendeu, anonimizado; veja [datasets/contrib](datasets/contrib/README.md) |

Guia completo: [CONTRIBUTING.md](CONTRIBUTING.md) · [Código de Conduta](CODE_OF_CONDUCT.md)

## Próximos passos

| Versão | O que entra |
| --- | --- |
| **0.8.0**, achar coisas (feita) | Busca no histórico com Ctrl+R, lista de candidatos ao completar arquivos e a rodinha do mouse rolando a saída antiga |
| **0.9.x**, para todo mundo (feita) | Índice, telas e receitas em inglês (`kofterm lang en`), emoji com a largura certa, aviso claro quando o terminal for estreito demais e, na 0.9.4, mais cuidado com senhas e texto colado, e menos memória em sessões longas |
| **1.0.0**, estável | Testado por outras pessoas em várias distribuições e terminais, sem limitação que atrapalhe, formatos de arquivo estáveis |
| **Depois** | Um modelo neural pequeno em KOF puro (`kof-nn`) que entende pedidos mais soltos, sempre apontando para receitas reais |

Como as versões são numeradas e os critérios da 1.0: [CONTRIBUTING, seção Versões](CONTRIBUTING.md#7-versões). Veja também o [CHANGELOG](CHANGELOG.md) e as [issues](https://github.com/DATAdotPDF/kofterm/issues).

**Limitações conhecidas:** com a roda ligada, selecionar texto com o mouse pede Shift (ou F3 para desligar a roda); a saída antiga guarda as últimas 2.000 linhas; a coluna precisa que sobrem pelo menos 40 colunas para o Bash; numa janela com menos de 69 colunas a coluna se esconde e um aviso diz por quê; a memória cresce um pouco a cada comando novo que o KofTerm aprende, e fechar e abrir de novo libera a maior parte.

## Contribuidores

Quem ajudou a construir o KofTerm, além do código: testes, receitas, explicações e ideias. Toda contribuição aceita entra aqui e no [CHANGELOG](CHANGELOG.md).

- **Pedro D. Ferreira** ([@DATAdotPDF](https://github.com/DATAdotPDF)): autor e primeiro testador humano.
- **Mariana** ([@marianabsctba](https://github.com/marianabsctba)): revisão técnica. Apontou a classificação de comandos perigosos pelo contexto, os testes de segurança do PTY e a proteção de segredos no histórico, que guiaram as proteções que o KofTerm tem hoje.
- **Você?** Veja [como ajudar](CONTRIBUTING.md). 💙

## Como foi feito (processo e auditoria)

O KofTerm é desenvolvido em público, com cada decisão registrada:

- [docs/COMO_FOI_FEITO.md](docs/COMO_FOI_FEITO.md): fases, arquitetura, mapa do repositório e o processo de ponta a ponta.
- [docs/JOURNAL.md](docs/JOURNAL.md): o diário datado, incluindo os testes humanos e o que cada um mudou.
- [docs/KOF_FINDINGS.md](docs/KOF_FINDINGS.md): os achados sobre o compilador KOF, reportados ao repositório central.
- [CHANGELOG.md](CHANGELOG.md): o que mudou em cada versão.
- Commits e tags assinados; a assistência de IA (Claude Code) é declarada em cada commit.

## Créditos

- **Linguagem KOF:** criada por **Mel Santos** ([@melmonfre](https://github.com/melmonfre) · [LinkedIn](https://www.linkedin.com/in/aminadojava/)) e mantida com os contribuidores do KOF no repositório central **[KofLang/Kof4j](https://github.com/KofLang/Kof4j)**, sob GPL-3.0. Site: [koflang.github.io](https://koflang.github.io).
- **koffuster**, de [Luna (@lunalully)](https://github.com/lunalully/koffuster): referência de estrutura de uma ferramenta de terminal em KOF.
- **tldr-pages** ([tldr-pages/tldr](https://github.com/tldr-pages/tldr)), CC BY 4.0: exemplos de comandos para o índice e o corpus de treino.
- **SS64** ([ss64.com/bash](https://ss64.com/bash/)): referência de comandos. O conteúdo não é copiado para este repositório; o KofTerm usa links.

Avisos completos de terceiros em [NOTICE](NOTICE).

## Autoria

O KofTerm foi concebido e é desenvolvido por **Pedro D. Ferreira** ([@DATAdotPDF](https://github.com/DATAdotPDF)). A autoria está registrada no histórico do Git, no [diário de desenvolvimento](docs/JOURNAL.md) datado e em [AUTHORS.md](AUTHORS.md). A assistência de IA (Claude Code) é declarada com uma linha `Co-Authored-By` em cada commit em que ela ajudou.

Para citar o KofTerm, use o [CITATION.cff](CITATION.cff).

## Licença

GNU General Public License v3.0, a mesma licença do KOF. Veja [LICENSE](LICENSE).

## Contato

[![Portfolio](https://img.shields.io/badge/Portfolio-111827?style=for-the-badge&logo=cloudflare&logoColor=white)](https://dotpdf.dev)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/data-pdf/)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/DATAdotPDF)
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:data.pedutraferreira@gmail.com)

<p align="center">
  Do storytelling audiovisual a sistemas confiáveis de dados e segurança.
</p>
