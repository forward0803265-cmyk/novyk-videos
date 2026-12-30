# sala completa em metros: python3 cena8.py saida.png W H amostras cena [L]   (final _m = detalhe)
exec(open('/home/claude/w8/base8.py').read())
R=math.radians
NOITE=SHOT in('noite','oledn');TARDE=SHOT=='tarde'
if NOITE:c.samples=int(SPP*1.6)
def link(o):S.collection.objects.link(o);return o
def prim(f,m,**k):
    getattr(bpy.ops.mesh,'primitive_'+f)(**k);o=bpy.context.object;o.data.materials.append(m);return o
# ---------- materiais
def madeira(n,c1,c2,esc=(1.2,14,14),ro=(.38,.55),rnd=.0,bump=.12):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');N=t.nodes.new;K=t.links.new
    co=N('ShaderNodeTexCoord');oi=N('ShaderNodeObjectInfo');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=esc;ad=N('ShaderNodeVectorMath');sc=N('ShaderNodeMath');sc.operation='MULTIPLY';sc.inputs[1].default_value=40*(rnd>0);K(oi.outputs['Random'],sc.inputs[0]);K(co.outputs['Object'],ad.inputs[0]);K(sc.outputs[0],ad.inputs[1]);K(ad.outputs[0],mp.inputs['Vector'])
    w=N('ShaderNodeTexNoise');w.inputs['Scale'].default_value=2.4;w.inputs['Detail'].default_value=11;w.inputs['Roughness'].default_value=.64;w.inputs['Distortion'].default_value=.7;K(mp.outputs[0],w.inputs['Vector'])
    r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.3;e[0].color=(*c1,1);e[1].position=.72;e[1].color=(*c2,1);K(w.outputs['Fac'],r.inputs['Fac'])
    hs=N('ShaderNodeHueSaturation');mr=N('ShaderNodeMapRange');mr.inputs['To Min'].default_value=1-rnd;mr.inputs['To Max'].default_value=1+rnd;K(oi.outputs['Random'],mr.inputs['Value']);K(mr.outputs['Result'],hs.inputs['Value']);K(r.outputs['Color'],hs.inputs['Color']);K(hs.outputs['Color'],b.inputs['Base Color'])
    q=N('ShaderNodeMapRange');q.inputs['To Min'].default_value=ro[0];q.inputs['To Max'].default_value=ro[1];K(w.outputs['Fac'],q.inputs['Value']);K(q.outputs['Result'],b.inputs['Roughness'])
    bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.002;K(w.outputs['Fac'],bp.inputs['Height']);K(bp.outputs['Normal'],b.inputs['Normal']);return m
def tecido(n,col,esc=420,f=.5,va=.12):
    m=mat(n,col,.95,bump=f,scale=esc);t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Sheen Weight'].default_value=.25
    no=t.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=esc*.5;no.inputs['Detail'].default_value=4;r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.35;e[0].color=(*[max(0,x*(1-va*2)) for x in col],1);e[1].position=.65;e[1].color=(*[min(1,x*(1+va)) for x in col],1)
    co=t.nodes.new('ShaderNodeTexCoord');t.links.new(co.outputs['Object'],no.inputs['Vector']);t.links.new(no.outputs['Fac'],r.inputs['Fac']);t.links.new(r.outputs['Color'],b.inputs['Base Color']);return m
