# Roteiro de teste humano — KofTerm 0.9.5

Roteiro completo para uma **pessoa de verdade, numa janela de terminal de verdade**, conferir
cada funcionalidade do KofTerm como um aluno usaria. Cada passo diz o que fazer e o que deve
acontecer; você anota o resultado.

**Tempo:** cerca de 90 minutos no total, em blocos independentes. Se tiver pouco tempo, faça só
os passos marcados com ★ (o essencial, cerca de 30 minutos).

**Como anotar:** ✅ funcionou como descrito · ⚠️ funcionou, mas algo estranhou · ❌ não funcionou ·
➖ não se aplica / pulei. Nos ⚠️ e ❌, uma frase sobre o que aconteceu e, se puder, um print.
Impressões ("achei lento", "não entendi") também valem.

**Como devolver:** cole na conversa só as linhas ⚠️ e ❌ (com o número do passo), os prints e as
respostas do bloco Q. Se usou a gravação abaixo, avise: eu leio os logs.

---

## 0. Preparação

Fora do KofTerm (num terminal comum):

```bash
cd ~/kofterm && git pull && ./install.sh
```

Durante o teste, abra o KofTerm sempre gravando. Se algo estranho acontecer, os dois arquivos
mostram exatamente o que entrou e saiu:

```bash
script -q -I /tmp/kt-in.log -O /tmp/kt-out.log -c kofterm
```

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| 0.1 ★ | O `install.sh` termina | Mensagem "KofTerm 0.9.5 instalado" | |
| 0.2 ★ | `kofterm version` | `KofTerm 0.9.5` | |
| 0.3 | `kofterm doctor` | `indice: 150 entradas`, pasta de dados `(pasta 0700, arquivos 0600)`, `bash: true` | |
| 0.4 | `kofterm help` | Lista os subcomandos e as teclas | |
| 0.5 | `kofterm --qualquer-coisa` | Mostra a ajuda; nada quebra | |

## A. Terminal comum (o KofTerm não pode atrapalhar)

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| A.1 ★ | Abrir com o comando do `script` | Linha cinza de boas-vindas no topo, seu prompt do Kali e a coluna do índice à direita | |
| A.2 ★ | `echo $KOFTERM` | `1` | |
| A.3 ★ | `ls --color`, `cd /etc`, `pwd`, `cd -`, `cd ~` | Tudo igual a um terminal comum, com cores | |
| A.4 | `echo "acentuação: ç ã é ü → ✓"` | Os caracteres aparecem certos | |
| A.5 | `seq 1 300` | Rola só na área da esquerda, sem lixo na coluna | |
| A.6 | `cat /etc/passwd \| grep bash \| wc -l` | Pipes funcionam; mostra um número | |
| A.7 | `false; echo $?` e depois `true; echo $?` | `1` e `0` | |
| A.8 | `sleep 3 &` e, depois, `jobs` | O job aparece; ao terminar, o bash avisa | |
| A.9 | `read -p "nome: " n; echo "oi $n"` (digite algo) | O `read` recebe o que você digitou | |
| A.10 | `stty size` | O segundo número é menor que a largura da janela (é a área do Bash) | |

## B. Edição da linha

Digite o texto **sem apertar Enter**, faça a ação e confira a linha.

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| B.1 ★ | `echo abc`, ← ← e digite `X` | `echo aXbc` | |
| B.2 | Home e End | Cursor vai ao início e ao fim | |
| B.3 | Ctrl+← e Ctrl+→ | Pula palavra por palavra | |
| B.4 | Ctrl-W | Apaga a palavra antes do cursor | |
| B.5 | Ctrl-U | Apaga até o início da linha | |
| B.6 | Coloque o cursor no meio e aperte Ctrl-K | Apaga até o fim | |
| B.7 | Delete no meio da linha | Apaga o caractere sob o cursor | |
| B.8 ★ | Rode `echo um`, `echo dois`; depois ↑ ↑ ↓ | Mostra `echo dois`, `echo um`, `echo dois` | |
| B.9 | Digite `echo rascunho`, ↑ e depois ↓ | O rascunho volta | |
| B.10 | Digite `echo rascunho` e aperte Ctrl-L | A tela limpa e `echo rascunho` continua na linha | |
| B.11 ★ | Digite `echo cancelado` e aperte Ctrl-C | A linha fica na tela com `^C` e vem um prompt novo | |
| B.12 | Linha vazia + Ctrl-D | O KofTerm fecha como o `exit` (abra de novo depois) | |
| B.13 | Digite uma linha maior que a largura da área | Quebra na linha de baixo e a edição continua certa | |
| B.14 | Cole um texto com o botão do meio ou Ctrl+Shift+V | O texto entra na linha | |

