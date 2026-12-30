# Issues do KofTerm 0.9.4 e 0.9.5 no KofLang/Kof4j

São 10 issues, enviadas em 29/12/2026 depois de o Pedro aprovar. O texto publicado é este, com uma saudação na primeira e uma frase de fecho em todas.

Todos foram reproduzidos em 29/12/2026 com o KOF 0.9.0, o pacote mais novo publicado. Os programas e as saídas são os que rodaram. O código da `main` (26/12) e da `lab` do KOF também foi conferido: os trechos apontados como causa não mudaram depois do pacote. As causas são suspeitas, por leitura do código, sem teste de correção.

| Issue | Assunto | Alvo |
|---|---|---|
| [Kof4j#1261](https://github.com/KofLang/Kof4j/issues/1261) | `time.collect()` com `spawn` apaga dados em uso | native |
| [Kof4j#1262](https://github.com/KofLang/Kof4j/issues/1262) | `readFile` e `readLine` sem a verificação de null | native e JVM |
| [Kof4j#1263](https://github.com/KofLang/Kof4j/issues/1263) | `indexOf`, `lastIndexOf` e `split` quadráticos | native |
| [Kof4j#1264](https://github.com/KofLang/Kof4j/issues/1264) | `time.collect()` falha ao executar | JVM |
| [Kof4j#1265](https://github.com/KofLang/Kof4j/issues/1265) | Memória cresce 1 MB por coleta | native |
| [Kof4j#1266](https://github.com/KofLang/Kof4j/issues/1266) | Comando desconhecido termina com código 0 | CLI |
| [Kof4j#1267](https://github.com/KofLang/Kof4j/issues/1267) | UTF-8 inválido: respostas diferentes e leitura além do fim | native |
| [Kof4j#1268](https://github.com/KofLang/Kof4j/issues/1268) | PKG006 indica arquivo que existe; `kof test` sem dica | CLI |
| [Kof4j#1269](https://github.com/KofLang/Kof4j/issues/1269) | `contains` com `\u0000` responde errado | native |
| [Kof4j#1270](https://github.com/KofLang/Kof4j/issues/1270) | Documentar que `extern` não libera o texto do C | documentação |


---

## [Kof4j#1261](https://github.com/KofLang/Kof4j/issues/1261)

**Título:** [native] `time.collect()` com um `spawn` em andamento apaga dados que a outra tarefa ainda usa

**Labels sugeridos:** bug, native

### Summary

No alvo native, chamar `time.collect()` enquanto uma tarefa de `spawn` está rodando libera objetos que a tarefa ainda usa. A memória é reaproveitada e a tarefa passa a ver os dados de outra parte do programa. Não há erro nem aviso, e o código de saída é 0.

A `docs/spec/memory-safety.md` (C-04) já registra que as pilhas das tarefas não são raízes da coleta e que, por isso, a coleta automática é desligada depois do primeiro `spawn`. Não encontrei registro de que a coleta manual continua ligada nesse caso.

### Target

Native. A JVM não pôde ser comparada com o mesmo programa, porque `time.collect()` falha nela ([Kof4j#1264](https://github.com/KofLang/Kof4j/issues/1264)).

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`

### Operating system

Kali Linux x86_64 com glibc 2.43

### Minimal reproduction

```kof
List<String> build() {
    var parts = listOf<String>()
    var i = 0
    while (i < 300) {
        parts.add("trabalho-" + i)
        i = i + 1
    }
    time.sleep(300)
    return parts
}

main() {
    var job = spawn build()
    time.sleep(100)
    time.collect()
    var other = listOf<String>()
    var i = 0
    while (i < 3000) {
        other.add("principal-" + i)
        i = i + 1
    }
    var parts = await job
    println(parts.size + " itens")
    println(parts.get(0))
    println(parts.get(299))
}
```

### Command used

`kof build . --target native --output out` e depois `./out/Default/Main`

### Expected behavior

```
300 itens
trabalho-0
trabalho-299
```

É o que o native e a JVM imprimem quando a linha `time.collect()` é retirada.

### Actual behavior

A lista da tarefa virou a lista do `main`. A primeira linha saiu errada em 10 de 10 execuções no native, e a saída completa foi esta:

```
3000 itens
principal-0
principal-299
```

**Contorno:** não chamar `time.collect()` em programa que usa `spawn`.

**Suspeita de causa, por leitura do código:** `kof_alloc` só coleta se `kof_spawn_count` for zero, mas `time.collect()` chama `kof_gc_collect_now` direto, sem essa verificação. Usar a mesma verificação nos dois caminhos evitaria a perda de dados.

### Kof intent and existing idiom

Pedir uma limpeza de memória em um momento calmo do programa.

### Kof contract source

`docs/spec/memory-safety.md`, regra L-02 (a coleta nunca libera objetos alcançáveis) e C-04.

### Classification (D-KOF-FIRST Gate 4)

Real bug

### Checklist

- [x] Pesquisei as issues existentes, abertas e fechadas, e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo é Kof válido, conferido em `docs/language-reference/` e em `training/anti-patterns/fake-idioms.md`.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

---

## [Kof4j#1262](https://github.com/KofLang/Kof4j/issues/1262)

**Título:** `readFile()` e `readLine()` podem devolver null, mas o compilador não exige a verificação (SEM049)

**Labels sugeridos:** bug, native, jvm

### Summary

A referência diz que `readFile()` e `readLine()` devolvem `String?`. Usar o resultado sem verificar compila sem erro. Quando o valor é null, o programa native termina com falha de segmentação e a JVM lança `NullPointerException`.

`File("...").readText()` está certo: o mesmo programa é recusado com SEM049.

### Target

Native e JVM. Os outros alvos não foram testados.

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`

### Operating system

Kali Linux x86_64 com glibc 2.43

### Minimal reproduction

```kof
main() {
    var s = readFile("naoexiste.txt")
    println("tamanho " + s.length())
}
```

O arquivo não existe. O mesmo ocorre com `var s = readLine()` e a entrada vazia (`< /dev/null`).

### Command used

`kof build . --target native --output out` e depois `./out/Default/Main`; na JVM, `kof run main.kf --target jvm`

### Expected behavior

Erro de compilação, como acontece com `File("naoexiste.txt").readText()`:

```
main.kf:3:36: error: receiver is nullable (T?); narrow first: if (x != null) { x.method() } [SEM049]
```

### Actual behavior

Compila nos dois alvos.

Native: falha de segmentação, código de saída 139.

JVM:

```
java.lang.NullPointerException: Cannot invoke "String.length()" because "s" is null
	at Default.Main.main(main.kf:3)
```

**Contorno:** escrever `if (s != null) { ... }` por conta própria.

**Suspeita de causa, por leitura do código:** `BuiltinCallTyper.java` dá às duas funções o tipo `String`, enquanto `MethodCallTyper.java` dá `String?`.

### Kof intent and existing idiom

Ler um arquivo que pode não existir.

### Kof contract source

`docs/language-reference/type-system.md`, na lista "Sources of `T?`", cita `readLine()` e `readFile()`. `docs/stdlib/IO.md` diz que `readFile()` devolve `String?`.

### Classification (D-KOF-FIRST Gate 4)

Real bug

### Checklist

- [x] Pesquisei as issues existentes, abertas e fechadas, e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo usa só construções do Kof, conferidas em `docs/language-reference/`. Ele deveria ser recusado pelo compilador, e esse é o defeito relatado.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

---

## [Kof4j#1263](https://github.com/KofLang/Kof4j/issues/1263)

**Título:** [native] `indexOf`, `lastIndexOf` e `split` com texto de duas letras têm custo quadrático

**Labels sugeridos:** bug, native

### Summary

No alvo native, procurar um texto com `indexOf(x)`, `indexOf(x, início)` ou `lastIndexOf(x)` fica quatro vezes mais lento cada vez que o tamanho dobra. `contains` faz a mesma busca em menos de 1 ms. `split` com um separador de mais de uma letra também é afetado. O tema é próximo da #1237, que corrigiu o `charAt`.

No KofTerm, um teste automático procurava textos na saída do terminal com `indexOf` e gastava cerca de 45 s em 300 mil linhas. Com `contains` antes do `indexOf`, isso deixou de acontecer.

### Target

Native. Na JVM o tempo não cresce assim.

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`

### Operating system

Kali Linux x86_64 com glibc 2.43

### Minimal reproduction

```kof
main() {
    var s = "a"
    while (s.length() < 65536) {
        s = s + s
        if (s.length() >= 8192) {
            var n = s.length()
            var t0 = time.now()
            var a = s.indexOf("zz")
            var t1 = time.now()
            var b = s.indexOf("zz", 1)
            var t2 = time.now()
            var c = s.lastIndexOf("zz")
            var t3 = time.now()
            var d = s.contains("zz")
            var t4 = time.now()
            println(n + " letras: indexOf " + (t1 - t0) + " ms, indexOf com inicio " + (t2 - t1) + " ms, lastIndexOf " + (t3 - t2) + " ms, contains " + (t4 - t3) + " ms (" + a + " " + b + " " + c + " " + d + ")")
        }
    }
}
```

### Command used

`kof build . --target native --output out` e depois `./out/Default/Main`; na JVM, `kof run main.kf --target jvm`

### Expected behavior

Tempo proporcional ao tamanho do texto, como na JVM e como em `contains`.

### Actual behavior

Uma busca sem resultado, em milissegundos.

| Letras | `indexOf(x)` | `indexOf(x, 1)` | `lastIndexOf(x)` | `contains(x)` | JVM, todas |
|---|---|---|---|---|---|
| 8.192 | 28 | 23 | 29 | 0 | 0 |
| 16.384 | 110 | 131 | 121 | 0 | 0 |
| 32.768 | 464 | 437 | 439 | 0 | 0 |
| 65.536 | 1.816 | 1.713 | 1.739 | 0 | até 1 |

`s.split("zz")` em um texto de 65.538 letras, com uma única ocorrência no fim, levou 2.581 ms no native e 1 ms na JVM. `replace("zz", "y")` no mesmo texto levou menos de 1 ms.

**Contorno:** perguntar com `contains` antes e só então chamar `indexOf`. Ajuda quando o texto não está lá; quando está, o custo continua dependendo da posição.

**Suspeita de causa, por leitura do código:** as rotinas `kof_string_index_of`, `kof_string_index_of2`, `kof_string_last_index_of` e `kof_string_last_index_of2` chamam `.Lkof_substr_walk` a cada posição, e essa rotina converte a posição em byte recomeçando do início do texto. Avançar o byte junto com a posição, ou buscar por bytes e converter só o resultado, evitaria o recomeço. `split` com texto usa `kof_string_index_of2`.

### Kof intent and existing idiom

Procurar um trecho dentro de um texto grande.

### Kof contract source

`docs/philosophy.md`, seção 4 (o mesmo código em vários alvos) e seção 13 (desempenho sem escrever código feio).

### Classification (D-KOF-FIRST Gate 4)

Target divergence

### Checklist

- [x] Pesquisei as issues existentes, abertas e fechadas, e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo é Kof válido, conferido em `docs/language-reference/` e em `training/anti-patterns/fake-idioms.md`.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

---

## [Kof4j#1264](https://github.com/KofLang/Kof4j/issues/1264)

**Título:** `time.collect()` compila para a JVM, mas falha ao executar com NoClassDefFoundError: kof/time/Time

**Labels sugeridos:** bug, jvm

### Summary

Um programa que chama `time.collect()` compila sem erro para a JVM e para quando chega nessa linha. No native ele funciona. `time.now()` e `time.sleep()` funcionam nos dois.

### Target

JVM

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`

### Operating system

Kali Linux x86_64 com glibc 2.43

### Minimal reproduction

```kof
main() {
    time.collect()
    println("fim")
}
```

### Command used

`kof run main.kf --target jvm`. O resultado é o mesmo com `kof build . --target jvm`.

### Expected behavior

Imprimir `fim`, como no native.

### Actual behavior

JVM:

```
java.lang.NoClassDefFoundError: kof/time/Time
	at Default.Main.main(main.kf:2)
```

Native:

```
fim
```

**Contorno:** não chamar `time.collect()` em código que também roda na JVM.

**Suspeita de causa, por leitura do código:** `time.collect()` vira a chamada `kof_gc_collect_now`. A função existe em `JvmTimeRuntime.java`, mas a lista de funções do runtime em `JvmRuntime.java` só reconhece nomes que começam com `kof_time_`, e este começa com `kof_gc_`. A §426 corrigiu o caso parecido no alvo JS. O teste `collectOnJvmAndX86HasNoGap`, citado nela, confere a compilação; não encontrei um que execute o programa na JVM.

### Kof intent and existing idiom

Pedir uma limpeza de memória, com o mesmo código nos dois alvos.

### Kof contract source

`docs/bugs-and-gaps/known-bugs.md`, §426, informa que `time.collect()` está implementado na JVM. `docs/philosophy.md`, seção 4.

### Classification (D-KOF-FIRST Gate 4)

Real bug

### Checklist

- [x] Pesquisei as issues existentes, abertas e fechadas, e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo é Kof válido, conferido em `docs/language-reference/` e em `training/anti-patterns/fake-idioms.md`.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

---

## [Kof4j#1265](https://github.com/KofLang/Kof4j/issues/1265)

**Título:** [native] A memória cresce cerca de 1 MB a cada coleta em um programa que só cria objetos temporários

**Labels sugeridos:** bug, native

### Summary

No alvo native, um laço que cria objetos e os abandona faz a memória do processo crescer sem parar, cada vez mais devagar. Nada fica guardado pelo programa. Chamar `time.collect()` de tempos em tempos mantém a memória parada, o que indica que os objetos podiam ser reaproveitados.

É diferente da #1256, que trata de literais, e vem do ritmo de coleta criado na #781. Em um programa que fica aberto por horas, como o KofTerm, o consumo só sobe.

### Target

Native

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`

### Operating system

Kali Linux x86_64 com glibc 2.43

### Minimal reproduction

```kof
class P {
    Int a = 0
}

churn(Int turns, Boolean clean) {
    var i = 0
    while (i < turns) {
        var p = P()
        p.a = i
        i = i + 1
        if (clean && i % 10000 == 0) {
            time.collect()
        }
    }
}

main(args: List<String>) {
    var turns = 1000000
    if (args.size > 0) {
        turns = args.get(0).toInt()
    }
    churn(turns, args.size > 1)
    println("fim")
}
```

### Command used

`kof build . --target native --output out` e depois `./out/Default/Main 12000000`. O segundo argumento, qualquer que seja, liga o `time.collect()`.

### Expected behavior

Memória estável, porque só um objeto fica vivo por vez.

### Actual behavior

Pico de memória residente, medido com `ru_maxrss`.

| Voltas | Sem `time.collect()` | Com `time.collect()` a cada 10 mil voltas |
|---|---|---|
| 1 milhão | 13,2 MB | não medido |
| 3 milhões | 21,3 MB | não medido |
| 12 milhões | 41,2 MB em 3,87 s | 12,7 MB em 5,05 s |

Um programa pequeno ocupa cerca de 12,5 MB na mesma máquina. Na JVM, o mesmo programa com 12 milhões de voltas terminou normalmente, com pico de 72 MB, que inclui a própria JVM.

**Contorno:** chamar `time.collect()` nas pausas do programa. Só serve para programas sem `spawn` e fora da JVM ([Kof4j#1261](https://github.com/KofLang/Kof4j/issues/1261) e [Kof4j#1264](https://github.com/KofLang/Kof4j/issues/1264)).

**Suspeita de causa, por leitura do código:** em `RuntimeMemory.java`, quando nenhum bloco livre serve, `kof_alloc` só coleta se a memória já avançou 1 MiB desde a última coleta. Assim, cada nova coleta exige 1 MiB novo, mesmo quando quase tudo é lixo. Contar os bytes alocados desde a última coleta, e não só o avanço da memória, manteria o ganho da #781 sem esse crescimento.

### Kof intent and existing idiom

Criar objetos temporários em um programa que fica aberto por muito tempo.

### Kof contract source

`docs/philosophy.md`, seção 5, diz que o programador não deveria precisar evitar vazamentos de memória.

### Classification (D-KOF-FIRST Gate 4)

Real bug

### Checklist

- [x] Pesquisei as issues existentes, abertas e fechadas, e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo é Kof válido, conferido em `docs/language-reference/` e em `training/anti-patterns/fake-idioms.md`.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

---

## [Kof4j#1266](https://github.com/KofLang/Kof4j/issues/1266)

**Título:** Comando desconhecido na CLI, como `kof --version`, termina com código de saída 0

**Labels sugeridos:** bug, tooling

### Summary

`kof --version` responde `unknown: --version`, mostra a ajuda e termina com código 0. O comando certo é `kof version`, e ele funciona. O problema é o código de saída: um script que chama um comando escrito errado, ou que não existe naquela versão, entende que deu certo.

Seria útil também aceitar `--version` e `--help`, que são os nomes que muita gente tenta primeiro.

### Target

CLI. Não depende do alvo.

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`

### Operating system

Kali Linux x86_64 com glibc 2.43

### Minimal reproduction

```bash
kof naoexiste
echo $?
kof --version
echo $?
```

### Command used

Os comandos acima.

### Expected behavior

Código de saída diferente de 0 para comando desconhecido.

### Actual behavior

Nos dois casos, a mensagem `unknown: ...` sai na saída de erro, a ajuda sai na saída normal e o código é 0. `kof version` imprime `kof 0.9.0`.

**Contorno:** usar `kof version` e conferir o texto da resposta, não só o código de saída.

**Suspeita de causa, por leitura do código:** em `Main.java`, o caso `default` escreve a mensagem e a ajuda sem chamar `System.exit(1)`. O caso `version` já recusa opções desconhecidas com código 1.

### Kof intent and existing idiom

Conferir a versão do Kof em um script de instalação ou de integração contínua.

### Kof contract source

Não encontrei na documentação uma regra para este caso. O próprio `Main.java` já aplica a ideia ao comando `version`, com o comentário "não ignorar em silêncio".

### Classification (D-KOF-FIRST Gate 4)

Contract ambiguity

### Checklist

- [x] Pesquisei as issues existentes, abertas e fechadas, e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [ ] O exemplo é Kof válido. Não se aplica: o relato trata da linha de comando.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

---

## [Kof4j#1267](https://github.com/KofLang/Kof4j/issues/1267)

**Título:** [native] Texto com UTF-8 inválido: `contains` e `indexOf` discordam e `substring` copia bytes além do fim

**Labels sugeridos:** bug, native, jvm

### Summary

Quando um texto tem um byte fora do UTF-8, o que acontece com um arquivo corrompido ou cortado, o native e a JVM se comportam de formas diferentes:

- `contains` encontra o trecho e `indexOf` responde -1;
- `length` conta errado, porque o byte solto leva os seguintes junto ou conta como duas letras;
- `substring` na última letra copia bytes que não são do texto;
- se o byte solto parece o começo de um emoji, `substring` pode encerrar o programa;
- na JVM, `readFile` devolve null para o arquivo inteiro.

No KofTerm, um histórico corrompido impedia o programa de abrir.

### Target

Native, com diferença em relação à JVM

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`

### Operating system

Kali Linux x86_64 com glibc 2.43

### Minimal reproduction

```kof
main() {
    var s = readFile("dados.txt")
    if (s != null) {
        println("length " + s.length())
        println("contains " + s.contains("bc") + ", indexOf " + s.indexOf("bc"))
        var last = s.substring(s.length() - 1, s.length())
        println("ultima letra: [" + last + "]")
    } else {
        println("null")
    }
}
```

O arquivo `dados.txt` é criado antes, com um destes comandos:

```bash
printf 'a\342bc' > dados.txt
printf 'xy\342' > dados.txt
printf 'xy\360' > dados.txt
```

### Command used

`kof build . --target native --output out` e depois `./out/Default/Main`; na JVM, `kof build . --target jvm --output out-jvm` e `java -cp out-jvm Default.Main`

### Expected behavior

A mesma resposta nos dois alvos, sem ler além do fim do texto. A decisão pode ser trocar os bytes inválidos por U+FFFD ou recusar o texto na leitura.

### Actual behavior

| Conteúdo | Native | JVM |
|---|---|---|
| `a\342bc` | `length 2`, `contains true, indexOf -1` | `null` |
| `xy\342` | `length 3`; a última letra sai com 3 bytes: `342 000 000` | `null` |
| `xy\360` | `length 4`; `Runtime error: substring cannot split an astral code point`, código 1 | `null` |
| `ok bc` (válido) | `length 5`, `contains true, indexOf 3` | igual |

Em `xy\342`, os dois bytes 0 não fazem parte do arquivo: foram lidos depois do fim do texto.

Um `extern` que devolve `String` com os mesmos bytes `a 342 b c` dá no native o mesmo resultado. Na JVM ele troca o byte por U+FFFD: `length 4`, `contains true, indexOf 2`.

**Contorno:** trocar os bytes inválidos antes de criar a String.

**Suspeita de causa, por leitura do código:** `.Lkof_substr_walk` avança 2, 3 ou 4 bytes conforme o primeiro byte, sem conferir se os seguintes são de continuação nem se cabem no texto. Um limite pelo tamanho do texto já evitaria a leitura além do fim.

### Kof intent and existing idiom

Ler um arquivo de texto que pode estar danificado.

### Kof contract source

`docs/stdlib/IO.md` diz que o texto é sempre UTF-8 e que null é para arquivo inexistente. Não encontrei o que deve acontecer com bytes inválidos.

### Classification (D-KOF-FIRST Gate 4)

Target divergence

### Checklist

- [x] Pesquisei as issues existentes, abertas e fechadas, e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo é Kof válido, conferido em `docs/language-reference/` e em `training/anti-patterns/fake-idioms.md`.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

---

## [Kof4j#1268](https://github.com/KofLang/Kof4j/issues/1268)

**Título:** Mensagem do PKG006 indica um arquivo que existe, e `kof test` não explica como usar classes de outro arquivo

**Labels sugeridos:** documentation, tooling

### Summary

São dois pontos ligados, encontrados ao testar um projeto com vários arquivos sem `package`:

1. `kof build` junta os arquivos da pasta, mas `kof test arquivo.kf` compila cada um sozinho. Li no código que isso é proposital. O erro, porém, é apenas `Undefined variable or type`, sem indicar o caminho.
2. A tentativa natural é importar o arquivo vizinho. A mensagem do PKG006 diz que esperava `lib.kf` na raiz, e o arquivo está lá.

A forma que funciona é usar `package`, `import` e `--module-root`. Com ela, `kof test` e `kof build` passaram, inclusive no native.

### Target

CLI e compilador. Testei com `--target jvm` e `--target native`.

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`

### Operating system

Kali Linux x86_64 com glibc 2.43

### Minimal reproduction

`src/lib.kf`:

```kof
class Conta {
    static Int dobro(Int x) {
        return x * 2
    }
}
```

`src/calc.kf`:

```kof
import lib

Int quatro() {
    return Conta.dobro(2)
}

test "quatro" {
    assert(quatro() == 4)
}
```

### Command used

`kof test src/calc.kf`. O resultado é o mesmo com `--module-root src`. O caso 1 é o mesmo arquivo sem a linha `import lib`.

### Expected behavior

No caso 2, aceitar o import ou dizer que arquivos na raiz não podem ser importados. No caso 1, uma dica como "use package e import, com --module-root".

### Actual behavior

Caso 1, sem o import:

```
calc.kf:2:12: error: Undefined variable or type: 'Conta' [SEM011]
```

Caso 2, com o import:

```
:0:0: error: import 'lib' not found in the module (expected lib/ or lib.kf under the root or the official libraries) [PKG006]
```

**Contorno:** pôr os arquivos em `src/app/`, com `package app` e `import app.Conta`, e rodar `kof test --module-root src src/app/calc.kf`.

**Suspeita de causa, por leitura do código:** em `CompilerImports.java`, a procura por arquivo só acontece quando o import tem um ponto (`lastDot > 0`), mas a mensagem sugere `lib.kf` também para imports sem ponto.

### Kof intent and existing idiom

Testar uma função que usa uma classe de outro arquivo do projeto.

### Kof contract source

`docs/language-reference/modules.md`, seções 1 e 3.1, e `learn/23-testing.md`, que mostra `--module-root` mas não diz que os arquivos vizinhos sem `package` ficam de fora.

### Classification (D-KOF-FIRST Gate 4)

Contract ambiguity

### Checklist

- [x] Pesquisei as issues existentes, abertas e fechadas, e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo é Kof válido, conferido em `docs/language-reference/` e em `training/anti-patterns/fake-idioms.md`.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

---

## [Kof4j#1269](https://github.com/KofLang/Kof4j/issues/1269)

**Título:** [native] `contains` pode responder true para um texto que não está lá, quando a busca tem `\u0000`

**Labels sugeridos:** bug, native

### Summary

No alvo native, a última comparação de `contains` pode continuar depois do fim do texto. Se o trecho procurado termina com o caractere `\u0000`, ele casa com o byte 0 que o runtime guarda depois do texto, e a resposta sai errada. `indexOf` responde certo. É um caso raro, mas o programa é Kof válido e a leitura passa do fim do texto.

### Target

Native

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`

### Operating system

Kali Linux x86_64 com glibc 2.43

### Minimal reproduction

```kof
main() {
    println("" + "ab".contains("b\u0000"))
    println("" + "ab".indexOf("b\u0000"))
}
```

### Command used

`kof build . --target native --output out` e depois `./out/Default/Main`; na JVM, `kof run main.kf --target jvm`

### Expected behavior

```
false
-1
```

### Actual behavior

Native:

```
true
-1
```

JVM:

```
false
-1
```

**Contorno:** não usar `\u0000` em buscas com `contains`.

**Suspeita de causa, por leitura do código:** em `kof_string_contains`, o laço externo vai até o último byte do texto, e não até o último ponto em que o trecho procurado ainda cabe. Parar em `tamanho do texto - tamanho do trecho` resolveria e ainda pouparia comparações.

### Kof intent and existing idiom

Procurar um marcador dentro de um texto.

### Kof contract source

`docs/philosophy.md`, seção 14 (native e JVM têm a mesma semântica).

### Classification (D-KOF-FIRST Gate 4)

Target divergence

### Checklist

- [x] Pesquisei as issues existentes, abertas e fechadas, e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo é Kof válido, conferido em `docs/language-reference/` e em `training/anti-patterns/fake-idioms.md`.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

---

## [Kof4j#1270](https://github.com/KofLang/Kof4j/issues/1270) (pedido de documentação, modelo `documentation.yml`)

**Título:** [docs] Avisar que um `extern` que devolve `String` não libera o texto criado pelo C

**Labels sugeridos:** documentation

### Affected page or file

`learn/40-low-level.md` e `training/idioms/interop.md`

### Type of issue

Missing information

### Description

O Kof copia o texto que a função C devolve e não libera o original. Isso está certo para `getenv`, cujo texto não pertence a quem chama. Com funções que criam o texto, como `strdup` e `strndup`, cada chamada deixa uma cópia para trás.

A regra aparece em `docs/ffi-abi-structs.md` (D6-5, "copied then never owned") e na tabela de `docs/spec/memory-safety.md`, seção 7, mas não encontrei o aviso nas páginas que ensinam a usar `extern`.

```kof
extern "libc.so.6" strndup(String s, Long n): String
extern "libc.so.6" getenv(String name): String

main(args: List<String>) {
    var i = 0
    var total = 0
    while (i < 6000000) {
        if (args.size > 0) {
            total = total + strndup("um texto qualquer", 17L).length()
        } else {
            total = total + getenv("TEXTO").length()
        }
        i = i + 1
    }
    println("fim " + total)
}
```

Pico de memória residente com 6 milhões de chamadas, medido com `ru_maxrss`, com a variável de ambiente `TEXTO` igual a "um texto qualquer". O `strndup` é usado quando o programa recebe um argumento.

| Função | Native 0.9.0 | JVM 0.9.0 com `-Xmx64m` |
|---|---|---|
| `getenv` | 45,3 MB | 129,3 MB |
| `strndup` | 230,5 MB | 311,4 MB |

A diferença, perto de 180 MB nos dois alvos, equivale a cerca de 32 bytes por chamada, o tamanho esperado de cada cópia.

Ambiente: 0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`, Kali Linux x86_64 com glibc 2.43.

### Suggested change

Uma frase nas duas páginas, por exemplo: "O texto devolvido é copiado e o ponteiro do C não é liberado. Se a função entrega um texto que precisa de `free`, declare o retorno como `Long`, copie o conteúdo e chame `free`."

**Contorno usado no KofTerm:** copiar para uma memória própria com uma função que devolve o mesmo endereço e liberar depois.

```kof
extern "libc.so.6" malloc(Long n): Long
extern "libc.so.6" free(Long p): void
extern "libc.so.6" memmove(Long d, Long s, Long n): String

String textAt(Long p, Long n) {
    var tmp = malloc(n + 1L)
    if (tmp == 0L) {
        return ""
    }
    buffer.poke8(tmp + n, 0)
    var s = memmove(tmp, p, n)
    free(tmp)
    return s
}
```