def timg(path,e=1.0,ro=.12,spec=.5,fosca=False):
    m=bpy.data.materials.new('ti');m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(.004,.004,.005,1);b.inputs['Roughness'].default_value=ro;b.inputs['Specular IOR Level'].default_value=spec
    co=t.nodes.new('ShaderNodeTexCoord');im=t.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load('/home/claude/w8/tl/'+path+'.png');im.extension='EXTEND';t.links.new(co.outputs['Generated'],im.inputs['Vector']);t.links.new(im.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=e;return m
PRE=mat('pre',(.008,.008,.01),.3);BOR=mat('bor',(.03,.031,.035),.35,.8);LAT=mat('lat',(.55,.40,.20),.3,1);BRA=mat('bra',(.83,.82,.79),.5);ALU=mat('alu',(.6,.62,.65),.3,1)
CARV=madeira('carv',(.34,.21,.11),(.62,.43,.26));NOG=madeira('nog',(.13,.065,.032),(.30,.165,.085));PISO=madeira('piso',(.30,.19,.105),(.52,.36,.215),(1.1,11,11),(.3,.48),.16)
SOF=tecido('sof',(.36,.38,.37));CR=tecido('cr',(.80,.75,.66),300);AZ=tecido('az',(.07,.21,.27));TER=tecido('ter',(.58,.25,.12));TAP=tecido('tap',(.70,.66,.58),160,1.0,.2)
PAR=mat('par',(.66,.62,.55) if SHOT not in('qled','mini','oled') else (.50,.56,.56),.92,bump=.06,scale=90);PTV=mat('ptv',(.33,.42,.41),.92,bump=.06,scale=90)
def esc(o,k=.1):o.scale=(k,)*3;return o
def alm(loc,rot,sx,sy,sz,m,seed=1):return esc(almofada(loc,rot,sx*10,sy*10,sz*10,m,seed))
# ---------- sala: x -2.7..2.7, tv em y=2.2, janela na parede esquerda
X0,X1,Y0,Y1,ZT=-2.7,2.9,-3.4,2.2,2.75
def cx(x0,x1,y0,y1,z0,z1,m,b=.0):
    o=rbox('c',x1-x0,y1-y0,z1-z0,.001,m,((x0+x1)/2,(y0+y1)/2,z0),b);return o
def piso():
    random.seed(4);w=.19;y=Y0-.6;
    while y<Y1:
        x=X0-random.uniform(0,1.2)
        while x<X1+1:
            l=random.uniform(1.1,1.9);o=rbox('p',l-.003,w-.003,.02,.002,PISO,(x+l/2,y+w/2,-.02),.0015);x+=l
        y+=w
def cortina(y0,y1,x,z0=.03,z1=2.5,seed=1,m=None):
    random.seed(seed);n=150;fs=[(random.uniform(5,8)/1.0,random.uniform(0,6)) for _ in range(3)];V=[];F=[];nz=14
    for i in range(n+1):
        u=i/n;y=y0+(y1-y0)*u
        for k in range(nz+1):
            v=k/nz;am=.035*(1-.35*v);V.append((x+am*math.sin(2*math.pi*(y1-y0)*7.5*u+.35*math.sin(3*v+seed))+.012*math.sin(13*u+4*v),y+.008*math.sin(9*v+u*20),z0+(z1-z0)*v))
    for i in range(n):
        for k in range(nz):a=i*(nz+1)+k;F.append((a,a+nz+1,a+nz+2,a+1))
    me=bpy.data.meshes.new('ct');me.from_pydata(V,[],F);me.update();o=link(bpy.data.objects.new('ct',me));o.data.materials.append(m)
    for p in me.polygons:p.use_smooth=True
def mcort(col,tr=.55):
    m=bpy.data.materials.new('cor');m.use_nodes=True;t=m.node_tree;out=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL');d=t.nodes.new('ShaderNodeBsdfDiffuse');l=t.nodes.new('ShaderNodeBsdfTranslucent');d.inputs[0].default_value=l.inputs[0].default_value=(*col,1);x=t.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=tr;t.links.new(d.outputs[0],x.inputs[1]);t.links.new(l.outputs[0],x.inputs[2]);t.links.new(x.outputs[0],out.inputs['Surface']);return m
def janela(ya,yb,za=.12,zb=2.3,ceu=(.75,.87,1),e=5.0):
    """porta de vidro na parede esquerda"""
    MO=mat('mo',(.86,.86,.84),.4)
    cx(X0-.16,X0,Y0-.6,ya,0,ZT,PAR);cx(X0-.16,X0,yb,Y1,0,ZT,PAR);cx(X0-.16,X0,ya,yb,zb,ZT,PAR);cx(X0-.16,X0,ya,yb,0,za,PAR)
    for y in(ya,(ya+yb)/2-.03,yb-.06):cx(X0-.11,X0-.05,y,y+.06,za,zb,MO,.004)
    for z in(za,zb-.06,(za+zb)*.42):cx(X0-.105,X0-.055,ya,yb,z,z+.05,MO,.004)
    prim('plane_add',mat('ceu',(0,0,0),1,emis=ceu,es=e),size=1,location=(X0-1.2,(ya+yb)/2,1.5),rotation=(0,R(90),0)).scale=(6,(yb-ya)+4,1)
    cyl(.012,(yb-ya)+1.0,LAT,(X0+.09,(ya+yb)/2,zb+.12)).rotation_euler=(R(90),0,0);mc=mcort((.86,.82,.74))
    k=(yb-ya)*.20;cortina(ya-.38,ya+k*.5,X0+.09,z1=zb+.11,seed=2,m=mc);cortina(yb-k*.5,yb+.38,X0+.09,z1=zb+.11,seed=5,m=mc)
def sala(frente=False,jan=(-.95,.95)):
    piso();cx(X0-.16,X1+.16,Y1,Y1+.15,0,ZT,PTV)
    if SHOT!='lado':cx(X1,X1+.15,Y0-.6,Y1,0,ZT,PAR)
    else:cx(X1,X1+.15,Y0-.6,Y1,0,ZT,PAR)
    cx(X0-.16,X1+.16,Y0-.6,Y1+.15,ZT,ZT+.1,mat('teto',(.86,.86,.84),.95))
    if frente:cx(X0-.16,X1+.16,Y0-.15,Y0,0,ZT,PAR)
    RO=mat('ro',(.86,.86,.84),.45);cx(X0,X1,Y1-.014,Y1,0,.09,RO,.003);cx(X1-.014,X1,Y0,Y1,0,.09,RO,.003)
    if NOITE:janela(*jan,ceu=(.06,.085,.15),e=.55)
    elif TARDE:janela(*jan,ceu=(1,.72,.46),e=3.2)
    else:janela(*jan,e=5.5)
def tv(x=0,y=2.12,z=.62,w=1.62,img='lago',e=1.2,rz=0,ro=.12,pe=True,spec=.5):
    g=grp((x,y,z),(90,0,rz));h=w*9/16
    rbox('corpo',w,h,.018,.008,BOR,(0,h/2,-.0),.004,g);rbox('cx',w*.62,h*.5,.03,.02,PRE,(0,h*.36,-.03),.006,g);rbox('vd',w-.006,h-.006,.003,.006,PRE,(0,h/2,.0175),.0,g);rbox('t',w-.02,h-.02,.001,.002,timg(img,e,ro,spec),(0,h/2+.002,.0205),0,g)
    if pe:
        for s in(-1,1):
            q=grp((s*w*.36,0,0));q.parent=g;rbox('pe',.035,.10,.012,.004,BOR,(0,-.045,.003),.002,q);o=rbox('pb',.03,.24,.012,.006,BOR,(0,-.098,.02),.003,q);o.rotation_euler=(R(90),0,0)
    return g
def rack(x=0,y=1.98,w=2.3,h=.5,d=.42):
    g=grp((x,y,0));rbox('tp',w,d,.03,.01,CARV,(0,0,h-.03),.004,g);rbox('bx',w,d,.03,.01,CARV,(0,0,.14),.004,g)
    for s in(-1,1):rbox('ld',.03,d,h-.2,.004,CARV,(s*(w/2-.015),0,.17),.003,g)
    n=3;pw=(w-.07)/n
    for k in range(n):
        o=rbox('pt',pw-.008,.02,h-.21,.003,BRA if k!=1 else CARV,(-w/2+.035+pw*(k+.5),-d/2+.012,.172),.003,g)
        if k!=1:rbox('px',.12,.012,.010,.003,LAT,(-w/2+.035+pw*(k+.5),-d/2-.006,h-.075),.002,g)
    for a in(-1,1):
        for b in(-1,1):cyl(.014,.14,LAT,(a*(w/2-.12),b*(d/2-.07),.07),g)
FO=mat('folha',(.045,.17,.04),.38,0,.25);FO2=mat('folha2',(.09,.27,.055),.38,0,.25);TE=mat('terra',(.05,.03,.02),.95)
def planta(x,y,z=0,k=.1,n=24,vaso=BRA,al=0):
    """k=.1: vaso de mesa; k maior: planta de chao"""
    g=grp((x,y,z));g.scale=(k,)*3;cyl(.42,.7,vaso,(0,0,.35),g,.03);cyl(.37,.02,TE,(0,0,.69),g);random.seed(int(x*10)+int(y*7)+5)
    for i in range(n):folha(g,i*2.4,random.uniform(.7,1.45),random.uniform(1.0,2.1)*(1+al),random.uniform(.12,.2),FO if i%3 else FO2,.68)
def livros(x,y,z,rz,k=1):
    g=grp((x,y,z),(0,0,rz));h=0
    for i,(col,a,b,t) in enumerate((((.05,.15,.22),.23,.30,.028),((.68,.28,.12),.21,.27,.022),((.82,.79,.72),.18,.24,.02))[:3 if k==1 else 2]):rbox('lv',a,b,t,.003,mat('lv%d%f'%(i,x),col,.6),(0,0,h),.0015,g);rbox('pg',a-.006,b-.01,t-.007,.001,mat('pg%d%f'%(i,x),(.86,.83,.76),.8),(.005,0,h+.0035),0,g);h+=t
def caneca(x,y,z,rz,cor=(.72,.68,.6)):
    g=grp((x,y,z),(0,0,rz));m=mat('cer%f'%x,cor,.3,0,.4);o=prim('cylinder_add',m,radius=.04,depth=.09,vertices=64,location=(0,0,.045));o.parent=g
    import bmesh
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.z>.9],context='FACES_ONLY');bm.to_mesh(o.data);bm.free();s=o.modifiers.new('s','SOLIDIFY');s.thickness=.005;b=o.modifiers.new('b','BEVEL');b.width=.0018;b.segments=3;b.limit_method='ANGLE';bpy.ops.object.shade_auto_smooth()
    cyl(.035,.001,mat('cafe',(.045,.018,.006),.08,0,.5),(0,0,.078),g);o=prim('torus_add',m,major_radius=.024,minor_radius=.005,location=(.042,0,.046),rotation=(R(90),0,0));o.parent=g;bpy.ops.object.shade_smooth()