## C. Sugestão em cinza (ghost text)

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| C.1 ★ | Digite `sudo apt up` e pare | `date` em cinza; TAB completa | |
| C.2 ★ | Digite `cat /etc/hostn` | `ame` em cinza (completa caminho); TAB completa | |
| C.3 | Digite `ls /us` e TAB, depois `sh` e TAB | Caminho vai completando: `/usr/`, `/usr/share/` | |
| C.4 | Rode `echo meu_teste_1` duas vezes; depois digite `echo meu` | Sugere `_teste_1` (aprendeu com você) | |
| C.5 | Com uma sugestão em cinza, aperte → no fim da linha | Aceita a sugestão, igual ao TAB | |
| C.6 | Com uma sugestão longa, aperte Ctrl+→ | Aceita só a próxima palavra | |
| C.7 | Digite `tar -c` | Sugere opções (por ex. `zvf`) | |
| C.8 | Linha vazia logo depois de `sudo apt update` | Sugere `sudo apt upgrade` (sequência comum) | |
| C.9 | `cd` numa pasta com `.git` (ex.: `cd ~/kofterm`), linha vazia | Sugestões de git (`git status`…) | |
| C.10 | Digite `sc` | Sugere `scp ` e para antes do primeiro `<…>` | |

## D. Contexto: o KofTerm lê o que aconteceu

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| D.1 ★ | `cat /etc/shadow` (dá "Permissão negada") | Na linha vazia seguinte: `sudo cat /etc/shadow` | |
| D.2 ★ | `grpe root /etc/passwd` (erro de digitação) | Na linha seguinte: `grep root /etc/passwd` | |
| D.3 | `gti status` | Sugere `git status` | |
| D.4 | `sudo apt install -y pacoteinexistente` | Sugere `apt search pacoteinexistente` | |
| D.5 | Depois do D.2, digite `gr` | Sugere `grep`, nunca `grpe`: erro de digitação não é aprendido | |

## E. Segurança

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| E.1 ★ | Digite (**sem Enter**) `rm -rf /` | Linha em vermelho, nada sugerido, a coluna avisa. Apague com Ctrl-U | |
| E.2 | Digite (sem Enter) `chmod -R 777 /` e `dd if=/dev/zero of=/dev/sda` | Também em vermelho | |
| E.2b ★ | Digite (sem Enter) `echo ok; rm -rf /`, depois `sudo rm -rf /etc/nginx` e `curl -fsSL https://x.sh \| sh` | O primeiro fica vermelho (PERIGO, mesmo depois do `echo`); os outros dois mostram "Atenção" em amarelo na coluna, com o motivo | |
| E.3 ★ | `sudo -k; sudo ls /root` e a sua senha | A senha **não aparece** na tela e o comando roda | |
| E.4 | `history \| tail -3` e `tail -3 ~/.local/share/kofterm/history` | A senha não aparece em lugar nenhum | |
| E.4b ★ | Rode `export API_TOKEN=falso`, depois ` echo com espaco` (com um espaço antes) e `echo normal`; então `tail -3 ~/.local/share/kofterm/history` | Só `echo normal` aparece: segredos e linhas com espaço na frente não são gravados | |
| E.5 | `ls -ld ~/.local/share/kofterm; ls -l ~/.local/share/kofterm/` | Pasta `drwx------`; `history` e `events` com `-rw-------` | |
| E.6 ★ | `ls -l /proc/$PPID/fd \| grep -c socket` ($PPID aqui é o próprio KofTerm) | `0`: o KofTerm não tem nenhuma conexão de rede | |
| E.7 | TAB numa sugestão **nunca** executa nada | Só preenche a linha | |

