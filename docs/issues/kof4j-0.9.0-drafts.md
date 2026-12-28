# Rascunhos de issues para KofLang/Kof4j, rodada do KOF 0.9.0

**Ainda não publicados.** Reproduções confirmadas em 28/12/2026 com o KOF 0.9.0 e o 0.6.6 na mesma
máquina. Antes de publicar, marcar a caixa do checklist só depois de reler o idioma citado.

Abertura comum, no começo da primeira issue:

> Obrigado pelas correções das issues #931, #932, #933 e #934. Conferimos as quatro no 0.9.0 e todas
> estão resolvidas. O KofTerm, um terminal feito em KOF native, compila com o 0.9.0 sem mudar uma
> linha e passa nas 27 checagens do teste dele. O `charAt` também melhorou muito: ler 32 mil letras
> caiu de 316 ms para menos de 1 ms. Seguem os pontos que ainda encontramos.

---

## Issue 1

**Título:** [native] Um literal de String dentro de um laço aumenta a memória a cada volta

### Summary

No alvo native, cada vez que um literal como `" "` é avaliado, a memória do processo cresce e não volta. O crescimento acompanha o número de voltas. Num programa que fica aberto por horas, como um terminal, isso aparece como consumo que só sobe.

Contorno usado: guardar o literal num campo e usar o campo no laço.

### Target

Native

### Kof version

0.9.0 (kof-0.9.0+2026.12.25-linux-x86_64). O 0.6.6 se comporta igual.

### Operating system

Kali Linux x86_64 (glibc 2.43)

### Minimal reproduction

```kof
main() {
    var l = listOf<String>()
    l.add("x")
    var i = 0
    while (i < 20000000) {
        l.set(0, " ")
        i = i + 1
    }
    println("fim")
}
```

### Command used

kof build . --target native --output out && ./out/Default/Main

### Expected behavior

Memória estável, já que só uma String fica viva na lista.

### Actual behavior

Pico de memória residente (`ru_maxrss`):

| Voltas | 0.6.6 | 0.9.0 |
|---|---|---|
| 2 milhões | 19 MB | 19 MB |
| 20 milhões | 122 MB | 132 MB |

Um programa mínimo fica em 12 MB.

### Kof intent and existing idiom

Usar um literal dentro de um laço, sem precisar pensar em alocação.

### Kof contract source

`docs/philosophy.md`, seção 5, "Memory is the Runtime's Responsibility": o programador não deveria precisar evitar vazamentos.

### Classification (D-KOF-FIRST Gate 4)

Real bug — valid Kof diverges from Kof's own contract

### Checklist

- [x] I searched existing issues and this is not a duplicate.
- [x] I reproduced this against the latest build.
- [x] The reproducer is valid Kof — I checked `docs/language-reference/` and `training/anti-patterns/fake-idioms.md`, and this is not syntax imported from another language (KOF-first, external-second).
- [x] I read `docs/philosophy.md` ("What Kof Is NOT"). This is a deviation from Kof's documented behavior — not a request to import another language/stack's syntax (Java/Kotlin idioms, HTML/CSS into `kof.ui`, framework layers); those are closed with a pointer to the docs, not fixed.

---

## Issue 2

**Título:** [native] Criar objetos fica mais lento conforme cresce a quantidade de objetos vivos

### Summary

No alvo native, criar a mesma quantidade de objetos pequenos demora cada vez mais conforme o programa guarda mais objetos. Na JVM o tempo fica estável. No KofTerm isso fazia a abertura levar segundos com um histórico grande.

Não medimos quanto do tempo é da busca por bloco livre e quanto é da coleta de memória.

### Target

Native

### Kof version

0.9.0 (kof-0.9.0+2026.12.25-linux-x86_64). O 0.6.6 se comporta igual.

### Operating system

Kali Linux x86_64 (glibc 2.43)

### Minimal reproduction

```kof
class Item {
    String a = ""
    String b = ""
    List<String> words = listOf<String>()
}

main() {
    var live = listOf<Item>()
    var round = 0
    while (round < 6) {
        var t = time.now()
        var i = 0
        while (i < 1500) {
            var it = Item()
            it.a = "comando " + i + " " + round
            it.b = it.a.trim() + "/pasta/arquivo-" + (i * 37 % 1000)
            var k = 0
            while (k < 8) {
                it.words.add("p" + (i * k) + it.a.substring(0, k))
                k = k + 1
            }
            live.add(it)
            i = i + 1
        }
        println("ja vivos " + (live.size - 1500) + ": mais 1500 itens em " + (time.now() - t) + " ms")
        round = round + 1
    }
}
```

### Command used

kof build . --target native --output out && ./out/Default/Main

### Expected behavior

Tempo parecido em cada rodada, como na JVM.

### Actual behavior

| Itens já vivos | Native 0.9.0 | JVM 0.9.0 |
|---|---|---|
| 0 | 256 ms | 12 ms |
| 1.500 | 637 ms | 5 ms |
| 3.000 | 881 ms | 3 ms |
| 4.500 | 1.061 ms | 3 ms |
| 6.000 | 1.656 ms | 5 ms |
| 7.500 | 1.665 ms | 4 ms |

### Kof intent and existing idiom