def controle(x,y,z,rz):
    g=grp((x,y,z),(0,0,rz));rbox('co',.044,.185,.014,.02,mat('ctl',(.025,.026,.03),.42),(0,0,0),.005,g);B=mat('bt',(.13,.135,.15),.5);cyl(.0145,.0022,B,(0,.03,.0148),g,.0006);cyl(.0075,.003,mat('b2',(.05,.052,.06),.4),(0,.03,.0152),g,.0005);cyl(.0048,.002,mat('vm',(.75,.05,.04),.4),(-.012,.077,.0146),g,.0005)
    for i in range(4):
        for j in range(3):cyl(.0042,.002,B,(-.012+j*.012,-.008-i*.0145,.0146),g,.0005)
def mesinha(x,y,h=.38,r=.44):
    cyl(r,.03,NOG,(x,y,h-.015),None,.006)
    for k in range(3):a=k*2.094+.5;o=cyl(.016,h-.03,NOG,(x+.72*r*math.cos(a),y+.72*r*math.sin(a),(h-.03)/2));o.rotation_euler=(R(8)*math.sin(a),-R(8)*math.cos(a),0)
def tapete(x,y,w,d):o=rbox('tp',w,d,.014,.03,TAP,(x,y,0),.005)
def abajur(x,y,h=1.55,e=9,cor=(1,.66,.36)):
    cyl(.14,.02,BOR,(x,y,.01),None,.004);cyl(.009,h,BOR,(x,y,h/2));m=mcort((.9,.78,.6),.6);o=prim('cone_add',m,radius1=.2,radius2=.14,depth=.26,vertices=64,location=(x,y,h),end_fill_type='NOTHING');bpy.ops.object.shade_smooth()
    if e:prim('uv_sphere_add',mat('lamp%f'%x,(0,0,0),1,emis=cor,es=e*22),radius=.035,location=(x,y,h))