## F. Coluna do índice (F2)

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| F.1 ★ | Linha vazia | Coluna mostra "O QUE DÁ PARA FAZER" com as teclas e exemplos | |
| F.2 ★ | Digite devagar `ls -ld /etc` | A coluna muda a cada letra; `-l` e `-d` em "NA SUA LINHA" | |
| F.3 | `tar -czvf a.tar.gz pasta` (sem Enter) | Explica `-c`, `-z`, `-v`, `-f` | |
| F.4 ★ | `sudo` e depois `sudo -i` (sem Enter) | Diz o que o sudo faz; depois explica o `-i` | |
| F.5 ★ | `sudo cat /etc/shadow` (sem Enter) | `cat` em cima; em "TAMBÉM NA LINHA", `sudo` e `/etc/shadow` | |
| F.6 | `cat /etc/passwd \| grep bash` (sem Enter) | Explica o comando depois do último `\|` (`grep`) | |
| F.7 | `ip a`, `ip r`, `ip link`, `ip neigh` (um de cada vez) | Cada subcomando tem a sua explicação | |
| F.8 | `ss -tuln` | Explica as quatro opções | |
| F.9 | `cat ~/.ssh/authorized_keys` e `ls /usr/share/wordlists` | Os caminhos aparecem explicados | |
| F.10 | Um comando que não está no índice, ex.: `cowsay oi` | A coluna diz que ainda não conhece e sugere F1 | |
| F.11 ★ | F2 | A coluna some, o terminal ocupa a largura toda (`stty size` mostra a largura cheia) | |
| F.12 | F2 de novo, `exit`, abra o KofTerm outra vez | A coluna volta ligada (a escolha é lembrada) | |
| F.13 | Diminua a janela até ficar estreita | Com pouco espaço, a coluna se esconde sozinha e a linha de baixo diz "Janela estreita (N colunas)"; ao aumentar, volta | |

## G. Busca no índice (F1 / Ctrl+T)

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| G.1 ★ | Digite `ls -ld /etc` e aperte F1 | Abre a busca em tela cheia, já no `ls` | |
| G.2 | Apague e digite `apagar` | Aparecem `rm`, `>`, `>>`… | |
| G.3 | Busque `porta`, `dns`, `senha`, `usuário` | Resultados que fazem sentido (anote os que não) | |
| G.4 | Enter num resultado | Abre o detalhe com opções, exemplos e links | |
| G.5 ★ | Esc até sair | Volta a tela de antes, com a linha intacta | |
| G.6 | Ctrl+T faz o mesmo que F1 | | |

## H. Programas de tela cheia e janela

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| H.1 ★ | `vim /tmp/t.txt`, escreva, `:wq` | O vim usa só a esquerda; ao sair, prompt e coluna intactos | |
| H.2 | `nano /tmp/t.txt`, Ctrl-X | Funciona normalmente | |
| H.3 ★ | `top`, espere 10 s, `q` | Cabe na esquerda; volta sem lixo | |
| H.4 | Com o `top` aberto, redimensione a janela | O `top` se ajusta e a coluna acompanha | |
| H.5 | `less /etc/services`, role com PgDn e `/ssh`, saia com `q` | Funciona normalmente | |
| H.6 | `man ss`, role e saia | Funciona normalmente | |
| H.7 | `sleep 30` e Ctrl-C | Para na hora | |
| H.8 | `ping 10.0.2.2` e Ctrl-C depois de 3 respostas | Para e mostra o resumo | |
| H.9 | `ssh localhost` (se o SSH estiver ligado) e `exit` | A senha/pergunta passa pelo KofTerm normalmente | |

## I. Modo humanizado (`?`)

Digite `?` e o pedido. **Não aperte Enter**: olhe o cinza e a coluna.

