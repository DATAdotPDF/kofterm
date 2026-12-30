# Changelog

All notable changes to KofTerm are documented here. Dates are in DD/MM/YYYY.

## [0.9.5] - 29/12/2026

Please update from 0.9.4: pasted text could still run without your Enter, or after Ctrl+C, when a program in the background changed the keyboard settings.

### Security
- When a program in the background had just turned off what you type on screen, the first of several pasted lines ran at once, without Enter. The lines now wait, and come back at the prompt when you press a key such as Enter. The same goes for text that is still arriving at that moment
- When a program took the keyboard while pasted text was waiting, pressing Ctrl+C and then typing another command could run that text. Ctrl+C now throws it away
- When pasted lines come back at the prompt, an Enter pressed before you could see them no longer runs them. For one second, Enter only shows a notice

### Fixed
- `kofterm selftest` no longer leaves a folder in `/tmp`

### Changed
- `kofterm selftest` has 50 checks

### Known issues
- If a program in the background turns off what you type on screen and you press another key before you paste several lines, they can still run without Enter. This is rare
- Updating removes saved lines that look like passwords, but not a password saved alone on its line: KofTerm cannot tell it from a command. If you typed passwords in 0.9.3 or earlier, look in `~/.local/share/kofterm/history` and `~/.local/share/kofterm/events`
- Bash keeps its own history in `~/.bash_history`, and KofTerm does not filter it
- Memory still grows a little with each new command KofTerm learns. In the two-hour stress test done for 0.9.4, with about 20,000 commands, it went from 22 MB to 97 MB, and the answers got slower. Closing and opening KofTerm frees most of it

## [0.9.4] - 29/12/2026

Please update from 0.9.3: a password typed as the answer to a command could be saved in the KofTerm history, when that command was typed before the prompt came back. This is fixed. Pasted text also no longer runs by itself, the grey suggestion stays fast after thousands of commands, and long sessions use much less memory.

### Security
- TAB now escapes special characters in file names, as Bash does. Before, a file called `x;reboot` or `x$(reboot)` would run part of its own name when you pressed Enter. Names with line breaks or control characters are left out
- Text pasted at the prompt no longer runs by itself. Several pasted lines wait on the command line, shown with `↵`, until you press Enter. Then they run one at a time, so a password asked by one of them goes to that program and never to the history. A pasted TAB no longer accepts the grey suggestion. This needs a terminal that marks pasted text (almost all do)
- When you typed a command that asks for a password while another command was still running, the password could reach the screen and the history. A line typed while the screen was hiding keys, and that the program did not read, is now thrown away. As in Bash, this does not cover a program that reads key by key, such as `read -s -n 4`
- A command typed just before the prompt came back could still leak the answer you gave it, such as a password. KofTerm took the answer as a new command and saved it in the history. It now waits for Bash to finish that command. This covers hidden answers (`read -s`, `sudo`) and visible ones
- More commands with a password in them stay out of the history and of contributions: `sudo mysql -pPASSWORD`, `curl -uname:password`, `curl --user=name:password` and `7z -pPASSWORD`, also after `&&`, `|`, `ssh`, `docker exec`, `docker run` or `find -exec`, or with a TAB between words. Other programs and other ways to write a password can still be saved: start the line with a space to be sure