def modulo(g,x0,x1,m,seed,enc=True,p=.92,prof=None):
    """assento de sofa entre x0 e x1; frente para +y"""
    w=x1-x0;xc=(x0+x1)/2;rbox('bs',w,p,.2,.03,m,(xc,0,.12),.02,g)
    dy=0 if enc else 0;o=alm((xc,.06,.40),(0,0,0),w/2*1.02,(p-.16)/2*1.02,.095,m,seed);o.parent=g
    if enc:o=alm((xc,-p/2+.27,.66),(76,0,0),w/2*1.01,.27,.10,m,seed+20);o.parent=g
def sofa(x,y,rz,n=3,lado=0,m=SOF):
    """reto: n lugares; lado=1 ou -1: sofa em L com a perna para a frente"""
    g=grp((x,y,0),(0,0,rz));u=.74;w=n*u
    for k in range(n):modulo(g,-w/2+k*u,-w/2+(k+1)*u,m,3+k)
    rbox('co',w+.36,.2,.66,.07,m,(0,-.44,.12),.05,g)
    for s in(-1,1):
        if s!=lado:rbox('br',.18,.98,.5,.07,m,(s*(w/2+.09),0,.12),.05,g)
    if lado:
        X=lado*(w/2-u/2)
        for k in range(2):
            y0=.46+k*u;rbox('bs2',.92,u,.2,.03,m,(lado*(w/2-.28),y0+u/2,.12),.02,g);o=alm((lado*(w/2-.36),y0+u/2,.40),(0,0,0),.39,u/2*1.02,.095,m,11+k);o.parent=g;o=alm((lado*(w/2-.02),y0+u/2,.66),(76,0,lado*90),u/2*1.0,.27,.10,m,31+k);o.parent=g
        rbox('co2',.2,2*u+1.0,.66,.07,m,(lado*(w/2+.10),.46+u-.5,.12),.05,g);rbox('br2',.98,.18,.5,.07,m,(lado*(w/2-.28),.46+2*u+.09,.12),.05,g)
    for a in(-1,1):
        for b in(-1,1):cyl(.018,.12,NOG,(a*(w/2-.05),b*.38,.06),g)
    return g
