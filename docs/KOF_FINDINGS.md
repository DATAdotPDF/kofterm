# Achados no KOF (target native x86_64)

Problemas encontrados durante o desenvolvimento do KofTerm, com reprodução mínima e o contorno
usado no projeto. Escrito para virar issue(s) no repositório central do KOF,
[KofLang/Kof4j](https://github.com/KofLang/Kof4j), com todo o respeito ao trabalho da Mel Santos
e dos contribuidores.

Ambiente dos primeiros achados: KOF 0.6.6 (release oficial, SHA-256 conferido), Kali Linux x86_64, glibc 2.43,
`kof build --target native`.

**Reportados em 21/10/2026:** 1 → [Kof4j#931](https://github.com/KofLang/Kof4j/issues/931),
2 → [Kof4j#932](https://github.com/KofLang/Kof4j/issues/932),
3 → [Kof4j#933](https://github.com/KofLang/Kof4j/issues/933),
4 → [Kof4j#934](https://github.com/KofLang/Kof4j/issues/934).
Texto enviado: [docs/issues/kof4j-drafts.md](issues/kof4j-drafts.md).

**Conferidos no KOF 0.9.0 em 28/12/2026:** 1, 2, 3, 4 e 6 estão corrigidos. 5, 7 e 8 continuam; o 7
já consta da lista de defeitos conhecidos do KOF. O KofTerm compila com o 0.9.0 e passa em 27 de 27
checagens. O `charAt` ficou muito mais rápido (32 mil letras: de 316 ms para menos de 1 ms).
**Reportados em 28/12/2026:** 5 → [Kof4j#1256](https://github.com/KofLang/Kof4j/issues/1256),
8 → [Kof4j#1257](https://github.com/KofLang/Kof4j/issues/1257),
9 → [Kof4j#1258](https://github.com/KofLang/Kof4j/issues/1258),
10 → [Kof4j#1259](https://github.com/KofLang/Kof4j/issues/1259).
Texto enviado: [docs/issues/kof4j-0.9.0-drafts.md](issues/kof4j-0.9.0-drafts.md).

**KOF 0.8.1 (estável mais nova em 28/12/2026):** duas falhas do native impediam o KofTerm de abrir. As duas
já estão corrigidas no 0.9.0 (pré-lançamento).
- **Falha ao iniciar qualquer programa** ([Kof4j#1220](https://github.com/KofLang/Kof4j/issues/1220)): `_start` pede memória antes de gravar o fim da pilha, e a
  coleta lê 4 KB além dela. Um `println("oi")` falhou em 71 de 200 vezes com o ambiente vazio, 35 de 200 com 2.000
  letras e nenhuma com 4.000. Na Kali, o KofTerm falhou em 61 de 300 aberturas com o ambiente da área de trabalho. Não há contorno no código.
- **`"".trim()` pede memória até acabar** (§1230 do KOF, corrigido em 26/11/2026): com o texto vazio ou só de espaços, um
  registrador fica sem valor. No 0.6.6, `"   ".trim()` encerra com falha de segmentação. **Contorno:** `trimmed()`, em
  `model.kf`. Com ele, o autoteste passa em 28 de 28 no 0.6.6 e, com o ambiente grande, no 0.8.1.

Velocidade e memória do KofTerm são praticamente iguais nos três. Pedido de uma versão estável com as duas correções:
[Kof4j#1260](https://github.com/KofLang/Kof4j/issues/1260). Desde então o projeto usa o 0.9.0.

## Situação em 29/12/2026, com o KOF 0.9.0

O pacote de 25/12/2026 ainda é o mais novo publicado. Os textos das issues #1261 a #1270,
enviadas em 29/12/2026, estão em [docs/issues/kof4j-0.9.4-drafts.md](issues/kof4j-0.9.4-drafts.md).

| Achado | Situação no 0.9.0 |
|---|---|
| 1, 2, 3 e 4 | corrigidos (#931 a #934) |
| 5, 8, 9 e 10 | relatados, abertos (#1256 a #1259) |
| 6 | corrigido; não precisa de relato |
| 7 | continua; o KOF já o registra como defeito conhecido (43) |
| 11 | continua; [Kof4j#1265](https://github.com/KofLang/Kof4j/issues/1265) |
| 12 | é regra do KOF, pouco documentada; [Kof4j#1270](https://github.com/KofLang/Kof4j/issues/1270) |
| 13 | `indexOf`, `lastIndexOf` e `split` quadráticos; [Kof4j#1263](https://github.com/KofLang/Kof4j/issues/1263) |
| 14 | `time.collect()` com `spawn` apaga dados em uso; [Kof4j#1261](https://github.com/KofLang/Kof4j/issues/1261) |
| 15 | `time.collect()` falha na JVM; [Kof4j#1264](https://github.com/KofLang/Kof4j/issues/1264) |
| 16 | `readFile` e `readLine` sem verificação de null; [Kof4j#1262](https://github.com/KofLang/Kof4j/issues/1262) |
| 17 | UTF-8 inválido; [Kof4j#1267](https://github.com/KofLang/Kof4j/issues/1267) |
| 18 | `contains` com `\u0000` responde errado; [Kof4j#1269](https://github.com/KofLang/Kof4j/issues/1269) |
| 19 | `kof test` e classes de outros arquivos: regra do KOF; mensagem do PKG006 errada, [Kof4j#1268](https://github.com/KofLang/Kof4j/issues/1268) |
| 20 | comando desconhecido termina com código 0; [Kof4j#1266](https://github.com/KofLang/Kof4j/issues/1266) |

Também corrigidos: a falha ao iniciar (#1220), o `trim()` de texto vazio, a lentidão do `charAt` (#1237), `Buffer(U8)`
como parâmetro de função comum e o `kof build` de projeto com `package`, que passou a aceitar `--module-root` (#1227).

---

## 1. `extern` com o nome de um builtin é desviado em silêncio

```kof
extern "libc.so.6" poll(Long fds, Long nfds, Int timeout): Int

main() {
    var r = poll(0L, 0L, 200)
    println("r=" + r)   // imprime "r=null"; r == 0 e r > 0 são falsos
}
```

A chamada vai para o `poll(handle)` de concorrência do KOF, não para a libc. Compila sem aviso.
**Contorno:** `ppoll`. **Sugestão:** erro de compilação (ou aviso) quando um `extern` tem o mesmo
nome de um builtin.

## 2. Função do usuário com o nome de um builtin também é trocada em silêncio

Uma função própria `writeFile(String path, String content)` nunca era executada: o KOF chamava
a função nativa de mesmo nome. Só foi percebido porque o arquivo saía com permissão `644` em vez
de `600`. **Contorno:** renomear para `saveFile` (e `readLines` para `loadLines`, por precaução).
**Sugestão:** a declaração do usuário deveria ter prioridade, ou o compilador deveria recusar.

## 3. `Map<String, V>` derruba o programa por volta de 3.650 chaves

```kof
main() {
    var m = mapOf<String, Int>()
    var i = 0
    while (i < 5000) {
        m.put("chave" + i, i)
        i = i + 1
    }
    println("ok " + m.size)   // native: SIGSEGV (exit 139) perto de 3.650; JVM: "ok 5000"
}
```

`List<String>` com 20.000 itens e 300.000 Strings temporárias funcionam; o problema é só o `Map`.
**Contorno:** um mapa escrito em KOF (`KtIntMap`/`KtTextMap` em `src/model.kf`), com baldes de
`List` e `String.hashCode()`, testado com 20.000 chaves.

## 4. `extern` declarado num arquivo compilado depois passa `String` errado

Projeto com `brain.kf` e `libc.kf` (os arquivos são compilados em ordem alfabética):

```kof
// libc.kf
extern "libc.so.6" access(String path, Int mode): Int

// brain.kf
class Brain {
    Int check() {
        return access("/tmp", 0)   // -1, errno 2 (ENOENT), até com caminho literal
    }
}

// main.kf
main() {
    println(access("/tmp", 0))    // 0, correto
    println(Brain().check())      // -1
}
```

Renomear `libc.kf` para `00_libc.kf` (compila antes) faz `brain.kf` funcionar. **Contorno:**
`src/00_libc.kf`. **Sugestão:** resolver os `extern` antes de gerar código de qualquer arquivo.

## 5. Literal de String avaliado num laço cria uma String nova a cada vez

```kof
main() {
    var l = listOf<String>()
    l.add("x")
    var i = 0
    while (i < 2000000) {
        l.set(0, " ")     // cada avaliação de " " aloca
        i = i + 1
    }
}
```

Medido com `/proc/self/statm`: +3.584 páginas residentes (14 MB) depois de 2 milhões de
avaliações. O mesmo laço usando um campo `String space = " "` não aumentou nada. Junto com o
coletor do native, que recupera só parte das Strings temporárias (200 mil Strings por rodada
deixaram ~2 MB a mais a cada rodada), isso fazia o emulador de terminal do KofTerm crescer
~27 MB por minuto com o `top` aberto. **Contorno:** constantes do caminho quente em campos;
tela montada num buffer C com `stpcpy`. **Sugestão:** internar literais (um objeto por literal).

---

## 6. Constante `static` não serve de valor para `buffer.poke*` dentro de método de classe (corrigido no 0.9.0)

```kof
extern "libc.so.6" malloc(Long n): Long
class K {
    static Int V = 1
}
class C {
    Long p = 0L
    go() {
        p = malloc(8L)
        buffer.poke32(p, K.V)   // SEM025: Cannot resolve method 'poke32' on namespace 'buffer'
    }
}
```

Falha também com `var v = K.V` antes, e com `poke8`. Funciona com o literal (`poke32(p, 1)`) e
funciona a mesma chamada numa função de nível de arquivo (`main.kf` usa `Sys.POLLIN` assim). O
erro aponta uma linha abaixo da chamada. Achado escrevendo o `kofterm selftest` (0.7).
**Contorno:** literal com comentário (`buffer.poke32(pf + 4L, 1) // POLLIN`).
**No 0.9.0:** o exemplo compila e grava o valor certo no native e na JVM, com `poke32(p, K.V)`, com `var v = K.V` e
com a classe em outro arquivo. Não foi relatado e não precisa mais ser.

---

## 7. `substring` aborta no meio de um emoji (native, known-bugs 43)

```kof
main() {
    var s = "a😀b"            // length() == 4: o emoji são duas unidades UTF-16
    print(s.substring(0, 2))   // Runtime error: substring cannot split an astral code point
}
```

O alvo native guarda a String em UTF-8 mas conta em UTF-16; um corte que cai entre as duas metades
de um caractere acima de U+FFFF encerra o programa (código 1). No KofTerm isso fechava a 0.9.0
quando um emoji aparecia na linha, na pasta atual ou na saída de um comando. Também `cp as Char`
acima de U+FFFF dá uma String quebrada.
**Contorno:** comparar com `charAt(i) as Int` em vez de `substring(i, i + 1)`; antes de cortar,
recuar o fim se ele cair depois de uma metade alta (55296–56319); montar o caractere com
`"" + (hi as Char) + (lo as Char)`. Como `kof test` compila cada arquivo sozinho, cada módulo
testado tem sua cópia (`vtCut`, `ixCut`, `anonAt`…).

---

## 8. Alocador fica lento com muitos objetos pequenos vivos (native)

Medido em 28/12/2026 com o KOF 0.6.6 e o 0.9.0, com o mesmo resultado: aprender 1.000 comandos do
histórico (`Model.observe`, muitas Strings temporárias curtas) levava cerca de 5 s, e o custo por
comando crescia com o total já guardado. No código gerado, `kof_alloc` procura um bloco livre
percorrendo uma lista única desde o começo, e cada coleta marca todos os objetos vivos. Não foi
medido quanto cabe a cada parte.
**Contorno:** gerar menos Strings temporárias e fazer o trabalho em fatias, quando ninguém digita.
**Sugestão:** listas de blocos livres separadas por tamanho.

Reprodução pequena, na Kof4j#1257: criar 1.500 itens passa de 0,25 s para 1,7 s
conforme a memória viva cresce; na JVM fica em poucos milissegundos.

---

## 9. Juntar letras numa String é lento (native)

`s = s + "a"` 16 mil vezes leva cerca de 1 s no native e 14 ms na JVM, no 0.6.6 e no 0.9.0. Foi a
causa da lentidão ao colar linhas longas. **Contorno:** recortar com `substring` e inserir em blocos.

## 10. O 0.9.0 imprime `DBG1276 str-branch…` a cada `s == "x"` compilado

---

## 11. A memória do native cresce para sempre, 1 MB por limpeza (Kof4j#1265)

Um laço que só cria objetos e os abandona, medido em 28/12/2026 com o KOF 0.9.0:

| 12 milhões de voltas | Começo | Fim |
|---|---|---|
| `P(i, i)` | 7,5 MB | 42 MB |
| `"abc" + i + "def"` | 11,6 MB | 96 MB |

O mesmo laço (6 milhões de voltas) com `time.collect()` a cada 10 mil voltas não cresce nada: 5.456 KB do começo ao fim, sem
gastar mais tempo. **Causa**, lida em `RuntimeMemory.java`: quando nenhum bloco livre serve,
`kof_alloc` só limpa se a memória já cresceu 1 MiB desde a última limpeza (o ritmo da #781). Cada
limpeza custa 1 MiB novo, que nunca volta. O total cresce mais ou menos com a raiz quadrada do que
foi alocado: devagar, mas sem parar.
**Contorno:** `time.collect()` nas pausas do laço principal (`main.kf`). No KofTerm, a pior limpeza
levou 8 ms em uso comum e 19 ms com 2.000 comandos no histórico e janela larga.
**Sugestão:** contar o que foi alocado desde a última limpeza, e não só o crescimento da memória.
**Refeito em 29/12/2026:** 12 milhões de objetos levam o pico a 41,2 MB; com `time.collect()` a cada 10 mil, 12,7 MB.
**Cuidado com o contorno:** ele só serve enquanto o KofTerm não usar `spawn` (achado 14) e só no native (achado 15).
Depois do primeiro `spawn`, o KOF desliga a limpeza automática até o fim do programa. Isso está na documentação deles
(`memory-safety.md`, C-04): os mesmos 12 milhões de objetos chegaram a 741,6 MB.

---

## 12. `extern` que devolve `String` não libera o texto do C (comportamento a documentar)

O KOF copia o `char*` devolvido e não chama `free`. Isso está certo para `getenv`, mas com `strndup`
cada chamada deixa a cópia do C para trás: 12 milhões de chamadas passaram de 10 para 427 MB.
**Contorno:** `memmove(d, s, n): String`, que devolve o próprio `d`, e depois `free(d)` (`textAt` em
`00_libc.kf`): 1,6 milhão de cópias sem crescer.
A regra já aparece nos documentos internos do KOF (`ffi-abi-structs.md`, D6-5), mas não nas páginas que ensinam
`extern`. A JVM se comporta igual. Pedido de documentação na [Kof4j#1270](https://github.com/KofLang/Kof4j/issues/1270).

---

## 13. `indexOf`, `lastIndexOf` e `split` ficam quadráticos (native, Kof4j#1263)

Uma busca sem resultado em 65 mil letras leva cerca de 1,8 s; em 16 mil, 0,1 s. O `contains` leva menos de 1 ms, e a JVM
também. A rotina que converte posição em byte recomeça do início a cada posição. O `split` com separador de duas letras
usa a mesma busca (2,6 s em 65 mil letras). No KofTerm, o autoteste gastava 45 s em 300 mil linhas.
**Contorno:** `contains` antes do `indexOf` (`expect`, em `selftest.kf`).

## 14. `time.collect()` com `spawn` em andamento apaga dados em uso (native, Kof4j#1261)

A limpeza não olha a pilha das outras tarefas. A limpeza automática se desliga depois do primeiro `spawn`, mas a manual
não: uma lista de 300 itens da tarefa virou a lista de 3.000 itens do `main`, sem erro, em 10 de 10 execuções.
**No KofTerm:** não ocorre, porque o programa não usa `spawn`. Se um dia usar, o `time.collect()` do `main.kf` tem de sair.

## 15. `time.collect()` falha na JVM (Kof4j#1264)

Compila, mas ao executar dá `NoClassDefFoundError: kof/time/Time`. O KofTerm só roda no native e não é afetado.

## 16. `readFile` e `readLine` devolvem null sem o compilador avisar (Kof4j#1262)

A referência diz `String?`, mas usar o resultado sem verificar compila. Com null, o native termina com falha de
segmentação (139) e a JVM com `NullPointerException`. `File(...).readText()` é recusado corretamente (SEM049).
O KofTerm não usa essas funções.

## 17. UTF-8 inválido: `contains` e `indexOf` discordam, e `substring` lê além do fim (native, Kof4j#1267)

Com os bytes `a 342 b c`, `contains("bc")` é true e `indexOf("bc")` é -1. Com `x y 342`, a última letra sai com dois bytes
que não são do texto. Com `x y 360`, `substring` encerra o programa.
**Contorno:** `cleanUtf8`, em `storage.kf`, e o `if (at < 0)` do `expect`, em `selftest.kf`.

## 18. `contains` com `\u0000` responde errado (native, Kof4j#1269)

`"ab".contains("b\u0000")` é true no native e false na JVM: a comparação passa do fim do texto.

## 19. `kof test arquivo.kf` não enxerga as classes dos outros arquivos (regra do KOF, Kof4j#1268)

É proposital: cada arquivo é testado como um programa separado. A forma suportada é `package`, `import` e
`kof test --module-root src src/app/calc.kf`; no 0.9.0, `kof build` do mesmo projeto também funciona. Sem `package`, não há
saída: `import lib` dá PKG006 dizendo que esperava `lib.kf` na raiz, onde o arquivo está. A issue pede a correção da
mensagem e uma dica. **No KofTerm:** as cópias de `vtCut`, `ixCut` e outras podem acabar se o projeto passar a usar `package`.

## 20. Comando desconhecido termina com código 0 (Kof4j#1266)

O comando certo é `kof version`, que funciona. O defeito é que `kof --version`, ou qualquer comando inexistente, escreve
`unknown: ...` e termina com código 0, como se tivesse dado certo.

---

## Outras observações (não são bugs, mas valem para a documentação)

- `charAt(i)` devolve um caractere, não `String`: `s.charAt(0) == " "` é sempre falso, também na JVM. Usar
  `s.charAt(0) == ' '` ou `s.substring(i, i + 1)`.
- Um literal `"\\"` não produzia barra invertida. No 0.9.0 produz, no native e na JVM.
- `assert(cond, msg)` exige `msg` literal (`PARSE087`), como diz a referência deles.
- Não há constante no nível do arquivo (`val X = 1` fora de função é `PARSE007`); usar
  `static` numa classe.
- `Buffer(U8)` só era aceito dentro de `extern`. No 0.9.0 também é aceito como parâmetro de função comum.
- `kof test` compila um arquivo por vez; com `package` + `--module-root` os testes funcionam. O `kof build` do mesmo
  projeto falhava com `PKG004`; no 0.9.0 funciona (achado 19).
- `Map.get` devolve `V?`; o `KtIntMap` do projeto devolve 0 para chave ausente.