### Fixed
- What you type while a command runs, without pressing Enter, now appears on the next command line. Before, it stayed hidden and joined the next command
- A corrupted or crafted file shown on screen could close KofTerm (17 bytes were enough) or freeze it, with a huge number in a screen sequence, oversized colors or thousands of accents on one letter
- Suggestions, history and the side column stopped working when `~/.bashrc` used `set -u`, or left `PROMPT_COMMAND` ending in a space, `&`, a line break or a comment, or when the home folder had an apostrophe
- Cleaning the saved history when KofTerm opens no longer risks losing it if the program is stopped halfway or the disk is full
- `kofterm install` with a full disk replaced the working program with a broken one and reported success. The old one now stays, and the error is reported
- `kofterm uninstall --help` uninstalled KofTerm. Anything other than `--purge` now shows how to use it
- `kofterm check` approved files it could not read
- `kofterm lang` and `kofterm contribute` report when they could not save
- `kofterm update` quotes the folder when it has spaces
- Text typed right after Ctrl+L is no longer lost
- A prompt that shows the exit code through `PROMPT_COMMAND` now sees the real one, instead of always 0
- Arrow keys and the other editing keys work while you continue a command on the next line (after `>`)
- TAB no longer types a notice into the command line
- With a slow `PROMPT_COMMAND`, a key typed before the prompt appeared could join the next pasted line and run with it
- If the computer stopped for more than 2 seconds just as a program was closing, as a virtual machine sometimes does, the command you had typed failed
- After `set` or `declare -f`, the next command failed with `command not found`, because of a stray character
- When a program took the keyboard while the F1 screen was open, its output did not appear
- A corrupted history file no longer stops KofTerm from opening
- The cursor no longer stops between a letter and its combining accent
- An arrow key that arrives in two pieces, as over a slow SSH link, no longer types `[D`
- KofTerm closed at once when the terminal did not say its size, as some tools that open a terminal do. It now starts with 24 lines by 80 columns
- The F1 screen used a little more memory with each key you pressed
- KofTerm got slower with each new command. After thousands of commands in one window, each key could take up to half a second, and text could arrive late. The grey suggestion now takes a few milliseconds even after 5,000 different commands
- KofTerm took longer to open the more commands you had in the history: more than 7 seconds with 3,000. It now takes about half a second, and about a third of a second with an empty history. Lines that look like passwords or keys are still removed
- Memory grows much less in a long session. KofTerm now cleans up during pauses, before KOF asks the system for more
- Listing files while you type no longer leaves a copy of each name in memory
- `kofterm update` tells you to delete an old `SHA256SUMS` first. With an old one in the folder, the new package could be installed without being checked
- The F1 index no longer falls behind when many keys arrive at once. It drew the whole screen for each key, and the stress test waited more than 8 seconds for an answer
- In the F1 list, moving down, opening a command, going back with Esc and pressing Enter again no longer causes an error
- Going back from the F1 details with Esc and pressing Enter opens the same command again (`su` used to become `sudo`)
- Page Down in the F1 details no longer causes an error in a window with only two lines

### Changed
- `kofterm selftest` has 46 checks
- `kofterm stress` fails if memory grows more than expected in the second half of the run (from 16 rounds, about 6 minutes), if a simple command gets slow by the end, or if the grey suggestion is slow with 5,000 learned commands

### Known issues
- Updating removes saved lines that look like passwords, but not a password saved alone on its line: KofTerm cannot tell it from a command. If you typed passwords in 0.9.3 or earlier, look in `~/.local/share/kofterm/history` and `~/.local/share/kofterm/events`
- Bash keeps its own history in `~/.bash_history`, and KofTerm does not filter it
- Memory still grows a little with each new command KofTerm learns. In a two-hour stress test with about 20,000 commands, it went from 22 MB to 97 MB, and the answers got slower. Closing and opening KofTerm frees most of it

## [0.9.3] - 28/12/2026

One important fix for people who export `HISTFILE` and run `kofterm selftest`, and four problems found by a new stress test and by two reviewers.

### Added
- `kofterm stress [minutes]`, a stress test in a temporary folder. It mixes commands, random keys, resizing, long lines and a second window, and measures memory. With the same draw number, the keys repeat

### Fixed
- `kofterm selftest` no longer touches your Bash history when you export `HISTFILE`. Up to 0.9.2 it could add its own commands there and shorten the file
- Text that arrives together with Ctrl+C at the prompt no longer loses its first letter (plain Bash loses it too)
- Esc followed at once by Ctrl+C is read as two keys
- Changing the window size many times no longer makes memory grow: the lines are reused. In the stress test it went from about 8 MB per round to almost nothing
- The selftest could report a mouse wheel failure that did not exist, because it kept less output than one full redraw