def quadro(x,z,w,h,k,y=2.19):
    g=grp((x,y,z),(90,0,0));rbox('mq',w,h,.025,.004,NOG,(0,0,0),.003,g);rbox('pp',w-.04,h-.04,.004,.002,mat('pp%d'%k,(.86,.83,.76),.9),(0,0,.023),0,g);random.seed(k)
    for i,(col,rr,dx,dy) in enumerate((((.62,.26,.12),.24,-.06,.1),((.08,.22,.28),.3,.05,-.12),((.82,.62,.3),.13,.12,.16)) if k==1 else (((.08,.22,.28),.2,.1,.2),((.82,.62,.3),.27,-.08,-.02),((.62,.26,.12),.16,.12,-.2))):cyl(min(w,h)*rr,.001*(i+1),mat('ar%d%d'%(k,i),col,.9),(dx*w,dy*h,.0275+i*.0006),g)
def sol(e,cor,az,el,ang=1.2):
    d=bpy.data.lights.new('sol','SUN');d.energy=e;d.color=cor;d.angle=R(ang);o=link(bpy.data.objects.new('sol',d));o.rotation_euler=Vector((math.cos(R(az))*math.cos(R(el)),math.sin(R(az))*math.cos(R(el)),-math.sin(R(el)))).to_track_quat('-Z','Y').to_euler()
