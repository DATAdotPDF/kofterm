# grava sessoes reais do KofTerm 0.9.5 (bytes + tempo) em HOME temporario, com nome de usuario ficticio
import os,pty,sys,time,select,struct,fcntl,termios,tempfile,shutil,signal,json,base64
V=os.path.expanduser('~/time-versao/pacote-095-c'); K=V+'/kofterm-0.9.5-linux-x86_64/kofterm'; R,C=22,92
PS="PS1='\\[\\e[1;32m\\]aluno@linux\\[\\e[0m\\]:\\[\\e[1;34m\\]~\\[\\e[0m\\]$ '\n"
def grava(nome,prog,passos,prep=None):
    h=tempfile.mkdtemp(prefix='grv-'); open(h+'/.bashrc','w').write(PS+'export PATH="$HOME/.local/bin:$PATH"\n')
    if prep: prep(h)
    pid,fd=pty.fork()
    if pid==0:
        os.chdir(h); os.execvpe(prog[0],prog,{'HOME':h,'TERM':'xterm-256color','PATH':h+'/.local/bin:/usr/bin:/bin:/usr/sbin','LANG':'pt_BR.UTF-8','LC_ALL':'C.UTF-8','USER':'aluno'})
    fcntl.ioctl(fd,termios.TIOCSWINSZ,struct.pack('HHHH',R,C,0,0)); t0=time.time(); ev=[]; marcas=[]
    def le(t):
        e=time.time()+t
        while time.time()<e:
            if select.select([fd],[],[],.005)[0]:
                try: ev.append((round(time.time()-t0,3),base64.b64encode(os.read(fd,65536)).decode()))
                except OSError: return
    for p in passos:
        if isinstance(p,(int,float)): le(p)
        elif p[0]=='marca': marcas.append((p[1],round(time.time()-t0,3)))
        elif p[0]=='digita':
            for ch in p[1]: os.write(fd,ch.encode()); le(p[2])
        else: os.write(fd,p[1].encode())
    json.dump({'R':R,'C':C,'ev':ev,'marcas':marcas},open(f'/tmp/tela_{nome}.json','w')); print(nome,len(ev),marcas)
    try: os.kill(pid,signal.SIGHUP)
    except OSError: pass
    os.close(fd); os.waitpid(pid,0); shutil.rmtree(h,ignore_errors=True)
def hist(h):
    d=h+'/.local/share/kofterm'; os.makedirs(d); c=['ls -la','cd projetos','git status','git add .','git commit -m "ajuste"','ip r','ping -c 4 8.8.8.8','sudo apt update','cat notas.txt','grep -r porta .']*4
    open(d+'/history','w').write('\n'.join(c)+'\n'); open(d+'/events','w').write(''.join(f'0\thome\t{x}\n' for x in c))
def dl(h):
    os.mkdir(h+'/Downloads')
    for f in ('kofterm-0.9.5-linux-x86_64.tar.gz','SHA256SUMS'): shutil.copy(V+'/'+f,h+'/Downloads/')
def inst(h): os.makedirs(h+'/.local/bin'); os.symlink(K,h+'/.local/bin/kofterm')
E=('envia','\r')
grava('cola',[K],[1.6,('marca','inicio'),('envia','\x1b[200~echo "Oi, Linux!"\nuname -s\nid -un\x1b[201~'),2.2,('marca','enter'),E,1.8])
grava('explica',[K],[1.6,('marca','inicio'),('digita','sudo cat /etc/shadow',.11),2.5])
grava('usa',['bash','-i'],[.8,('marca','inicio'),('digita','kofterm',.07),.15,E,1.3,('marca','aberto'),('digita','? qual o gateway',.07),2.5],inst)
grava('contribui',['bash','-i'],[.8,('marca','inicio'),('digita','kofterm contribute --preview',.045),.2,E,3],lambda h:(inst(h),hist(h)))
grava('instala',['bash','-i'],[.6,('envia','cd ~/Downloads && clear'),E,.6,('marca','inicio'),('envia','sha256sum -c SHA256SUMS --ignore-missing && tar -xzf kofterm-0.9.5-linux-x86_64.tar.gz && ./kofterm-0.9.5-linux-x86_64/kofterm install'),.9,E,2.5],dl)