### Changed
- KofTerm is now built and tested with KOF 0.9.0 (a pre-release), instead of 0.6.6, and so is the downloadable package
- `./install.sh` stops when the installed KOF is 0.8.1, because programs built with it sometimes close when opening ([Kof4j#1220](https://github.com/KofLang/Kof4j/issues/1220))
- `kofterm selftest` has 30 checks

### Known issues
- Memory still grows slowly in a very long session. Closing and opening KofTerm frees it

## [0.9.2] - 28/12/2026

Twelve problems fixed after a long stress test, now also tested on six Linux systems.

### Fixed
- With oh-my-bash (or any `~/.bashrc` that calls `bind`), KofTerm opened with several `bind: warning: line editing not enabled` lines. `bind` now does nothing while `~/.bashrc` loads and works as usual afterwards. Reported by Cesar Brod ([#9](https://github.com/DATAdotPDF/kofterm/issues/9))
- KofTerm closed (`array index out of bounds`) when the typed or pasted line was taller than the window, about 1,900 characters in 80×24. The line now scrolls inside the window and follows the cursor
- A line longer than 4,094 bytes ran cut in half, without warning, because Linux terminals drop the rest. KofTerm now refuses to run it, says why, and keeps the line
- Opening got slow as the history grew: 5.6 s and 163 MB with 2,000 commands, now 0.4 s and 14 MB. The window opens first, and the last 1,000 commands are learned a few at a time while nobody is typing. Ctrl+R still searches the whole history
- Inside tmux or screen, the text turned into line-drawing characters after closing programs such as `nano`. The two character tables are now kept apart, and every new prompt goes back to normal letters
- `? quero o htop` found no recipe, and `? que arquivo é X` suggested searching for the file instead of showing its type
- Long links in the index were cut and pointed to a page that does not exist. They now continue on the next line
- Text typed at the very moment a full-screen program such as vim closed stayed hidden and was joined to the next command. It now goes back to the command line, as in plain Bash
- With two KofTerm windows open, a `sudo -i`, `sudo -s` or `bash` started in the older one had no suggestions and no index column, and text typed while a program closed could be lost. Each window now has its own setup file, removed when it closes
- Pasting a very long line froze the screen for seconds. In the same test, 7,000 letters went from 2.3 s to 0.24 s of processor time; inside tmux with the index column open they take about 1.5 s
- A text with only spaces could close KofTerm by chance, because `trim()` in KOF 0.6.6 reads an unset register in that case. KofTerm now checks for it first. It was not seen in use, only in a small test program
- `./install.sh` failed with a linker error on a fresh Ubuntu, Debian or Fedora, after downloading KOF. It now checks the build tools first and says which packages to install

### Added
- `kofterm selftest` has 28 checks: two windows open, `bind` in `~/.bashrc`, an interrupted line drawing, text typed while a program closes, a line taller than the window, and a line over the Linux limit
- CI installs KofTerm and runs the selftest on Ubuntu 22.04 and 24.04, Debian 12 and 13, Fedora and Arch

### Known issues
- Memory grows slowly in a long session: about 55 MB after some 1,600 commands. Closing and opening KofTerm frees it

## [0.9.1] - 23/10/2026

Emoji no longer close KofTerm, and a narrow window says why the column is gone.

### Fixed
- KofTerm 0.9.0 closed with `substring cannot split an astral code point` when an emoji above U+FFFF (😀, 👍🏽) was typed, was in the name of the current folder, or was in the output of a command that failed. Every cut of a text now steps over the two halves of such a character together

### Added
- Emoji and wide characters take the right number of columns: the widths come from glibc's `wcwidth` (131 wide ranges, 375 zero-width ranges), so 😀 and Chinese, Japanese and Korean characters take two columns, and combining accents and skin tones join the character before them. The typed line, the cursor, the column and the TAB list stay aligned
- The arrows, Backspace, Delete and Ctrl+W move over and delete an emoji whole
- A narrow window says why the column is gone: "Narrow window (N columns): the index column comes back at 69 or more. Widen the window or make the font smaller (Ctrl -)". F2 in a narrow window shows the same notice instead of a beep
- A window smaller than 20×5 shows "KofTerm: window too small" with the size, instead of a broken screen; it comes back when the window grows
- `kofterm selftest` has 22 checks: an emoji in the typed line, in a folder name and in the output of a failed command

## [0.9.0] - 23/10/2026

KofTerm in English: the index, the screens and the `?` recipes. Portuguese stays the default.

### Added
- `kofterm lang en` switches KofTerm to English from the next window: the 150 index entries (`index/en.txt`, a full translation of `index/pt_BR.txt`), the column, the danger and caution reasons, the F1 tab, the welcome line and the key list. `kofterm lang pt` goes back, and `kofterm lang` shows the current one. The choice is saved in `~/.local/share/kofterm/lang` (removed by `uninstall --purge`)
- The `?` recipes in English (`recipes/en.txt`): the same 142 recipes and commands as in Portuguese, asked in English (`? install htop`, `? what is my ip`, `? who is using port 80`). The matcher has English filler words (`the`, `to`, `my`, `called`…) and synonyms (`find`, `locate` and `look` mean search; `show` and `view` mean see; `directory` means folder; `admin` means root). If `recipes/en.txt` is missing, the Portuguese recipes are used
- `kofterm doctor` shows which index file is in use

### Fixed
- The welcome line breaks between items, never in the middle of a word (it used to show "mous / e")
- F1 tab: the name column grows to the longest name in the list (`/etc/resolv.conf` was cut to `/etc/resolv.`), and a description longer than the screen ends in `…` instead of stopping mid-word at the edge. In a command's page, a long option name (`--remove-home`) goes on its own line, like in the column
- The column never draws past its border. In a narrow window, long lines of the key list used to spill into the next line of the Bash area ("a", "desliga)", "luna" left behind on the left); now every column line is cut to the column, the key list and the `?` examples wrap at spaces, and a header that does not fit drops its last items whole ("Índice · F2 fecha") instead of stopping mid-word

## [0.8.0] - 23/10/2026

Finding things: the history, the files of a folder and the output that already scrolled away.

### Added
- **Ctrl+R** searches the history. What is already typed becomes the search; the column lists every earlier command containing it (ignoring case, newest first, no repeats), **↑/↓** or Ctrl+R again picks, and Enter, TAB or → put the command on the line **without running it**. Esc, Ctrl+G or Ctrl+C give back the line as it was. Dangerous commands show in red. Without the column, the grey text shows the chosen one and `[3/12]`
- **TAB with no grey suggestion** and a name that could be several files opens a list: in the column (folders in blue, ending in `/`), or below the line in a narrow window, like Bash. TAB or ↓ goes to the next, ↑ to the previous, Enter or → put it on the line, Esc closes; any other key closes the list and works as usual
- **Old output:** KofTerm keeps the last 2,000 lines that scrolled off the screen (programs like vim, htop and less, on the alternate screen, are left out). At the prompt, the **mouse wheel** scrolls 3 lines and **Shift+PgUp/PgDn** half a screen; a bar at the top says how far up you are, and any key returns to the end
- The mouse belongs to KofTerm only at the prompt: when a command runs, it goes back to the terminal (vim and htop still ask for it themselves). While the wheel is on, select text with **Shift+drag**. **F3** turns the wheel off and on, and the choice is remembered (`~/.local/share/kofterm/mouse`)
- `kofterm selftest` checks 21 things: the wheel scrolls old output, and the mouse is released when a program runs
- The welcome line and the column's key list mention Ctrl+R and the wheel

## [0.7.2] - 23/10/2026

Two small helps that came from Pedro's test of 0.7.1.

### Added
- Caps Lock: after "command not found", if the same name in lowercase is a known command (`EXIT`, `LS -la`, `Pwd`, `sudo CAT ...`), the grey suggestion is the lowercase command with the rest of the line unchanged, and the column explains that Linux treats uppercase and lowercase as different names
- Each KofTerm window remembers its version (in the `KOFTERM` variable). Inside a window older than the installed program, `kofterm version` and the "KofTerm is already open" message say so and ask you to type `exit` and open `kofterm` again; before, `kofterm version` showed the installed version and hid that the window was still the old one

## [0.7.1] - 23/10/2026

Networking recipes for labs, `kofterm update`, and a safer test web server, from Pedro's test of 0.7.0.

### Added
- `kofterm update` shows how to update this installation: `cd <your clone> && git pull && ./install.sh` when it was installed from source, or the release steps when it came from the ready-made package. It downloads and runs nothing (KofTerm stays offline); `kofterm install` now notes where it came from in `~/.local/share/kofterm/origem`, and installs made before that are recognized when the clone is in `~/kofterm`
- A test web server is judged by the folder it serves: `python3 -m http.server` or `php -S` serving your home folder, `~/.ssh`, `/` or a system folder shows Caution ("shares your whole home folder with the network, including ~/.ssh"), and DANGER when done as root. Serving only on `127.0.0.1`/`localhost` (`--bind`) or a project folder (`--directory`) shows nothing. Found by Pedro's test: the recipe served the home folder
- The web server recipe now serves only the folder you name (`--directory {pasta}`), and a new recipe serves only to this machine (`--bind 127.0.0.1`); `python3` index entry explains both options
- README section "Update", including closing and reopening KofTerm windows that were already open (they keep the old version until reopened)

### Fixed
- Test script step N.5 counted its own `grep` line in the history; it now uses `grep -cx` and asks for a KofTerm opened after the update
- 17 networking recipes for labs and Cisco studies: route to an IP (`ip route get`), add or remove an IP on an interface, renew the IP through DHCP (`nmcli`), restart the network, nearby Wi-Fi networks, IPv6 addresses, interface statistics, subnet calculation (`ipcalc`), MX, NS and TXT records, asking a specific DNS server (`dig @server`), testing a UDP port, listening on a port (`nc -lvnp`), a quick web server (`python3 -m http.server`) and OS detection (`nmap -O`, lab only). "pingar {site}" and "fazer ping em {site}" now reach the ping recipe
- Index entries `ipcalc` (with its package, so KofTerm says how to install it when missing) and `python3` (150 entries, 141 recipes)
- Versioning policy and the road to 1.0 in CONTRIBUTING (section "Versões") and the README

## [0.7.0] - 23/10/2026

Security, reliability and tests first, following Mariana's review.

### Security
- Secrets stay out of the history: a line that looks like a password, token or key (`mysql -pPASSWORD`, `export GITHUB_TOKEN=...`, `curl -u user:pass`, `https://user:pass@host`, `sshpass`, long key-like strings) still runs, but is not written to `history` or `events` and does not teach the model. A line starting with a space is also kept out, the same convention as Bash's `HISTCONTROL=ignorespace`
- On start, secrets that older versions already wrote to `history` and `events` are removed and the files are rewritten (still 0600)
- The secret detector now also catches a user and password inside a URL, for contributions too; local history keeps ordinary `export PATH=...` lines, while contributions still drop every `export`

- Dangerous commands are judged by context, not by a fixed list: every command on the line counts (`;`, `&&`, `||`, `|`, `&`), `sudo`/`doas` (including `sudo -u root`) and being root raise the risk, and the current folder matters (`rm -rf *` in your home is DANGER, inside a project it is not; `cd / && rm -rf *` is caught). Targets written differently are recognized (`/etc/`, `/home/*`, `$HOME`)
- Two levels with the reason shown in the column: DANGER (red, never suggested: wiping the system, home or a system folder, overwriting `/etc/passwd`, `chmod 777 /etc/shadow`, `dd`/`wipefs`/`shred`/`mkfs` on a disk, `find / -delete`, moving `/etc`, fork bomb) and Caution (yellow, may still be suggested: `sudo rm -rf` inside a system folder, `curl … | sh`, `reboot`/`shutdown`, flushing the firewall, `kill -9 -1`, `crontab -r`, `fdisk`, `git push --force`)
- The invisible prompt marker now carries a random token drawn at each start (24 hex characters from `/dev/urandom`, known only to KofTerm's own bashrc in its 0700 folder). Before, any output (a `cat` of a file, a downloaded page, a program that asks for a password) could print a fake marker and make KofTerm take over the keyboard, so what you typed next, a password for example, went into its editor and its history. A marker with a wrong or missing token is now dropped, and an unterminated one is cut at 4 KB
- New `kofterm selftest`, written in KOF: it opens KofTerm itself in a new pseudo-terminal with a temporary home folder and checks, in about 30 seconds, that the exit code is passed on (`exit 7`), that SIGTERM, a closed terminal and a killed bash all end KofTerm with the terminal restored and no orphan bash, that 300,000 lines of output, 300 KB of binary garbage and a storm of 60 resizes leave it responsive, that a fake marker cannot capture keystrokes, that no network socket is open, and that a line with a password stays out of the history. CI runs it on every push
- 2 new test groups (30 assertions) for risk and 2 for the marker token; 81 unit tests plus 19 PTY checks

### Changed
- New "100% brasileiro" identity, inspired by Brazilian TV commercials of the early 2000s: blue TV background with soft rays, chrome KOFTERM lettering with a yellow outline, the slogan "Seus problemas com o terminal acabaram!", a green-yellow-blue stripe and a round seal pinned to the terminal's corner. Applied to the README banner (now `docs/images/banner.png`, rendered from `site/banner.html`), the site and the cover image; the rest of the site stays short on a plain background

### Thanks
- Mariana ([@marianabsctba](https://github.com/marianabsctba)) for the technical review: context-aware danger checks, PTY security tests and keeping secrets out of the history

## [0.6.6] - 21/10/2026

A README that gets straight to the point, and the Kali prompt fixed.

### Changed
- README (English and Portuguese) rewritten to be short and direct, like the clinews README: what KofTerm is, a real screen, how to install right away, first steps, what it does, why it exists, safety, KOF, how to help and contributors; the process and audit trail come at the end
- The technical sections (status, features, architecture, repository map, roadmap, end-to-end process, developer notes) moved to `docs/COMO_FOI_FEITO.md` and `docs/HOW_IT_WAS_BUILT.md`, with an up-to-date architecture diagram

### Fixed
- Double-width characters such as the `㉿` in Kali's default prompt (and CJK text) now take two columns in the emulator. Before, the prompt line was one column too long on screen and erased the index column's separator, which looked like a dotted line
- 76 unit tests

## [0.6.5] - 21/10/2026

Open to contributors: guide, code of conduct, templates and a project site.

### Added
- `CONTRIBUTING.md` (ways to help from easiest to most technical, local setup, issues, pull requests, project rules, recognition), `CODE_OF_CONDUCT.md` (written for KofTerm, inspired by the Contributor Covenant 2.1), `SECURITY.md`
- Issue forms (bug, recipe, index entry, idea) and a pull request template; README sections "How to help" and "Contributors"
- Project site in `site/` (static HTML and CSS in the portfolio palette) with a cover image, published by `.github/workflows/pages.yml`
- Index entry `script` (record a terminal session) and recipe `? gravar a aula em {arquivo}` (148 entries, 124 recipes)

### Fixed
- Running `kofterm` inside KofTerm (for example `script -c kofterm` typed in it) opened a second KofTerm in the left area while the outer column froze. It now explains and exits; subcommands such as `kofterm contribute` still work inside

## [0.6.4] - 21/10/2026

"What is missing, KofTerm points to", and a full test script.

### Added
- Missing programs: while typing, the index column warns "⚠ x não está instalado" and shows "Para baixar o que falta, use: » sudo apt install <pacote>"; after "command not found" the empty line suggests that command (without `sudo` as root). Nothing is installed without Enter
- Index line `! package` for programs whose apt package has another name (57 entries: `dig` → `bind9-dnsutils`, `ss` → `iproute2`, `nc` → `netcat-traditional`…); new `htop` entry (147 entries)
- Programs outside the index: the package named by the system's own command-not-found output; if there is none, `apt search <name>`
- `docs/TESTE_HUMANO.md` rewritten as a full test script: blocks 0–Q covering every feature, ★ marks the 30-minute essentials

### Fixed
- Typo correction treats two swapped neighbor letters as one error: `sl` → `ls` (was `nl`), `gti` → `git`; a one-letter typo of a known command wins over a joke package offered by command-not-found (`gti`)
- 75 unit tests

## [0.6.3] - 21/10/2026

From the third human test of 0.6.2 (as root after `sudo -i`).

### Fixed
- Recipes know when the shell is root: the prompt marker now carries `$EUID`; as root, commands drop `sudo`, and "become root" / "repeat with sudo" are hidden. `? acessar .cache na pasta root` gave `sudo -i` to someone already root; now it gives `cd /root/.cache` (and `sudo ls -la /root/.cache` for a normal user)
- New recipe format line `% command` for the root version of a recipe (`% -` hides it for root); 123 recipes, 353 ways of asking

## [0.6.2] - 21/10/2026

Fixes from the second human test of 0.6.1, plus content for people studying networking and security.

### Added
- Index: 146 entries (was 53). New: users and permissions (`su`, `id`, `groups`, `adduser`, `usermod`, `passwd`, `who`, `w`…), system and services (`systemctl`, `journalctl`, `timedatectl`, `lsblk`, `dmesg`, `crontab`, `lsof`…), networking (`ss`, `ip a`/`ip r`/`ip link`/`ip neigh`, `traceroute`, `dig`, `nslookup`, `nmap`, `tcpdump`, `tshark`, `nc`, `ssh-keygen`, `iptables`, `nft`…), file analysis (`file`, `strings`, `sha256sum`, `base64`, `xxd`, `openssl`, `awk`, `sed`…) and important paths (`/etc/passwd`, `/etc/shadow`, `/etc/hosts`, `/etc/ssh/sshd_config`, `/var/log`, `/proc`, `~/.ssh/authorized_keys`…). Every link checked; every tool checked on Kali (with a note when it needs installing)
- Recipes: 122 (was 63), 348 ways of asking: gateway, MAC, DNS, traceroute, active connections, who uses a port, test a port, discover hosts in your lab network, capture traffic, firewall rules, SSH keys, failed logins, sudo log, users and groups, SUID audit, hashes, Base64, services, disks, kernel messages
- The index column explains the whole line: the `sudo` prefix and its options, and paths on the line, in a new "TAMBÉM NA LINHA" section

### Fixed
- KofTerm kept working only in the first shell: `sudo -i`, `sudo -s`, `sudo su` and a plain `bash` now open the inner shell with KofTerm's hook, so the grey suggestion, `?` and the column keep working as root
- The `sudo` entry now says what it does; examples no longer mention `/var/log/syslog`, which Kali does not have (use `journalctl`)
- `kofterm doctor` counts index "entries" (commands and paths)

## [0.6.1] - 21/10/2026

Fixes from the first human test of 0.6.0.

### Added
- First run shows what KofTerm can do: the index column starts on (F2 still hides it and the choice is remembered), a welcome line lists the keys, and the empty column shows the keys and `?` examples
- Recipes for root: `? acessar root` → `sudo -i`, `? ver pasta do root` → `sudo ls -la /root` (63 recipes, 164 ways of asking)
- After "Unable to locate package" / "Não é possível encontrar o pacote", the empty line suggests `apt search <name>`

### Fixed
- Human mode understands synonyms (acessar = entrar, achar/encontrar/buscar = procurar, deletar/excluir = apagar…), conjugated verbs (instalo = instalar) and ignores a stray `@` before a word
- A recipe that matches more of the request's words now wins over a generic one with a gap (`? entrar na pasta root` → `sudo -i`, not `cd root`)

## [0.6.0] - 21/10/2026

Phases 6 and 7: KofTerm draws its own screen, index column on the right, human mode.

### Added
- `vt.kf`: terminal emulator in KOF (xterm/ECMA-48 subset) with 12 unit tests
- Index **column on the right** (F2, remembered): explains the current line live; Bash and full-screen programs get a narrower window and never write over it
- Human mode: `? what you want` suggests a command from `recipes/pt_BR.txt` (61 recipes, 152 ways of asking); TAB or Enter puts it on the line, Enter again runs it; the column shows the recipe, its explanation and alternatives
- `recipes.kf` with 7 unit tests (66 in total); CI runs them

### Changed
- KofTerm uses the outer terminal's alternate screen, like `tmux`; the previous screen comes back on exit
- The bottom panel and the cursor-position query (Phase 3) were replaced by the emulator
- `kofterm install`/`uninstall` handle `recipes/`

### Performance
- With `top` redrawing 5 times a second and the column on: 7.9 MB steady for 6 minutes, 0.2% CPU (the first version grew 27 MB per minute)

## [0.5.0] - 21/10/2026

Phase 5: anonymized contribution, installer and first release.

### Added
- `kofterm contribute [--preview]`: exports aggregated, anonymized patterns (seen at least 3 times) for an opt-in pull request; never sends anything
- `kofterm check FILE...`: validates `.kofdata` files with the same rules (used by CI)
- `kofterm install`, `uninstall [--purge]`, `doctor`, `version`, `help`
- `install.sh`: bootstrap that gets KOF 0.6.6 if missing (asks first, SHA-256 pinned), builds and installs
- Community contributions in `datasets/contrib/*.kofdata` loaded at startup
- `corpus/commands.txt`: public list of command names used by the anonymizer and the typo fixer
- `anon.kf` with 8 unit tests (47 in total)
- GitHub Actions CI: unit tests, native build, "no network code" check, contribution validation, smoke test
- Release tarball with a ready-made binary (needs only glibc 2.34+)

## [0.4.0] - 21/10/2026

Phase 4: context-aware model and local learning.

### Added
- `model.kf`: local model that learns from every command (line counts, line-to-line transitions, kind of folder, word n-grams, recency), with 9 unit tests
- Empty-line prediction of the next command; `sudo` after "Permission denied"; typo fix after exit 127
- Completion of files, folders, options from the index and subcommands
- Dangerous commands shown in red with a warning in the panel, never suggested or learned
- `corpus/sessions.txt`: starter command sequences written by the project
- Event file `~/.local/share/kofterm/events` (0600): exit code, folder features, command
- `docs/KOF_FINDINGS.md`: four KOF 0.6.6 problems with minimal reproductions

### Fixed
- Exit code was always 0 under bashrc files that rewrite `PROMPT_COMMAND` (Kali): the hook reinstalls itself
- Typos (exit 127) are no longer learned

### Changed
- `src/libc.kf` renamed to `src/00_libc.kf` so its `extern`s compile before every other file
- KOF's native `Map` replaced by a hash map written in KOF (`KtIntMap`), which survives tens of thousands of keys

## [0.3.0] - 21/10/2026

Phase 3: offline command index, index tab and live panel.

### Added
- `index/pt_BR.txt`: 53 entries written by the project for Bash learners (files, search, permissions, packages, processes, network, Git, shell operators), with checked reading links
- Index tab (**F1** / **Ctrl+T**) on the alternate screen: search by name or summary, details with options, examples and links, "Na sua linha" explaining each option of the current line (`-ld` → `-l` + `-d`)
- Live panel (**F2**): split screen with the explanation of the line being typed; Bash gets a shorter screen and a scroll region protects the panel; the choice is remembered
- Cursor position asked to the terminal at each prompt (`ESC[6n`) with a 300 ms fallback to the previous mode
- Keys: Esc, F1, F2, Ctrl+T, PgUp/PgDn
- `index.kf` with 9 unit tests; 30 unit tests in total

### Fixed
- Long lines that wrap at the bottom of the screen are drawn in the right place

## [0.2.0] - 21/10/2026

Phase 2: line editor and ghost text.

### Added
- KofTerm edits the line at the prompt: Bash runs with `--noediting` and KofTerm's own bashrc, which loads `~/.bashrc` and adds an invisible prompt marker with the exit code and current folder
- Ghost-text suggestion from history in grey; **TAB** or **→** accepts, **Ctrl+→** accepts one word
- Line editing: ←/→, Home/End, Ctrl-A/E/B/F, Ctrl-U/K/W, Alt-B/F, Delete, Backspace, Ctrl-L (keeps the draft), ↑/↓ history, UTF-8 input
- Persistent history in `~/.local/share/kofterm/history`; lines starting with a space are not saved
- Pure modules with 19 unit tests: `keys.kf`, `editor.kf`, `history.kf`, `prompt.kf`

### Fixed
- Data folder forced to `0700` and files to `0600` with `chmod`, including folders created before

### Known limitations
- Bash's own TAB completion is off at the prompt (file completion planned for Phase 4)
- Lines wrapping past the bottom of the screen may redraw in the wrong place

## [0.1.0] - 21/10/2026

Phase 1: passthrough terminal.

### Added
- `src/`: KofTerm runs Bash in a pseudo-terminal (`libc.kf`, `tty.kf`, `pty.kf`, `sig.kf`, `main.kf`)
- Signals read as data through `signalfd`: resize on `SIGWINCH`; terminal restored and Bash closed on `SIGTERM`/`SIGHUP`; external `SIGINT`/`SIGQUIT` forwarded to Bash
- KofTerm exits with Bash's exit code (128 + N when Bash dies from signal N)
- `KOFTERM=1` in Bash's environment
- Plan updated with Pedro's vision: audience of Bash learners, continuous local learning, opt-in anonymized contribution through Git, per-option explanations and reading links

### Verified
- On Kali Linux with KOF 0.6.6: normal session, Ctrl-C, `exit 7` → 7, resize 30×100 → 50×150, `SIGTERM` → 143, `SIGHUP` → 129, terminal restored and no orphan Bash in every case

## [0.0.1] - 21/10/2026

Phase 0: FFI spikes.

### Added
- Project plan: architecture, modules, AI strategy, offline index, phases ([docs/PLAN.md](docs/PLAN.md))
- Spike 01: raw keyboard mode with `termios`, byte-by-byte input
- Spike 02: terminal size with `ioctl(TIOCGWINSZ)`
- Spike 03: Bash inside a pseudo-terminal with `forkpty`, `execvp` and `ppoll`
- Phase 0 findings about KOF 0.6.6 ([spikes/README.md](spikes/README.md))
- README (English and Portuguese), authorship and credit files

### Verified
- All three spikes compile to native ELF (~60 KB) and pass on Kali Linux, glibc 2.43, KOF 0.6.6