def camera(loc,alvo,lens,f=4,foco=None,sx=0,sy=0):
    """lens em mm de sensor de 24 mm na vertical"""
    d=bpy.data.cameras.new('c');d.sensor_fit='VERTICAL';d.sensor_height=24;d.sensor_width=24*W/H;o=link(bpy.data.objects.new('c',d));o.location=loc;o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.camera=o;d.lens=lens;d.shift_x=sx;d.shift_y=sy;d.clip_start=.01
    d.dof.use_dof=True;d.dof.aperture_fstop=f;d.dof.aperture_blades=7;d.dof.focus_distance=(Vector(foco or alvo)-Vector(loc)).length
w_=bpy.data.worlds.new('w');S.world=w_;w_.use_nodes=True;bg=next(n for n in w_.node_tree.nodes if n.type=='BACKGROUND')
def mundo(c_,e):bg.inputs[0].default_value=(*c_,1);bg.inputs[1].default_value=e
EX=0
def dia(k=1):
    mundo((1,.97,.92),.55*k);sol(4.2*k,(1,.93,.82),28,33);luz((X0+.15,0,1.4),(1,0,.9),1.9,70*k,(.9,.95,1),2.0);luz((1.6,-3.2,2.5),(0,1,.8),1.6,26*k,(1,.95,.88))
def moveis():
    tapete(-.1,.25,2.9,1.9);rack();planta(-1.95,1.62,0,.40,34,TER_V,.15);livros(.98,1.95,.5,12);planta(-.98,1.98,.5,.13,22,BRA);mesinha(-.05,.35);livros(-.2,.42,.38,25,2);caneca(.2,.22,.38,-40);controle(.02,.12,.38,-62)
TER_V=mat('vt',(.55,.27,.15),.7)
if SHOT in('dia','noite','tarde'):
    I={'dia':('lago',2.6),'noite':('ceu',2.2),'tarde':('lago',2.2)}[SHOT];sala();moveis();tv(img=I[0],e=I[1],spec=.2 if not NOITE else .4)
    sofa(-.1,-1.25,0,3);o=alm((-.92,-1.12,.68),(68,0,14),.23,.21,.08,TER,41);o=alm((.85,-1.12,.68),(68,0,-16),.23,.21,.08,AZ if SHOT!='tarde' else CR,42)
    quadro(1.75,1.62,.5,.7,1);abajur(2.4,1.7,1.5,1.0 if NOITE else 0)
    if SHOT=='dia':dia()
    elif TARDE:mundo((1,.86,.72),.34);sol(5.5,(1,.62,.32),24,17);luz((X0+.15,0,1.4),(1,0,.9),1.9,42,(1,.78,.55),2.0);luz((1.6,-3.2,2.5),(0,1,.8),1.6,12,(1,.9,.8))
    else:mundo((.45,.52,.8),.10);luz((0,1.95,1.05),(0,-2,.7),1.3,14,(.62,.68,1),.7);luz((0,1.6,1.9),(0,2.2,1.0),1.5,5,(.55,.62,1),.3);EX=.75
    if MAC:
        if L:camera((-.95,-.75,1.12),(.08,2.1,.93),34,3.2,(0,2.1,1),sx=.05)
        else:camera((-.55,-1.0,1.12),(.0,2.1,.92),33,3.2,(0,2.1,1))
    elif L:camera((1.35,-3.3,1.66),(-.12,1.4,.95),34,5,(0,1.6,.9),sx=.05,sy=-.05)
    else:camera((.95,-4.3,1.7),(-.1,1.2,.88),31,5,(0,1.2,.9),sy=.0)