Guardar alguns milhares de objetos com listas de Strings.

### Kof contract source

`docs/philosophy.md`, seções 4 ("Same Code, Multiple Targets") e 5 ("Memory is the Runtime's Responsibility").

### Classification (D-KOF-FIRST Gate 4)

Target divergence — same valid Kof, different behavior across targets

### Checklist

- [x] I searched existing issues and this is not a duplicate.
- [x] I reproduced this against the latest build.
- [x] The reproducer is valid Kof — I checked `docs/language-reference/` and `training/anti-patterns/fake-idioms.md`, and this is not syntax imported from another language (KOF-first, external-second).
- [x] I read `docs/philosophy.md` ("What Kof Is NOT"). This is a deviation from Kof's documented behavior — not a request to import another language/stack's syntax (Java/Kotlin idioms, HTML/CSS into `kof.ui`, framework layers); those are closed with a pointer to the docs, not fixed.

---

## Issue 3

**Título:** [native] Juntar letras numa String (`s = s + "a"`) é cerca de 70 vezes mais lento que na JVM

### Summary

No alvo native, montar uma String letra por letra fica lento já com alguns milhares de letras. É o mesmo tipo de caso da #1237, que foi resolvida para o `charAt`.

Contorno usado: recortar trechos com `substring` em vez de juntar letra por letra.

### Target

Native

### Kof version

0.9.0 (kof-0.9.0+2026.12.25-linux-x86_64). O 0.6.6 se comporta igual.

### Operating system

Kali Linux x86_64 (glibc 2.43)

### Minimal reproduction

```kof
grow(Int size) {
    var s = ""
    var t = time.now()
    var i = 0
    while (i < size) {
        s = s + "a"
        i = i + 1
    }
    println(size + " vezes: " + (time.now() - t) + " ms")
}

main() {
    grow(4000)
    grow(8000)
    grow(16000)
}
```

### Command used

kof build . --target native --output out && ./out/Default/Main

### Expected behavior

Tempo próximo do da JVM.

### Actual behavior

| Vezes | Native 0.9.0 | JVM 0.9.0 |
|---|---|---|
| 4.000 | 55 ms | 3 ms |
| 8.000 | 262 ms | 10 ms |
| 16.000 | 1.017 ms | 14 ms |

### Kof intent and existing idiom

Montar um texto aos poucos com `+`.

### Kof contract source

`training/anti-patterns/fake-idioms.md`, linha do `StringBuilder`: usar `+` / `+=`, "concat is already efficient". Também `docs/philosophy.md`, seção 4, "Same Code, Multiple Targets".

### Classification (D-KOF-FIRST Gate 4)

Target divergence — same valid Kof, different behavior across targets

### Checklist

- [x] I searched existing issues and this is not a duplicate.
- [x] I reproduced this against the latest build.
- [x] The reproducer is valid Kof — I checked `docs/language-reference/` and `training/anti-patterns/fake-idioms.md`, and this is not syntax imported from another language (KOF-first, external-second).
- [x] I read `docs/philosophy.md` ("What Kof Is NOT"). This is a deviation from Kof's documented behavior — not a request to import another language/stack's syntax (Java/Kotlin idioms, HTML/CSS into `kof.ui`, framework layers); those are closed with a pointer to the docs, not fixed.

---

## Issue 4

**Título:** O compilador 0.9.0 imprime uma linha de depuração `DBG1276` ao comparar uma String com `==`

### Summary

Cada comparação de uma String com um literal imprime uma linha `DBG1276 str-branch ...` durante o `kof build`. O programa gerado funciona. Num projeto real (o KofTerm) saem 476 linhas, que escondem avisos de verdade.

### Target

Unknown / all

### Kof version

0.9.0 (kof-0.9.0+2026.12.25-linux-x86_64). Não acontece no 0.6.6.

### Operating system

Kali Linux x86_64 (glibc 2.43)

### Minimal reproduction

```kof
main() {
    var s = "x"
    if (s == "x") {
        println("igual")
    }
}
```

### Command used

kof build . --target native --output out

### Expected behavior

Nenhuma linha de depuração na saída.

### Actual behavior

```
DBG1276 str-branch acc=ClassType[packageName=java.lang, name=String, typeArguments=[]] right=ClassType[packageName=java.lang, name=String, typeArguments=[]]
```

Acontece igual com `--target jvm`.

### Kof intent and existing idiom

Comparar Strings com `==`.

### Kof contract source

Saída do `kof build`, que deveria trazer só diagnósticos do programa.

### Classification (D-KOF-FIRST Gate 4)

Real bug — valid Kof diverges from Kof's own contract

### Checklist

- [x] I searched existing issues and this is not a duplicate.
- [x] I reproduced this against the latest build.
- [x] The reproducer is valid Kof — I checked `docs/language-reference/` and `training/anti-patterns/fake-idioms.md`, and this is not syntax imported from another language (KOF-first, external-second).
- [x] I read `docs/philosophy.md` ("What Kof Is NOT"). This is a deviation from Kof's documented behavior — not a request to import another language/stack's syntax (Java/Kotlin idioms, HTML/CSS into `kof.ui`, framework layers); those are closed with a pointer to the docs, not fixed.