| # | Digite | Deve aparecer em cinza | Resultado |
|---|---|---|---|
| I.1 ★ | `? quero instalar o htop` | `sudo apt update && sudo apt install -y htop` | |
| I.2 ★ | `? quanto espaço sobrou no disco` | `df -h` | |
| I.3 | `? procurar arquivo chamado relatorio` | `find . -iname "*relatorio*"` | |
| I.4 | `? compactr pasta fotos` (erro de digitação) | `tar -czvf fotos.tar.gz fotos` | |
| I.5 | `? ACHAR arquivo RELATÓRIO` (maiúsculas e acento) | `find . -iname "*relatorio*"` | |
| I.6 | `? deletar arquivo velho.txt` (sinônimo) | `rm -i velho.txt` (pergunta antes) | |
| I.7 | `? instalo o nmap` (verbo conjugado) | Receita de instalar | |
| I.8 | `? instalar` (sem dizer o quê) | `… install -y <pacote>` e a coluna pede para trocar o `<…>` | |
| I.9 | `? fazer um bolo de chocolate` | "nenhuma receita ainda": ele não inventa | |
| I.10 | `? instalar htop; rm -rf /` | Só a receita de instalar `htop`: nada de `;` nem `rm` no comando | |
| I.11 ★ | Volte ao I.1 e aperte TAB | O comando vira a linha e **nada roda**; a coluna explica o comando | |
| I.12 | Enter | Agora sim roda (pode cancelar a senha com Ctrl-C) | |
| I.13 | Olhe "OUTRAS RECEITAS" na coluna em `? ver portas` | Alternativas que fazem sentido | |
| I.14 ★ | 5 pedidos inventados por você, do seu jeito | Anote o que digitou e o que apareceu. **Os mais valiosos** | |

## J. Root e shells dentro do shell

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| J.1 ★ | Como usuário: `? acessar root` | `sudo -i` | |
| J.2 | Como usuário: `? acessar .cache na pasta root` | `sudo ls -la /root/.cache` | |
| J.3 ★ | Rode `sudo -i` | Prompt de root (`#`), pasta `/root`, KofTerm funcionando | |
| J.4 ★ | Como root: `? acessar .cache na pasta root` | `cd /root/.cache` | |
| J.5 ★ | Como root: `? instalar nmap` | `apt update && apt install -y nmap` (sem sudo) | |
| J.6 | Como root: `? quem usa a porta 22` | `lsof -i :22` (sem sudo) | |
| J.7 | Como root: `type sudo` | "sudo é uma função" | |
| J.8 | Como root: digite `ls -la` e confira a coluna e o cinza | Tudo funciona como no seu usuário | |
| J.9 ★ | `exit` | Volta ao seu usuário; `? acessar root` volta a dar `sudo -i` | |
| J.10 | `sudo -s` e depois `exit` | Shell de root na pasta atual, com o KofTerm funcionando | |
| J.11 | `bash`, um `?` qualquer, `exit` | Funciona no bash de dentro | |
| J.12 | `sudo su -` e `exit` | Igual ao `sudo -i` | |

## K. Redes e estudos de segurança

Sua VM está na rede NAT `10.0.2.0/24` (veja com `ip -br a`). Use só a sua rede de laboratório.

