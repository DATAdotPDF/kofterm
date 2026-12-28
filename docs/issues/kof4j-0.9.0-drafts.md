# Issues do KOF 0.9.0 no KofLang/Kof4j

Publicadas em 28/12/2026 com o texto abaixo.

---

## [Kof4j#1256](https://github.com/KofLang/Kof4j/issues/1256) [native] Literal de String dentro de um laço aumenta a memória a cada volta

Olá, Mel. Muito obrigado pelo seu trabalho como mantenedora do repositório oficial do KOF e pelas correções das issues #931, #932, #933 e #934. Conferi as quatro no 0.9.0 e todas estão resolvidas.

O KofTerm, um terminal escrito em KOF native, compila com o 0.9.0 sem mudar o código e passa nas 27 checagens do teste dele. O `charAt` também melhorou muito. Ler 32 mil letras caiu de 316 ms para menos de 1 ms. Durante essa conferência encontrei alguns pontos que relato em issues separadas, e este é o primeiro.

### Summary

No alvo native, avaliar um literal como `" "` dentro de um laço faz a memória do processo crescer e ela não volta. O crescimento acompanha o número de voltas. Em um programa que fica aberto por horas, como um terminal, o consumo só sobe.

O contorno que uso é guardar o literal em um campo e usar o campo no laço.

### Target

Native

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`. O 0.6.6 se comporta da mesma forma.

### Operating system

Kali Linux x86_64 com glibc 2.43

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

`kof build . --target native --output out` e depois `./out/Default/Main`

### Expected behavior

Memória estável, porque só uma String fica viva na lista.

### Actual behavior

Pico de memória residente medido com `ru_maxrss`.

| Voltas | 0.6.6 | 0.9.0 |
|---|---|---|
| 2 milhões | 19 MB | 19 MB |
| 20 milhões | 122 MB | 132 MB |

Os programas pequenos que medi na mesma máquina ficam em 12 MB.

### Kof intent and existing idiom

Usar um literal dentro de um laço sem precisar pensar em alocação.

### Kof contract source

`docs/philosophy.md`, seção 5, diz que o programador não deveria precisar evitar vazamentos de memória. `docs/language-reference/semantics.md` descreve o coletor do alvo native.

### Classification (D-KOF-FIRST Gate 4)

Real bug

### Checklist

- [x] Pesquisei as issues existentes e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo é Kof válido, conferido em `docs/language-reference/` e em `training/anti-patterns/fake-idioms.md`.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

Tenho muito orgulho de estar ajudando o KOF e espero que este report ajude. Fico à disposição para testar qualquer correção.

---

## [Kof4j#1257](https://github.com/KofLang/Kof4j/issues/1257) [native] Criar objetos fica mais lento conforme cresce a quantidade de objetos vivos

Olá, Mel. Obrigado mais uma vez por manter o repositório oficial do KOF. Este é o segundo ponto que encontrei ao conferir o KofTerm no 0.9.0.

### Summary

No alvo native, criar a mesma quantidade de objetos pequenos demora cada vez mais conforme o programa guarda mais objetos. Na JVM o tempo fica estável. No KofTerm, um histórico grande de comandos fazia a abertura levar vários segundos, e o contorno foi dividir o trabalho em partes menores.

Não medi quanto do tempo é gasto na busca por bloco livre e quanto é gasto na coleta de memória.

### Target

Native

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`. O 0.6.6 se comporta da mesma forma.

### Operating system

Kali Linux x86_64 com glibc 2.43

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
        println("vivos " + (live.size - 1500) + " tempo " + (time.now() - t) + " ms")
        round = round + 1
    }
}
```

### Command used

`kof build . --target native --output out` e depois `./out/Default/Main`

### Expected behavior

Tempo parecido em cada rodada, como acontece na JVM.

### Actual behavior

Tempo para criar mais 1.500 itens em cada rodada.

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

`docs/philosophy.md`, seção 4 sobre o mesmo código em vários alvos e seção 5 sobre a memória ser responsabilidade do runtime.

### Classification (D-KOF-FIRST Gate 4)

Target divergence

### Checklist

- [x] Pesquisei as issues existentes e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo é Kof válido, conferido em `docs/language-reference/` e em `training/anti-patterns/fake-idioms.md`.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

Tenho muito orgulho de estar ajudando o KOF e espero que este report ajude. Fico à disposição para testar qualquer correção.

---

## [Kof4j#1258](https://github.com/KofLang/Kof4j/issues/1258) [native] Concatenar letras em uma String com + é cerca de 70 vezes mais lento que na JVM

Olá, Mel. Obrigado pelo cuidado com o KOF. Este é o terceiro ponto que encontrei ao conferir o KofTerm no 0.9.0.

### Summary

No alvo native, montar uma String letra por letra fica lento já com alguns milhares de letras. O tema é próximo da #1237, que tratou do `charAt`. No KofTerm isso contribuía para travar a tela por alguns segundos quando uma linha muito longa era colada.

O contorno que uso é recortar trechos com `substring` e inserir o texto em blocos.

### Target

Native

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`. O 0.6.6 se comporta da mesma forma.