if SHOT in('reflexo','brilho'):
    sala(jan=(-3.3,-.5));moveis();dia(.9);f=SHOT=='brilho'
    tv(img='lago',e=3.0 if f else .42,ro=.13 if f else .05,spec=.12 if f else 1.0);quadro(1.75,1.62,.5,.7,1)
    prim('plane_add',mat('re',(0,0,0),1),size=.01,location=(9,9,9))
    if L:camera((1.55,-.25,1.12),(-.10,2.1,.96),33,3.5,(0,2.1,1),sx=.06)
    else:camera((1.35,-.75,1.15),(-.03,2.1,.93),33,3.5,(0,2.1,1))
if SHOT=='sofal':
    sala(frente=True,jan=(-.9,1.0));rack();tapete(-.1,-.35,2.7,2.0);sofa(-.1,-2.35,0,3,1);dia(1.0);luz((0,2.0,2.3),(0,-1.5,.4),2.0,45,(1,.95,.88));alm((-1.0,-2.2,.70),(70,0,10),.23,.22,.08,TER,41);alm((-.62,-2.18,.68),(64,0,-8),.21,.19,.07,CR,43);alm((.55,-2.2,.70),(70,0,-14),.23,.22,.08,AZ,42);alm((.80,-1.0,.66),(66,0,90),.22,.2,.08,CR,44)
    mesinha(-.35,-.55);livros(-.48,-.5,.38,25,2);caneca(-.12,-.68,.38,-40);controle(-.3,-.78,.38,70);planta(-2.15,-2.8,0,.40,34,TER_V,.15);quadro(-.55,1.62,.55,.75,1,-3.24-.03);quadro(.2,1.62,.55,.75,2,-3.27)
    for o in bpy.data.objects:
        if o.name.startswith('g') and o.type=='EMPTY' and abs(o.location.y+3.27)<.01:o.rotation_euler=(R(90),0,R(180));o.location.y=-3.38
    abajur(1.75,-3.05,1.6,0)
    if L:camera((-1.35,2.0,1.75),(.02,-1.9,.55),27,5,(0,-1.7,.6),sx=.05)
    else:camera((-1.0,2.1,1.85),(.12,-1.8,.55),27,5,(0,-1.7,.6))
if SHOT=='lado':
    sala();moveis();dia(.5);tv(img='lago',e=1.9,spec=.15)
    if MAC:camera((1.75,1.02,1.12),(.12,2.1,1.0),34,3.2,(.3,2.1,1),sx=.06)
    elif L:camera((2.35,.45,1.18),(-.05,2.1,.86),31,3.5,(.2,2.1,1),sx=.05)
    else:camera((2.2,.15,1.2),(.0,2.1,.88),33,3.5,(.2,2.1,1))
if SHOT in('parada','marca'):
    sala();moveis();dia(.55);tv(img='canal' if SHOT=='parada' else 'marca',e=1.5 if SHOT=='parada' else .95,spec=.12);quadro(1.75,1.62,.5,.7,1)
    if MAC:camera((.62,.55,1.18),(.40,2.1,1.12),32,2.8,(.4,2.1,1.1),sx=.04)
    elif L:camera((.75,-.65,1.12),(.02,2.1,.95),36,3.2,(0,2.1,1),sx=.07)
    else:camera((.5,-1.0,1.12),(.0,2.1,.93),33,3.2,(0,2.1,1))