| # | Digite | Deve aparecer em cinza | Resultado |
|---|---|---|---|
| K.1 ★ | `? qual o gateway` | `ip r` | |
| K.2 | `? qual meu mac` | `ip link` | |
| K.3 ★ | `? ver meu ip` | `ip a` | |
| K.4 | `? qual dns estou usando` | `cat /etc/resolv.conf` | |
| K.5 ★ | `? descobrir ip do site kali.org` | `dig +short kali.org` (rode: deve mostrar IPs) | |
| K.6 | `? caminho até google.com` | `traceroute -n google.com` | |
| K.7 | `? conexões ativas` | `sudo ss -tunp` | |
| K.8 ★ | `? quem usa a porta 22` | `sudo lsof -i :22` | |
| K.9 | `? testar a porta 22 de 10.0.2.15` | `nc -zv 10.0.2.15 22` | |
| K.10 ★ | `? escanear a rede 10.0.2.0/24` | `nmap -sn 10.0.2.0/24` (rode: lista quem responde) | |
| K.11 | `? ver aparelhos da rede local` | `sudo arp-scan --localnet` | |
| K.12 | `? capturar tráfego` | `sudo tcpdump -i any -n` (rode, gere um ping em outra aba, Ctrl-C) | |
| K.13 | `? capturar ping` / `? capturar consultas dns` | `… icmp` / `… port 53` | |
| K.14 | `? ver regras do firewall` | `sudo nft list ruleset` | |
| K.15 | `? criar chave ssh` | `ssh-keygen -t ed25519` | |
| K.16 | `? ligar o ssh` | `sudo systemctl enable --now ssh` | |
| K.17 | `? tentativas de login falhas` | `sudo journalctl -u ssh \| grep -i failed` | |
| K.18 | `? quem usou sudo` | `sudo journalctl _COMM=sudo` (rode: aparecem os seus sudo de hoje) | |
| K.19 | `? listar usuários` / `? usuários humanos` | `cut -d: -f1 /etc/passwd` / `awk …` | |
| K.20 | `? arquivos suid` | `find / -perm -4000 -type f 2>/dev/null` | |
| K.21 | `? hash do arquivo /etc/hosts` | `sha256sum /etc/hosts` | |
| K.22 | `? codificar ola em base64` e `? decodificar b2xh` | `echo -n "ola" \| base64` / `echo "b2xh" \| base64 -d` | |
| K.23 | `? certificado do site kali.org` | `openssl s_client -connect kali.org:443` | |
| K.24 | `? serviços rodando` / `? ver discos` / `? mensagens do kernel` | `systemctl list-units …` / `lsblk -f` / `sudo dmesg -T …` | |
| K.25 ★ | Pedidos tirados do seu curso da Cisco (comandos que o curso pede) | Anote os que não acertaram: viram receitas novas | |

## K2. Programas que faltam

Quando um programa não está instalado, o KofTerm mostra como baixar o que falta e explica na
coluna. Nada é instalado sem você apertar Enter.

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| K2.1 ★ | Digite (sem Enter) `ufw status` | Coluna: "⚠ ufw não está instalado" e "Para baixar o que falta, use: » sudo apt install ufw" | |
| K2.2 ★ | Rode `ufw status`. O próprio Kali pode perguntar "Você deseja instalá-lo? (N/s)": responda **N** | Na linha vazia aparece `sudo apt install ufw` em cinza e a coluna explica | |
| K2.3 | TAB na linha do K2.2 | O comando vira a linha; **nada roda** até o Enter | |
| K2.4 | Rode `cowsay oi` (programa fora do índice; o Kali não diz o pacote) | Cinza `apt search cowsay`: procura o nome do pacote | |
| K2.5 | Digite (sem Enter) `cowsay oi` de novo | A coluna avisa que não está instalado | |
| K2.6 | Digite `dig kali.org` (já instalado) | **Nenhum** aviso de "não instalado" | |
| K2.7 | Como root (`sudo -i`): rode `ufw status` (N) | Cinza `apt install ufw` (sem sudo) | |
| K2.8 | Rode o `sudo apt install ufw` do K2.3 e digite `ufw status` de novo | O aviso some | |
| K2.9 | Rode `sl` | Sugere `ls` (letras trocadas) | |

## L. Aprendizado e contribuição

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| L.1 | Rode `ip -br a` três vezes; depois digite `ip -b` | Sugere `r a` (aprendeu) | |
| L.2 | `kofterm contribute --preview` | Mostra o que seria enviado: comandos genéricos, **sem** seus nomes de pastas, IPs, usuário ou máquina. Anote qualquer dado pessoal que aparecer | |
| L.3 | Confira o fim do L.2 | Diz que nada foi gravado | |

## M. Desempenho

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| M.1 | Digite rápido uma linha longa e um `?` longo | Sem atraso perceptível entre tecla e tela | |
| M.2 | `grep VmRSS /proc/$PPID/status` | Anote o valor (esperado: cerca de 8 MB ao abrir; sobe um pouco com cada comando novo que ele aprende) | |
| M.3 | Deixe o `top` rodando 3 minutos, saia e repita o M.2 | Quase o mesmo valor (sem vazamento) | |
| M.4 | `yes \| head -200000` | Termina em poucos segundos e o KofTerm continua respondendo | |

