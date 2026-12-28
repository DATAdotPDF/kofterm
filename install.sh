#!/usr/bin/env bash
# KofTerm — instalador (bootstrap).
#
# Este é o único arquivo em Bash do projeto: ele só garante que o KOF existe, compila o KofTerm
# e chama `kofterm install`, que faz o resto em KOF (copia o programa, o índice e o corpus para
# ~/.local/share/kofterm e cria o comando ~/.local/bin/kofterm).
#
# Uso:  ./install.sh          (pergunta antes de baixar o KOF, se ele faltar)
#       ./install.sh --yes    (não pergunta)
set -euo pipefail

KOF_VERSION="0.9.0"
KOF_BUILD="${KOF_VERSION}%2B2026.12.25" # %2B é o "+" do nome da release
# SHA-256 da release oficial kof-0.9.0+2026.12.25-linux-x86_64.tar.gz (github.com/KofLang/Kof4j),
# fixado aqui para não depender só do arquivo de somas baixado do mesmo lugar.
KOF_SHA256="5fef0580377729f5367f890002a898a046b2c4576572f2f28051229d351010ec"
KOF_URL="https://github.com/KofLang/Kof4j/releases/download/kof-${KOF_BUILD}-linux-x86_64/kof-${KOF_BUILD}-linux-x86_64.tar.gz"

cd "$(dirname "$0")"

if [ "$(uname -s)-$(uname -m)" != "Linux-x86_64" ]; then
  echo "O KofTerm precisa de Linux x86_64 (este sistema: $(uname -s) $(uname -m))." >&2
  exit 1
fi

# O KOF gera o programa com o montador (as), o ligador (ld) e a libc de desenvolvimento. Conferido
# antes do download: numa instalação nova de Ubuntu, Debian ou Fedora eles podem faltar.
if ! command -v as >/dev/null || ! command -v ld >/dev/null || ! ld -shared -o /dev/null -lc 2>/dev/null; then
  echo "Faltam programas do sistema para compilar o KofTerm. Instale e rode ./install.sh de novo:" >&2
  if command -v apt-get >/dev/null; then
    echo "  sudo apt install binutils libc6-dev" >&2
  elif command -v dnf >/dev/null; then
    echo "  sudo dnf install binutils glibc-devel" >&2
  elif command -v pacman >/dev/null; then
    echo "  sudo pacman -S --needed binutils glibc" >&2
  else
    echo "  binutils e o pacote de desenvolvimento da libc" >&2
  fi
  exit 1
fi

KOF="$(command -v kof || true)"
if [ -z "$KOF" ] && [ -x "$HOME/.local/share/kof/bin/kof" ]; then
  KOF="$HOME/.local/share/kof/bin/kof"
fi

# No KOF 0.8.1 os programas compilam, mas às vezes fecham ao abrir (KofLang/Kof4j#1220).
if [ -n "$KOF" ] && [ "$("$KOF" version 2>/dev/null | head -1)" = "kof 0.8.1" ]; then
  echo "O KOF instalado é o 0.8.1, e com ele o KofTerm fecha sozinho ao abrir." >&2
  echo "Atualize o KOF para o ${KOF_VERSION} e rode ./install.sh de novo:" >&2
  echo "  ${KOF_URL}" >&2
  exit 1
fi

if [ -z "$KOF" ]; then
  echo "O KOF ${KOF_VERSION} não foi encontrado."
  echo "Vou baixar a release oficial (cerca de 395 MB, inclui o próprio Java) de:"
  echo "  ${KOF_URL}"
  echo "e conferir o SHA-256 antes de instalar em ~/.local/share/kof."
  if [ "${1:-}" != "--yes" ]; then
    read -r -p "Continuar? [s/N] " answer
    case "$answer" in s|S|sim|y|Y) ;; *) echo "Cancelado."; exit 1 ;; esac
  fi
  tmp="$(mktemp -d)"
  trap 'rm -rf "$tmp"' EXIT
  curl -fL --progress-bar -o "$tmp/kof.tar.gz" "$KOF_URL"
  echo "${KOF_SHA256}  $tmp/kof.tar.gz" | sha256sum -c -
  mkdir -p "$HOME/.local/share" "$HOME/.local/bin"
  tar -xzf "$tmp/kof.tar.gz" -C "$HOME/.local/share"
  rm -rf "$HOME/.local/share/kof"
  mv "$HOME/.local/share/kof-${KOF_VERSION}-linux-x86_64" "$HOME/.local/share/kof"
  ln -sf "$HOME/.local/share/kof/bin/kof" "$HOME/.local/bin/kof"
  KOF="$HOME/.local/share/kof/bin/kof"
fi

echo "Compilando o KofTerm com $("$KOF" info 2>/dev/null | head -1 || echo kof)..."
"$KOF" build src --target native --output build/kofterm > build.log 2>&1 || { cat build.log >&2; exit 1; }
rm -f build.log
./build/kofterm/Default/Main install
