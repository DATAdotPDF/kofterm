// emulador minimo para tocar as gravacoes reais do KofTerm
const PAL=['#0b0d14','#ff5d5d','#3ddc84','#ffd43b','#5b8cff','#d18bff','#4dd8e6','#e6e9f0','#6b7280','#ff8a8a','#7bffa8','#ffe678','#8fb0ff','#e2b3ff','#8cf0fa','#ffffff'];
class VT{constructor(R,C){this.R=R;this.C=C;this.reset()}
 reset(){this.y=this.x=0;this.fg=null;this.b=0;this.inv=0;this.bg=null;this.g=Array.from({length:this.R},()=>this.l());this.p='';this.cur=true}
 l(){return Array.from({length:this.C},()=>({c:' ',f:null,b:0,i:0,g:null}))}
 nl(){if(this.y==this.R-1){this.g.shift();this.g.push(this.l())}else this.y++}
 feed(s){s=this.p+s;this.p='';let i=0;while(i<s.length){const c=s[i];
  if(c=='\x1b'){let m=/^\x1b\[([?>=]?)([\d;]*)([ -/]*)([@-~])/.exec(s.slice(i));if(m){this.csi(m[1],m[2],m[4]);i+=m[0].length;continue}
   m=/^\x1b\][^\x07\x1b]*(\x07|\x1b\\)/.exec(s.slice(i));if(m){i+=m[0].length;continue}
   if(/^\x1b(\[[?>=]?[\d;]*[ -/]*|\][^\x07\x1b]*)?$/.test(s.slice(i))){this.p=s.slice(i);return}
   m=/^\x1b[()][\s\S]/.exec(s.slice(i));if(m){i+=3;continue}i+=2;continue}
  if(c=='\r')this.x=0;else if(c=='\n')this.nl();else if(c=='\b')this.x=Math.max(0,this.x-1);else if(c<' '){}else{if(this.x>=this.C){this.x=0;this.nl()}this.g[this.y][this.x++]={c,f:this.fg,b:this.b,i:this.inv,g:this.bg}}i++}}
 csi(q,a,f){const A=a.split(';').map(x=>x==''?0:+x),n=A[0]||1;if(q){if(q=='?'&&A[0]==1049)this.g=Array.from({length:this.R},()=>this.l());if(q=='?'&&A[0]==25)this.cur=f=='h';return}
  const cl=(v,m)=>Math.max(0,Math.min(m,v));
  if(f=='H'||f=='f'){this.y=cl((A[0]||1)-1,this.R-1);this.x=cl((A[1]||1)-1,this.C-1)}else if(f=='A')this.y=cl(this.y-n,this.R-1);else if(f=='B')this.y=cl(this.y+n,this.R-1);else if(f=='C')this.x=cl(this.x+n,this.C-1);else if(f=='D')this.x=cl(this.x-n,this.C-1);else if(f=='G')this.x=cl(n-1,this.C-1);
  else if(f=='J'){const e=this.l;if(A[0]>=2)this.g=Array.from({length:this.R},()=>this.l());else if(!A[0]){for(let x=this.x;x<this.C;x++)this.g[this.y][x]=this.l()[0];for(let y=this.y+1;y<this.R;y++)this.g[y]=this.l()}}
  else if(f=='K'){const L=this.g[this.y];const [p,z]=A[0]==1?[0,this.x+1]:A[0]==2?[0,this.C]:[this.x,this.C];for(let x=p;x<z;x++)L[x]={c:' ',f:null,b:0,i:0,g:null}}
  else if(f=='m')for(let k=0;k<A.length;k++){const v=A[k];if(!v){this.fg=null;this.b=0;this.inv=0;this.bg=null}else if(v==1)this.b=1;else if(v==22)this.b=0;else if(v==7)this.inv=1;else if(v==27)this.inv=0;else if(v>=30&&v<38)this.fg=PAL[v-30];else if(v==39)this.fg=null;else if(v>=90&&v<98)this.fg=PAL[v-82];else if(v>=40&&v<48)this.bg=PAL[v-40];else if(v==49)this.bg=null;else if(v==38||v==48){let c;if(A[k+1]==5){c=PAL[A[k+2]]||'#9aa3b2';k+=2}else{c=`rgb(${A[k+2]},${A[k+3]},${A[k+4]})`;k+=4}if(v==38)this.fg=c;else this.bg=c}}}
 draw(x,w,h,blink){const cw=w/this.C,ch=h/this.R;x.fillStyle='#0b0d14';x.fillRect(0,0,w,h);x.textBaseline='middle';for(let y=0;y<this.R;y++)for(let c=0;c<this.C;c++){const q=this.g[y][c];let f=q.f||'#e8ebf2',g=q.g;if(q.i){g=f;f='#0b0d14'}if(g){x.fillStyle=g;x.fillRect(c*cw,y*ch,cw+.6,ch+.6)}if(q.c!=' '){x.fillStyle=f;x.font=`${q.b?'700':'400'} ${ch*.80}px Consolas`;x.fillText(q.c,c*cw,(y+.54)*ch,cw*1.15)}}
  if(this.cur&&blink){x.fillStyle='#3ddc84cc';x.fillRect(this.x*cw,this.y*ch+ch*.08,cw,ch*.84)}}}
class Fita{constructor(j){this.j=j;const d=new TextDecoder('utf-8');this.ev=j.ev.map(([t,b])=>[t,d.decode(Uint8Array.from(atob(b),c=>c.charCodeAt(0)),{stream:true})]);this.vt=new VT(j.R,j.C);this.k=0;this.u=-1}
 at(t){if(t<this.u){this.vt.reset();this.k=0}this.u=t;while(this.k<this.ev.length&&this.ev[this.k][0]<=t)this.vt.feed(this.ev[this.k++][1]);return this.vt}}