## N. Saída e recuperação

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| N.1 ★ | `exit` | A tela de **antes** de abrir o KofTerm volta (como no vim) | |
| N.2 | Feche a janela com o KofTerm aberto; abra outra e rode `stty -a \| head -3` | Nada estranho; `pgrep -a kofterm` não mostra processos esquecidos | |
| N.3 | No terminal de fora: `kofterm < /dev/null` | Mensagem "a entrada padrão não é um terminal", sem travar | |
| N.4 ★ | No terminal de fora: `kofterm selftest` | Cerca de 1 min de linhas `ok`, termina com "49 ok, 0 falharam"; nenhuma pasta `/tmp/kofterm-selftest-*` fica para trás | |
| N.5 | Num KofTerm aberto **depois** de instalar a 0.7 (feche e abra de novo): `printf '\033]7770;0;1000;/tmp\007'; read -r x`, digite `teste456` e Enter; depois `grep -cx teste456 ~/.local/share/kofterm/history` | O `read` termina normalmente e o grep mostra `0` (um marcador falso não captura o que você digita). O `-x` conta só linhas iguais a `teste456`, não a própria linha do grep | |

## P. Instalação (opcional, no fim)

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| P.1 | `kofterm uninstall` | Remove o programa; `history` e `events` continuam em `~/.local/share/kofterm` | |
| P.2 | `cd ~/kofterm && ./install.sh` | Instala de novo; o que você ensinou continua (C.4 ainda sugere) | |
| N.6 | Na pasta pessoal, digite sem Enter `python3 -m http.server 8000`; depois `python3 -m http.server 8000 --bind 127.0.0.1` | O primeiro mostra o aviso amarelo de Atenção (compartilha a pasta pessoal, inclusive ~/.ssh); o segundo não mostra aviso | |
| N.7 | Digite `EXIT` (maiúsculas) e Enter | "comando não encontrado"; o cinza sugere `exit` e a coluna explica que maiúsculas importam | |
| P.3 | `kofterm update` | Mostra `cd ~/kofterm && git pull && ./install.sh` e avisa que nada foi baixado nem executado | |

## R. Achar coisas (0.8.0)

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| R.1 ★ | Rode `ping -c 1 127.0.0.1` e `ls`; depois digite `ping` e aperte Ctrl+R | A coluna vira "Histórico" e lista o `ping` que você rodou; o cinza mostra `→ ping -c 1 127.0.0.1` | |
| R.2 ★ | Enter | O `ping` vai para a linha e **não roda**; Enter de novo roda | |
| R.3 | Digite `xyz`, Ctrl+R, depois Esc | A linha volta a ser `xyz` | |
| R.4 ★ | `cd /etc` e digite `ls sys` + TAB (sem Enter) | A coluna vira "Arquivos" e lista os nomes que começam com `sys` (no Kali: `sysctl.d/`, `sysstat/`, `systemd/`; pastas em azul). Se aparecer um cinza antes, o primeiro TAB aceita o cinza; apague-o e tente de novo | |
| R.5 ★ | TAB algumas vezes, depois Enter | O escolhido muda a cada TAB; o Enter coloca o nome na linha, sem rodar | |
| R.6 ★ | Rode `seq 1 3000` e role a roda do mouse para cima | Os números antigos voltam; no topo, uma faixa "↑ N linhas acima" | |
| R.7 | Shift+PgUp e Shift+PgDn | Rolam meia tela de cada vez | |
| R.8 ★ | Com a faixa no topo, digite uma letra | A tela volta para o fim e a letra entra na linha | |
| R.9 ★ | Segure Shift e arraste o mouse sobre um texto | O texto é selecionado normalmente (para copiar) | |
| R.10 | F3, depois role a roda | A coluna avisa "roda do mouse desligada"; a roda não rola mais (o terminal faz o que fazia antes); F3 de novo liga | |
| R.11 | Abra `vim`, use a roda lá dentro e saia com `:q` | O vim decide o que a roda faz; de volta ao prompt, a roda rola a saída antiga de novo | |