if SHOT in('qled','mini','oled'):
    # maquete das camadas em cima de um aparador, na mesma sala
    X=PTV;sala(jan=(-.8,.8));dia(.55);luz((1.2,-1.6,2.4),(0,0,1),1.2,16,(1,.96,.9));rbox('ap',2.6,.95,.05,.03,CARV,(0,.35,.70),.006);planta(1.0,.62,.75,.15,26,TER_V,.1);livros(-1.02,.62,.75,18)
    for a in(-1.1,1.1):
        for b in(0,.7):cyl(.025,.7,NOG,(a,b,.35))
    VID=mat('vid',(.02,.022,.026),.3)
    def folhaP(x,y,img,e,esp=.012,w=.80,ro=.25,m=BOR):
        g=grp((x,y,.765),(90,0,-24));h=w*9/16;rbox('f',w,h,esp,.008,m,(0,h/2,0),.002,g);rbox('i',w-.022,h-.022,.0008,.004,timg(img,e,ro,.04 if SHOT=='oled' else .2),(0,h/2,esp),0,g)
        for s in(-1,1):rbox('p',.05,.018,.07,.004,ALU,(s*w*.34,-.006,-.028),.003,g)
    if SHOT=='qled':P=[(-.40,.56,'led_g',2.6,.02),(-.06,.33,'quant',1.35,.006),(.28,.10,'lago',1.35,.01)]
    if SHOT=='mini':P=[(-.27,.50,'led_m',3.0,.02),(.20,.14,'lua',1.5,.01)]
    if SHOT=='oled':P=[(.02,.28,'ceu',2.2,.005)]
    for x,y,i,e,t in P:folhaP(x,y,i,e,t,1.0 if SHOT=='oled' else .80)
    if SHOT=='oled' and not MAC:controle(.36,.02,.75,-50)
    if MAC:
        A={'qled':((-.62,-.75,1.12),(-.30,.42,1.0),40,(-.2,.40,1.0)),'mini':((-.75,-.6,1.12),(-.38,.5,1.0),40,(-.35,.45,1.0)),'oled':((-.34,-.42,1.0),(.02,.27,1.02),36,(.0,.27,1))}[SHOT]
        camera(A[0],A[1],A[2],2.8,A[3],sx=.05 if L else 0)
    elif L:camera((-.62,-1.75,1.42),(0,.30,.98),41 if SHOT!='oled' else 44,4,(0,.25,1),sx=.05)
    else:camera((-.55,-2.35,1.5),(-.03,.30,.98),39 if SHOT=='qled' else 45,4,(0,.25,1))
if SHOT=='pix':
    mundo((.5,.6,1),.05);g=grp((0,0,0),(90,0,0));rbox('i',1.6,.9,.01,.001,timg('pix',3.4,.2,.4),(0,0,0),0,g)
    if L:camera((-.36,-.62,.16),(-.12,0,.01),36,1.2,(-.22,0,.02),sx=.02)
    else:camera((-.30,-.70,.14),(-.02,0,.01),31,1.2,(-.18,0,.02))
if SHOT=='controle':
    sala();moveis();dia(.8);tv(img='lago',e=2.2,spec=.15);quadro(1.75,1.62,.5,.7,1)
    if L:camera((.42,-.52,.66),(-.02,.6,.56),36,1.7,(.02,.12,.4),sx=.06)
    else:camera((.34,-.72,.72),(.0,.6,.60),33,1.7,(.02,.12,.4))
S.view_settings.exposure=EX
import os
if os.environ.get('MOV'):
    # camera andando de verdade: MOV=n quadros, OUT e a pasta
    n=int(os.environ['MOV']);S.render.use_persistent_data=True;cam=S.camera;L1=cam.location.copy();A=Vector((-.12,1.4,.95)) if L else Vector((-.1,1.2,.88));A=A;F1=cam.data.dof.focus_distance;L0=L1+(Vector((.62,-.30,.22)) if L else Vector((.75,-.25,.25)));os.makedirs(OUT,exist_ok=True);S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
    for k in range(n):
        p=f'{OUT}/{k:03d}.jpg'
        if os.path.exists(p):continue
        u=k/(n-1);u=1-(1-u)**1.7;cam.location=L0.lerp(L1,u);cam.rotation_euler=(A-cam.location).to_track_quat('-Z','Y').to_euler();S.render.filepath=p;bpy.ops.render.render(write_still=True)
else:S.render.filepath=OUT;bpy.ops.render.render(write_still=True)
