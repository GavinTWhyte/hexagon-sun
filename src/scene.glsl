precision highp float;uniform vec2 r,so;uniform float t,s,hz,v[6];
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){float a=.5,o=0.;for(int i=0;i<4;i++){o+=a*n(p);p=p*2.03+7.1;a*=.5;}return o;}
float hx(vec2 p,float a){float c=cos(a),k=sin(a);p=abs(mat2(c,-k,k,c)*p);return max(dot(p,vec2(.866,.5)),p.y);}
vec3 pal(vec3 a,vec3 b,vec3 c,vec3 d){float k=s*4.;return k<1.?mix(a,b,smoothstep(.7,1.,k)):k<2.?mix(b,c,smoothstep(.7,1.,k-1.)):k<3.?mix(c,d,smoothstep(.7,1.,k-2.)):mix(d,a,smoothstep(.7,1.,k-3.));}
vec3 sky(float y,float w,float d){
 vec3 T=pal(vec3(.13,.46,.52),vec3(.22,.40,.58),vec3(.36,.52,.40),vec3(.45,.36,.52)),H=pal(vec3(1.,.74,.42),vec3(.98,.66,.56),vec3(.98,.86,.50),vec3(1.,.62,.40));
 T=mix(mix(T,vec3(.30,.44,.50),.45*(1.-w)),pal(vec3(.10,.09,.19),vec3(.05,.13,.17),vec3(.17,.07,.12),vec3(.08,.11,.10)),smoothstep(.4,.95,d));
 H=mix(mix(vec3(.72,.80,.76),H,.25+w*.85),pal(vec3(.80,.27,.18),vec3(.34,.50,.44),vec3(.78,.40,.22),vec3(.60,.22,.34)),smoothstep(.45,.95,d));
 return mix(H,T,smoothstep(-.02,.95,y));}
void main(){
 float tu=v[0],dr=v[1],d=v[2],w=v[3],vo=v[4],ha=v[5],m=min(r.x,r.y*.86);
 vec2 f=gl_FragCoord.xy;f+=vec2(n(vec2(t*1.7,s)),n(vec2(s,t*1.9)))*m*.004*(.4+ha);
 vec2 p=vec2(f.x-.5*r.x,f.y-hz*r.y)/m;float q=p.y,sg=1.;
 if(q<0.){sg=-1.;float dp=1./(.05-q);p.x+=sin(dp*2.4+t*.9)*.004*dp*.35+(n(vec2(p.x*7.,dp*1.6+t*.35))-.5)*.05;p.y=-q*1.15;}
 vec3 c=sky(p.y,w,d);
 vec2 o=vec2(so.x*min(1.,r.x/r.y+.35),so.y);vec2 z=p-o;
 float R=(.115+.075*tu)*(.95+.33*sin(s*23.)),x=hx(z,.0),ecl=smoothstep(.70,.77,d);
 vec3 S=mix(vec3(1.,.93,.70),vec3(1.,.80,.42),w);S=mix(S,vec3(1.,.42,.22),smoothstep(.45,.8,d));
 c+=S*(.32+.35*ha)*exp(-x*(5.2-2.6*ha));
 for(int i=6;i>0;i--){float k=float(i),e=hx(z-vec2(.012,-.004)*k*ha*2.,k*.045*(dr-.3)+.02*sin(t*.2+k));
  float rr=R*(1.+k*(.17+.16*ha));c=mix(c,S,(1.-smoothstep(rr-.004-.05*ha,rr+.004+.02*ha,e))*(.10+.06*ha));
  float pu=R*(1.55+k*.42)+.02*dr*sin(t*(1.+dr*2.2)-k*.9);c=mix(c,mix(S,vec3(.05,.1,.12),.35),(1.-smoothstep(.0,.0035+.004*dr,abs(e-pu)))*dr*dr*.34*(1.-k/8.));}
 float core=1.-smoothstep(R-.002-.02*ha,R+.002+.012*ha,x);vec3 C=mix(vec3(1.,.985,.90),S,.12);C=mix(C,vec3(.045,.06,.09),ecl);c=mix(c,C,core);
 if(ecl>0.)c+=S*ecl*.9*exp(-abs(x-R)*60.);
 for(int i=0;i<4;i++){float k=float(i),a=fb(vec2(p.x*(1.1+k*.75)+s*37.+k*9.,s*11.+k))*(.36-.055*k)-.045-k*.022+.02*fb(vec2(p.x*9.+k,s));
  float e=1.-smoothstep(a-.002-.01*ha,a+.003+.01*ha,p.y);vec3 g=mix(sky(.05,w,d),mix(vec3(.05,.17,.19),vec3(.03,.05,.08),d),.24+.21*k);g=mix(g,sky(.0,w,d),ha*.22*(1.-k*.2));g+=S*.05*(1.-k*.25);c=mix(c,g,e);}
 float bx=abs(p.x-o.x);if(vo>.05&&bx<.5){float k=floor((p.x-o.x)*46.+.5),hh=vo*.13*(.25+.75*n(vec2(k*3.1+s*50.,t*(.9+vo))))*smoothstep(.5,.05,bx);float inb=step(abs(fract((p.x-o.x)*46.+.5)-.5),.17)*step(abs(p.y-o.y),hh);c=mix(c,mix(vec3(.05,.12,.15),vec3(1.,.95,.8),ecl),inb*vo*.85);}
 if(sg<0.){c=mix(c,mix(vec3(.06,.22,.25),vec3(.03,.05,.09),d),.26+min(.34,-q*.55));float gl=exp(-abs(p.x-o.x)*6.)*smoothstep(.62,.95,n(vec2(p.x*16.,-q*120.+t*1.2)));c+=S*gl*.42*(1.-ecl*.6);}
 c=mix(c,vec3(.80,.86,.80),ha*.13*exp(-abs(q)*7.));
 vec2 u=f/r;c+=vec3(.95,.36,.16)*.26*pow(max(0.,1.-distance(u,vec2(1.05,.95+.05*sin(t*.13)))),3.)*(.35+w);
 c*=1.-.32*pow(length((u-.5)*vec2(1.,1.1))*1.25,2.6);c=c*.95+.028;c+=(h(f+fract(t)*91.)-.5)*(.035+.045*ha);
 gl_FragColor=vec4(pow(clamp(c,0.,1.),vec3(.96)),1.);}