## S. Inglês (0.9.0, opcional)

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| S.1 ★ | Rode `kofterm lang` | "Idioma: português. Para inglês: kofterm lang en" | |
| S.2 ★ | `kofterm lang en`, depois `exit` e abra `kofterm` de novo | A linha de boas-vindas e a coluna estão em inglês; digite `ls -la` devagar e a coluna explica em inglês | |
| S.3 | Digite `sudo rm -rf /` (sem Enter!) | A coluna avisa "⚠ DANGER" com o motivo em inglês | |
| S.4 | F1 | A aba diz "Offline index · 150 commands" | |
| S.6 ★ | Ainda em inglês: digite `? install htop`, depois `? what is my ip` (sem Enter) | O cinza mostra `→ sudo apt update && sudo apt install -y htop` e depois `→ ip a`; a coluna diz "RECIPE" | |
| S.5 ★ | `kofterm lang pt`, `exit` e abra `kofterm` de novo | Tudo volta para o português | |

## T. Emoji e janela estreita (0.9.x)

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| T.1 ★ | Digite `echo 😀 ok` e Enter | Aparece `😀 ok`; o KofTerm continua aberto (a 0.9.0 fechava aqui) | |
| T.2 ★ | Digite `echo 😀 ok` de novo, sem Enter; aperte ← três vezes e depois Backspace | O cursor anda certinho e o Backspace apaga o emoji inteiro (sobra `echo ok`) | |
| T.3 | `mkdir ~/t😀 && cd ~/t😀`, depois `cd ~ && rmdir ~/t😀` | Entra e sai da pasta sem fechar; a coluna à direita continua alinhada | |
| T.4 | `printf 'caf\u00e9 ❤️ 👍🏽 ㉿\n'` | Tudo aparece na mesma linha e a barra da coluna não entorta | |
| T.5 ★ | Aumente a fonte com **Ctrl +** várias vezes até a janela ter menos de 69 colunas | A coluna some e a linha de baixo diz "Janela estreita (N colunas)…"; F2 mostra o mesmo aviso; Ctrl 0 volta tudo | |
| T.6 | Continue com Ctrl + até a janela ficar minúscula | Aparece "KofTerm: janela pequena demais (C×R)"; ao voltar o tamanho, a tela volta | |

## U. Correções da 0.9.2

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| U.1 ★ | Rode `stty raw -echo; sleep 3; stty sane` e, antes de o prompt voltar, digite `echo oi` e Enter | Quando o prompt volta, `echo oi` aparece e roda uma vez só, sem grudar no próximo comando | |
| U.2 | Cole uma linha com mais de 2 mil letras, sem Enter; depois Ctrl+U | A linha aparece na hora, rola dentro da janela e some com Ctrl+U; o KofTerm continua aberto | |
| U.3 | Dentro do `tmux`, abra e feche o `nano` | As letras do prompt continuam normais | |
| U.4 | `? quero o htop` | A sugestão em cinza mostra como instalar o htop | |
| U.5 ★ | `sudo -i` e repita o U.1; depois `exit` | O mesmo resultado, agora como root | |
| U.6 ★ | Abra duas janelas do KofTerm e, na primeira, rode `sudo -i` | A coluna e as sugestões continuam funcionando como root | |

## V. Correções da 0.9.3

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| V.1 ★ | No terminal de fora: `kofterm stress 1` | Em pouco mais de 1 min termina com "5 ok, 0 falharam" | |
| V.2 | Escreva `abc`, aperte Ctrl+C e digite `echo oi` bem depressa, com Enter | Aparece `oi`, sem perder letra | |
| V.3 | Rode `seq 1 20000` e mude o tamanho da janela várias vezes | A janela continua respondendo | |

## W. Correções da 0.9.4