### Operating system

Kali Linux x86_64 com glibc 2.43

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
    println(size + " vezes em " + (time.now() - t) + " ms")
}

main() {
    grow(4000)
    grow(8000)
    grow(16000)
}
```

### Command used

`kof build . --target native --output out` e depois `./out/Default/Main`

### Expected behavior

Tempo próximo do que acontece na JVM.

### Actual behavior

| Vezes | Native 0.9.0 | JVM 0.9.0 |
|---|---|---|
| 4.000 | 55 ms | 3 ms |
| 8.000 | 262 ms | 10 ms |
| 16.000 | 1.017 ms | 14 ms |

### Kof intent and existing idiom

Montar um texto aos poucos com `+`, que é o idioma recomendado no lugar de `StringBuilder`.

### Kof contract source

`training/anti-patterns/fake-idioms.md`, na linha do `StringBuilder`, recomenda `+` e `+=` e informa que a concatenação já é eficiente.

### Classification (D-KOF-FIRST Gate 4)

Target divergence

### Checklist

- [x] Pesquisei as issues existentes e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo é Kof válido, conferido em `docs/language-reference/` e em `training/anti-patterns/fake-idioms.md`.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

Tenho muito orgulho de estar ajudando o KOF e espero que este report ajude. Fico à disposição para testar qualquer correção.

---

## [Kof4j#1259](https://github.com/KofLang/Kof4j/issues/1259) O compilador 0.9.0 imprime uma linha de depuração DBG1276 ao comparar uma String com ==

Olá, Mel. Obrigado novamente pela dedicação ao KOF. Este é o quarto e último ponto que encontrei ao conferir o KofTerm no 0.9.0, e é o mais simples deles.

### Summary

Comparar uma String com um literal usando `==` faz o `kof build` imprimir uma linha que começa com `DBG1276 str-branch`. O programa gerado funciona normalmente. No KofTerm são 476 linhas em uma única compilação, o que pode esconder avisos importantes.

### Target

JVM e Native. Os outros alvos não foram testados.

### Kof version

0.9.0, pacote `kof-0.9.0+2026.12.25-linux-x86_64`.

### Operating system

Kali Linux x86_64 com glibc 2.43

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

`kof build . --target native --output out`

### Expected behavior

Nenhuma linha de depuração na saída da compilação.

### Actual behavior

```
DBG1276 str-branch acc=ClassType[packageName=java.lang, name=String, typeArguments=[]] right=ClassType[packageName=java.lang, name=String, typeArguments=[]]
```

O mesmo acontece com `--target jvm`.

### Kof intent and existing idiom

Comparar o conteúdo de duas Strings com `==`.

### Kof contract source

`docs/language-reference/semantics.md` define que `==` compara o conteúdo de Strings. A mensagem parece uma sobra de depuração do próprio compilador.

### Classification (D-KOF-FIRST Gate 4)

Real bug

### Checklist

- [x] Pesquisei as issues existentes e não encontrei duplicata.
- [x] Reproduzi no build mais recente publicado, o 0.9.0 de 25/12/2026.
- [x] O exemplo é Kof válido, conferido em `docs/language-reference/` e em `training/anti-patterns/fake-idioms.md`.
- [x] Li `docs/philosophy.md`. O relato trata do comportamento do próprio Kof e não pede sintaxe de outra linguagem.

Tenho muito orgulho de estar ajudando o KOF e espero que este report ajude. Fico à disposição para testar qualquer correção.