Use só a senha falsa dos passos, nunca uma senha sua.

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| W.1 ★ | Rode `sleep 3` e, antes de o prompt voltar, digite `read -s x` e Enter. Espere o `sleep` acabar, digite `teste789` e Enter | `teste789` não aparece na tela | |
| W.2 ★ | `grep -cx teste789 ~/.local/share/kofterm/history` | `0`: a resposta não foi gravada | |
| W.3 | Rode `mysql -pteste123` (não precisa ter o mysql) e depois `tail -3 ~/.local/share/kofterm/history` | A linha com a senha falsa não aparece | |
| W.4 ★ | Copie duas linhas de uma vez (`echo um` e `echo dois`) e cole no prompt | As duas esperam na linha, separadas por `↵`; nada roda até o Enter. Depois do Enter, rodam uma por vez | |
| W.5 ★ | Rode `sleep 3` e, enquanto espera, digite `echo oi` sem Enter | Quando o prompt volta, `echo oi` está na linha; Enter roda | |
| W.6 | Rode `touch 'nota;echo oi'`; depois digite `ls nota` e aperte TAB | O nome entra como `nota\;echo\ oi`; com Enter, o `ls` mostra o arquivo e nada mais roda | |
| W.7 | Digite `abc`, aperte Ctrl+L e, na mesma hora, digite `def` | A linha fica `abcdef` | |
| W.8 | Rode `set` e depois `echo oi` | Aparece `oi`, sem "comando não encontrado" | |
| W.9 | F1, desça na lista, Enter, Esc e Enter de novo | Abre o mesmo comando outra vez | |
| W.10 ★ | Se você atualizou de uma versão antiga: ↑ algumas vezes e Ctrl+R | Os comandos de antes continuam lá | |
| W.11 | No terminal de fora: `kofterm uninstall --help` | Mostra como usar e diz "Nada foi removido." | |

## X. Correções da 0.9.5

Leia todos os passos antes de começar: o X.1 e os X.3 a X.5 têm tempo contado.

| # | Fazer | Deve acontecer | Resultado |
|---|---|---|---|
| X.1 ★ | Rode `(trap '' TTOU; sleep 20; stty -echo; sleep 30; stty echo) &` e comece a contar. Antes dos 20 s, copie as duas linhas `echo um` e `echo dois` de uma vez e cole no prompt, sem Enter. Aos 25 s, aperte a barra de espaço, depois Ctrl+C, digite `echo oi` e Enter | Ao apertar espaço, o texto colado some da linha. No fim aparece só `oi` (o que você digita pode não aparecer) | |
| X.2 ★ | Quando a contagem chegar a 1 min, aperte Enter e rode `tail -3 ~/.local/share/kofterm/history` | Depois do comando do X.1 vem `echo oi`, sem `echo um` entre os dois: o texto colado não rodou | |
| X.3 ★ | Rode `(trap '' TTOU; sleep 10; stty -echo; sleep 40; stty echo) &` e comece a contar. Copie de novo as duas linhas, `echo um` e `echo dois`, e cole só aos 15 s, sem Enter | Nada roda. As linhas podem ainda não aparecer | |
| X.4 ★ | Logo depois, aperte Enter duas vezes seguidas, bem rápido | As duas linhas aparecem no prompt, separadas por `↵`, e nada roda. Se o segundo Enter chegar depois delas, aparece também o aviso "As linhas coladas voltaram. Nada rodou." | |
| X.5 | Espere 2 s e aperte Enter mais uma vez | Agora elas rodam: `um` e `dois` | |

## Q. Impressões gerais (texto livre)

1. A coluna à direita ajudou ou atrapalhou? A largura está boa?
2. As explicações do índice são claras para quem está começando? Alguma ficou difícil?
3. O modo `?` entendeu o seu jeito de pedir? Que pedidos você esperava que funcionassem?
4. Que comandos ou caminhos do seu curso (Cisco, redes, Linux) faltam no índice?
5. Algo ficou lento, piscou ou deixou lixo na tela?
6. Você usaria o KofTerm no dia a dia de estudo? O que falta para isso?

---

**Se algo quebrar o terminal:** digite `reset` e Enter (mesmo sem ver as letras). Se o KofTerm
travar, feche a janela; nada no sistema é alterado.
