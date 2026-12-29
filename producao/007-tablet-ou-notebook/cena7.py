import bpy,math,sys,random
from mathutils import Vector
OUT,W,H,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);SHOT=sys.argv[5];MAC=SHOT.endswith('_m');SHOT=SHOT.replace('_m','');L=len(sys.argv)>6
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.render.engine='CYCLES';c=S.cycles;c.samples=SPP;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6;c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.caustics_reflective=False;c.caustics_refractive=False
S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.render.image_settings.file_format='PNG'
def mat(n,col,rough=.5,metal=0,coat=0,emis=None,es=0,bump=0,scale=300,spec=.5):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.06
    if emis:b.inputs['Emission Color'].default_value=(*emis,1);b.inputs['Emission Strength'].default_value=es
    if bump:
        n1=t.nodes.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=scale;n1.inputs['Detail'].default_value=6;bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.002
        co=t.nodes.new('ShaderNodeTexCoord');t.links.new(co.outputs['Object'],n1.inputs['Vector']);t.links.new(n1.outputs['Fac'],bp.inputs['Height']);t.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
def wood():
    m=bpy.data.materials.new('mesa');m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');N=t.nodes.new;L=t.links.new
    co=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.5,8.5,1);w=N('ShaderNodeTexNoise');w.inputs['Scale'].default_value=2.2;w.inputs['Detail'].default_value=12;w.inputs['Roughness'].default_value=.62;w.inputs['Distortion'].default_value=.6
    r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.3;e[0].color=(.2,.105,.05,1);e[1].position=.72;e[1].color=(.52,.31,.16,1)
    L(co.outputs['Object'],mp.inputs['Vector']);L(mp.outputs['Vector'],w.inputs['Vector']);L(w.outputs['Fac'],r.inputs['Fac']);L(r.outputs['Color'],b.inputs['Base Color'])
    rr=N('ShaderNodeMapRange');rr.inputs['To Min'].default_value=.32;rr.inputs['To Max'].default_value=.52;L(w.outputs['Fac'],rr.inputs['Value']);L(rr.outputs['Result'],b.inputs['Roughness'])
    m2=N('ShaderNodeMapping');m2.inputs['Scale'].default_value=(9,190,1);f2=N('ShaderNodeTexNoise');f2.inputs['Scale'].default_value=1;f2.inputs['Detail'].default_value=8;L(co.outputs['Object'],m2.inputs['Vector']);L(m2.outputs['Vector'],f2.inputs['Vector'])
    r2=N('ShaderNodeValToRGB');q=r2.color_ramp.elements;q[0].position=.36;q[0].color=(.7,.66,.62,1);q[1].position=.56;q[1].color=(1,1,1,1);L(f2.outputs['Fac'],r2.inputs['Fac'])
    mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs['Factor'].default_value=1;cs=[i for i in mx.inputs if i.type=='RGBA'];L(r.outputs['Color'],cs[0]);L(r2.outputs['Color'],cs[1]);L(next(o for o in mx.outputs if o.type=='RGBA'),b.inputs['Base Color'])
    bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.18;bp.inputs['Distance'].default_value=.01;L(w.outputs['Fac'],bp.inputs['Height']);L(bp.outputs['Normal'],b.inputs['Normal']);return m
def rbox(n,sx,sy,sz,r,m,loc=(0,0,0),bev=.0,par=None):
    """placa de cantos arredondados no plano xy, com espessura sz e borda chanfrada"""
    import bmesh
    me=bpy.data.meshes.new(n);bm=bmesh.new();vs=[]
    for cx,cy,a0 in((sx/2-r,sy/2-r,0),(-sx/2+r,sy/2-r,90),(-sx/2+r,-sy/2+r,180),(sx/2-r,-sy/2+r,270)):
        for k in range(17):
            a=math.radians(a0+90*k/16);vs.append(bm.verts.new((cx+r*math.cos(a),cy+r*math.sin(a),0)))
    f=bm.faces.new(vs);ex=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,verts=[v for v in ex['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,0,sz));bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    o=bpy.data.objects.new(n,me);S.collection.objects.link(o);o.data.materials.append(m);o.location=loc
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=5;b.limit_method='ANGLE';b.angle_limit=math.radians(50)
    for p in me.polygons:p.use_smooth=len(p.vertices)<5
    if par:o.parent=par
    return o
def cyl(r,h,m,loc,par=None,bev=.0):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=96,location=loc);o=bpy.context.object;o.data.materials.append(m)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;b.limit_method='ANGLE'
    bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object,'shade_auto_smooth') else None
    if par:o.parent=par
    return o
def grp(loc=(0,0,0),rot=(0,0,0)):
    e=bpy.data.objects.new('g',None);S.collection.objects.link(e);e.location=loc;e.rotation_euler=[math.radians(a) for a in rot];return e
def tela(cols):
    m=bpy.data.materials.new('tela');m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');N=t.nodes.new;L=t.links.new
    b.inputs['Base Color'].default_value=(.002,.002,.003,1);b.inputs['Roughness'].default_value=.04;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.02
    co=N('ShaderNodeTexCoord');n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.0;n.inputs['Detail'].default_value=1;n.inputs['Distortion'].default_value=2.4;r=N('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.3;e[0].color=(*cols[0],1);e[1].position=.7;e[1].color=(*cols[2],1);x=e.new(.5);x.color=(*cols[1],1)
    L(co.outputs['Object'],n.inputs['Vector']);L(n.outputs['Fac'],r.inputs['Fac']);L(r.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.95;return m
ALU=mat('alu',(.55,.57,.6),.28,1);PRETO=mat('preto',(.004,.004,.005),.12,0,1);LENTE=mat('lente',(.002,.003,.008),.03,0,1)

# ---- melhoria do 007: marcas de uso (dedo, risco, poeira) nas superficies
def gasto(m,esc=2.2,rmin=.06,rmax=.34,po=.5,dens=26):
    t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');N=t.nodes.new;K=t.links.new;co=N('ShaderNodeTexCoord')
    n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=esc;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.68;n.inputs['Distortion'].default_value=.9;K(co.outputs['Object'],n.inputs['Vector'])
    mr=N('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.42;mr.inputs['From Max'].default_value=.68;mr.inputs['To Min'].default_value=rmin;mr.inputs['To Max'].default_value=rmax;K(n.outputs['Fac'],mr.inputs['Value'])
    v=N('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=dens;K(co.outputs['Object'],v.inputs['Vector'])
    n2=N('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.7;K(co.outputs['Object'],n2.inputs['Vector'])
    th=N('ShaderNodeMath');th.operation='MULTIPLY';th.inputs[1].default_value=.13;K(n2.outputs['Fac'],th.inputs[0])
    lt=N('ShaderNodeMath');lt.operation='LESS_THAN';K(v.outputs['Distance'],lt.inputs[0]);K(th.outputs[0],lt.inputs[1])
    f=N('ShaderNodeMath');f.operation='MULTIPLY';f.inputs[1].default_value=po;K(lt.outputs[0],f.inputs[0])
    mx=N('ShaderNodeMix');mx.data_type='RGBA';cs=[i for i in mx.inputs if i.type=='RGBA'];ro=[o for o in mx.outputs if o.type=='RGBA'][0]
    bc=b.inputs['Base Color'];l=bc.links[0].from_socket if bc.links else None;cs[0].default_value=bc.default_value
    if l:K(l,cs[0])
    cs[1].default_value=(.62,.6,.56,1);K(f.outputs[0],mx.inputs['Factor']);K(ro,bc)
    ad=N('ShaderNodeMath');ad.operation='ADD';K(f.outputs[0],ad.inputs[0]);K(mr.outputs['Result'],ad.inputs[1]);K(ad.outputs[0],b.inputs['Roughness']);return m
ALU=gasto(mat('alu',(.55,.57,.6),.28,1),1.3,.27,.36,.3,22);PRETO=gasto(mat('preto',(.006,.006,.008),.12,0,0),2,.07,.4,.55,30);LENTE=mat('lente',(.002,.003,.008),.03,0,1)
CINZA=gasto(mat('cinza',(.07,.075,.09),.4,.6),1.6,.34,.55,.4,22);TEC=mat('tec',(.03,.032,.037),.55,bump=.05,scale=60);PANO=mat('pano',(.13,.15,.19),.92,bump=.5,scale=90)
def luz(loc,alvo,size,e,col=(1,1,1),sy=None):
    d=bpy.data.lights.new('a','AREA');d.shape='RECTANGLE';d.size=size;d.size_y=sy or size;d.energy=e;d.color=col;o=bpy.data.objects.new('a',d);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o

def tela_img(path,e=1.0):
    m=bpy.data.materials.new('ti');m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(.004,.004,.005,1)
    co=t.nodes.new('ShaderNodeTexCoord');im=t.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(path);im.extension='EXTEND';t.links.new(co.outputs['Generated'],im.inputs['Vector']);t.links.new(im.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=e
    return gasto(m,2.4,.05,.34,.4,30)
TL='/home/claude/r/tl/'
def teclas(g,w,y0,cols=14,lin=5,z=.0,m=TEC,p=.215,e=.045):
    pp=w/cols
    for l in range(lin):
        for c in range(cols):
            if l==lin-1 and 4<=c<=8:
                if c==6:rbox('tc',pp*5-.03,p-.03,e,.025,m,(0-w/2+pp*6.5,y0-l*p,z),.01,g)
                continue
            rbox('tc',pp-.03,p-.03,e,.025,m,(-w/2+pp*(c+.5),y0-l*p,z),.01,g)
def notebook(loc,rz,img,ang=112,metal=ALU,e=1.0,W_=3.4,D_=2.35,tenda=False):
    g=grp(loc,(0,0,rz));b=g
    rbox('base',W_,D_,.1,.12,metal,(0,0,.02),.025,b);rbox('poco',W_-.42,1.13,.004,.05,mat('poco',(.02,.02,.024),.6),(0,.42,.1185),0,b);teclas(b,W_-.5,.86,z=.115)
    rbox('pad',1.25,.72,.004,.05,metal,(0,-.68,.1195),.002,b);rbox('padl',1.27,.74,.002,.055,CINZA,(0,-.68,.1192),0,b)
    cyl(.045,W_*.72,CINZA,(0,D_/2-.01,.12),b).rotation_euler=(0,math.radians(90),0)
    t=grp((0,D_/2,.135),(180-ang,0,0));t.parent=b
    rbox('tampa',W_,D_-.02,.055,.12,metal,(0,D_/2-.01,-.04),.018,t);rbox('vd',W_-.03,D_-.05,.004,.11,PRETO,(0,D_/2-.01,.0145),0,t);h=(W_-.16)/1.6
    rbox('t',W_-.16,h,.002,.05,tela_img(TL+img,e),(0,D_/2+.005,.0195),0,t);cyl(.012,.002,LENTE,(0,D_-.065,.02),t);return g
def tablet(img,w=2.55,h=1.75,e=1.0,par=None,loc=(0,0,0),rot=(0,0,0),metal=CINZA):
    g=grp(loc,rot);g.parent=par;rbox('corpo',w,h,.07,.13,metal,(0,0,0),.022,g);rbox('vd',w-.03,h-.03,.004,.12,PRETO,(0,0,.0695),.001,g);rbox('t',w-.19,h-.19,.002,.05,tela_img(TL+img,e),(0,0,.074),0,g);cyl(.014,.002,LENTE,(0,h/2-.05,.0745),g);return g
def suporte(loc,rz,img,inc=72,**k):
    """tablet em pe num suporte simples"""
    g=grp(loc,(0,0,rz));rbox('pe',.95,.95,.05,.12,ALU,(0,.32,0),.015,g);rbox('labio',.95,.12,.12,.04,ALU,(0,-.12,.0),.015,g)
    q=grp((0,-.02,.09),(inc,0,0));q.parent=g;h=k.get('h',1.75);tablet(img,par=q,loc=(0,h/2,0),**k);rbox('enc',.8,1.0,.04,.1,ALU,(0,.52,-.05),.012,q);return g
BR=gasto(mat('branco',(.86,.87,.89),.3),2,.24,.4,.12,20)
def caneta(loc,rot):
    g=grp(loc,rot);o=cyl(.047,1.45,BR,(0,0,0),g,.01);bpy.ops.mesh.primitive_cone_add(radius1=.007,radius2=.047,depth=.17,vertices=64,location=(0,0,-.81));c_=bpy.context.object;c_.data.materials.append(mat('pt',(.75,.76,.8),.4));c_.parent=g;bpy.ops.object.shade_smooth();cyl(.0478,.02,CINZA,(0,0,-.66),g);return g
def caneca(x,y,rz,cor=(.1,.23,.5)):
    g=grp((x,y,0),(0,0,rz));m=gasto(mat('cer',cor,.25,0,.4),1.5,.18,.36,.15,14);bpy.ops.mesh.primitive_cylinder_add(radius=.4,depth=.92,vertices=96,location=(0,0,.46),end_fill_type='NGON');o=bpy.context.object;o.data.materials.append(m);o.parent=g
    import bmesh
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.normal.z>.9],context='FACES_ONLY');bm.to_mesh(o.data);bm.free();s_=o.modifiers.new('s','SOLIDIFY');s_.thickness=.05;b_=o.modifiers.new('b','BEVEL');b_.width=.018;b_.segments=4;b_.limit_method='ANGLE'
    bpy.ops.object.shade_auto_smooth();cyl(.345,.01,mat('cafe',(.045,.018,.006),.08,0,.5),(0,0,.8),g)
    bpy.ops.mesh.primitive_torus_add(major_radius=.24,minor_radius=.052,major_segments=64,minor_segments=20,location=(.42,0,.47),rotation=(math.radians(90),0,0));o=bpy.context.object;o.data.materials.append(m);o.parent=g;bpy.ops.object.shade_smooth();return g
def almofada(loc,rot,sx,sy,sz,m,seed=1):
    n=70;V=[];F=[];f=lambda u:max(0,1-abs(u)**3.2)**.5
    for s_ in(1,-1):
        for a in range(n+1):
            for b in range(n+1):
                u,v=2*a/n-1,2*b/n-1;k=1-.07*(1-abs(u))*0-.06*(v*v)*(1-u*u)*0;V.append((u*sx*(1-.05*(1-v*v)*abs(u)),v*sy*(1-.05*(1-u*u)*abs(v)),s_*sz*(f(u)*f(v)+.02)))
    N_=(n+1)**2
    for q in(0,1):
        for a in range(n):
            for b in range(n):
                i=q*N_+a*(n+1)+b;c_=(i,i+n+1,i+n+2,i+1);F.append(c_ if q==0 else c_[::-1])
    me=bpy.data.meshes.new('al');me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new('al',me);S.collection.objects.link(o);o.data.materials.append(m);o.location=loc;o.rotation_euler=[math.radians(a) for a in rot]
    for p_ in me.polygons:p_.use_smooth=True
    tx=bpy.data.textures.new('am%d'%seed,'CLOUDS');tx.noise_scale=.55;d=o.modifiers.new('d','DISPLACE');d.texture=tx;d.strength=.11;d.texture_coords='LOCAL';return o
KV=.72
def camera(loc,alvo,lens=60,f=.5,foco=None,sx=.1,kv=KV,sy=.0,vy=.06,vx=0):
    d=bpy.data.cameras.new('c');d.sensor_fit='VERTICAL';d.sensor_height=36;o=bpy.data.objects.new('c',d);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.camera=o
    d.lens=lens*(1 if MAC else 1.12) if L else lens*kv*{'duo':1.14,'caneta':1.1,'conv':1.1}.get(SHOT,1.2);d.shift_x=sx if L else vx;d.shift_y=sy if L else vy
    d.dof.use_dof=True;d.dof.aperture_fstop=f*(1 if L else kv);d.dof.aperture_blades=7;d.dof.focus_distance=(Vector(foco or alvo)-Vector(loc)).length
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.95,.9,.82,1);bg.inputs[1].default_value=.5
SOFA=SHOT=='ler'
if not SOFA:
    rbox('mesa',11,7.4,.3,.12,gasto(wood(),1.1,.3,.55,.35,16),(0,-.3,-.3),.05);bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,-7));bpy.context.object.data.materials.append(mat('chao',(.3,.27,.24),.7))
PAR={'cad':(.33,.42,.46),'tabnao':(.33,.42,.46),'conv':(.58,.42,.33),'tabtec':(.6,.58,.52)}.get(SHOT,(.62,.56,.47))
bpy.ops.mesh.primitive_plane_add(size=70,location=(0,9 if not SOFA else 6,5),rotation=(math.radians(90),0,0));PM=mat('parede',PAR,.9,bump=.05,scale=8);bpy.context.object.data.materials.append(PM)
if SHOT=='conv':
    bpy.ops.mesh.primitive_plane_add(size=70,location=(15,0,5),rotation=(math.radians(90),0,math.radians(90)));bpy.context.object.data.materials.append(PM)
FO=mat('folha',(.05,.2,.045),.42,0,.2);FO2=mat('folha2',(.1,.3,.06),.42,0,.2);VA=mat('vaso',(.86,.84,.8),.55,bump=.04);TE=mat('terra',(.05,.03,.02),.95)
def folha(par,ang,inc,comp,larg,m,h):
    V=[];F=[];n=9
    for a in range(n):
        u=a/(n-1);w=larg*math.sin(math.pi*min(1,u*.96+.04))**.8;rr=comp*u;zz=rr*math.sin(inc)-.55*comp*u*u;xx=rr*math.cos(inc)
        for q in(-1,0,1):V.append((xx,q*w,h+zz+abs(q)*w*.35))
    for a in range(n-1):
        for q in(0,1):F.append((a*3+q,a*3+q+1,a*3+q+4,a*3+q+3))
    me=bpy.data.meshes.new('f');me.from_pydata(V,[],F);me.update();o=bpy.data.objects.new('f',me);S.collection.objects.link(o);o.data.materials.append(m);o.rotation_euler=(0,0,ang);o.parent=par
    for p_ in me.polygons:p_.use_smooth=True
    b=o.modifiers.new('s','SUBSURF');b.levels=b.render_levels=2;b=o.modifiers.new('e','SOLIDIFY');b.thickness=.004
def planta(x,y,e=1):
    g=grp((x,y,0));g.scale=(e,e,e);cyl(.26,.42,VA,(0,0,.21),g,.02);cyl(.225,.02,TE,(0,0,.42),g);random.seed(int(x*10)+5)
    for k in range(26):folha(g,k*2.4,random.uniform(.55,1.35),random.uniform(.5,.95),random.uniform(.06,.1),FO if k%3 else FO2,.42)
def livros(x,y,rz):
    g=grp((x,y,0),(0,0,rz));z=0
    for k,(c,a,b,h) in enumerate(((.05,.13,.35),(.75,.32,.12),(.85,.83,.78)) and (((.05,.13,.35),1.0,1.4,.13),((.72,.3,.12),.92,1.3,.1),((.84,.82,.77),.8,1.15,.09))):
        rbox('lv',a,b,h,.015,mat('lv%d'%k,c,.6),(0,0,z),.006,g);rbox('pg',a-.02,b-.03,h-.03,.004,mat('pg%d'%k,(.88,.85,.78),.8),(.018,0,z+.015),0,g);z+=h
def cabo_c(P,raio=.022):
    cu=bpy.data.curves.new('cb','CURVE');cu.dimensions='3D';cu.bevel_depth=raio;cu.bevel_resolution=6;sp=cu.splines.new('NURBS');sp.points.add(len(P)-1)
    for q,v in zip(sp.points,P):q.co=(*v,1)
    sp.use_endpoint_u=True;sp.order_u=4;o=bpy.data.objects.new('cb',cu);S.collection.objects.link(o);cu.materials.append(CAB);return o

CAB=mat('cabo',(.88,.88,.9),.42)
def janela(xs=(-4.4,-2.6),y=8.9,z=3.6,e=3):
    WI=mat('jan',(.8,.9,1),.5,emis=(.78,.9,1),es=e);MO=mat('moldura',(.85,.84,.8),.5)
    for wx in xs:
        bpy.ops.mesh.primitive_plane_add(size=1,location=(wx,y,z),rotation=(math.radians(90),0,0));o=bpy.context.object;o.scale=(1.6,3.6,1);o.data.materials.append(WI);rbox('mo',.08,.08,3.6,.02,MO,(wx,y-.08,z-1.8),0);rbox('mo',1.6,.08,.08,.02,MO,(wx,y-.08,z),0)
def luminaria(x,y,h=2.6):
    cyl(.4,.05,CINZA,(x,y,.025));cyl(.03,h,CINZA,(x,y,h/2));m=mat('cup',(.9,.78,.6),.8,emis=(1,.7,.38),es=2.6);bpy.ops.mesh.primitive_cone_add(radius1=.62,radius2=.4,depth=.75,vertices=64,location=(x,y,h),end_fill_type='NOTHING');o=bpy.context.object;o.data.materials.append(m);bpy.ops.object.shade_smooth()
def quadro(x,z,w_,h_,cor,y=8.85):
    rbox('q',w_,h_,.08,.01,mat('qm',(.12,.09,.06),.5),(x,y,z),.01).rotation_euler=(math.radians(90),0,0);o=rbox('q2',w_-.3,h_-.3,.02,.01,mat('q'+str(x),cor,.8),(x,y-.09,z),0);o.rotation_euler=(math.radians(90),0,0)
def ltz(k=1,a=1):
    luz((-4.8,1.0,3.9),(0,.4,.3),2.4,340*k,(1,.94,.85),1.8);luz((3.8,-2.2,4.0),(0,.4,.3),2.6,75*k,(.8,.88,1),2.4);luz((1.5,5.2,3.8),(0,.4,.6),2.6,80*a,(1,.95,.9),.8)
if SHOT=='duo':
    ltz();janela();planta(-3.0,3.0,1.5);livros(3.3,2.8,-18);quadro(2.6,4.2,1.7,2.2,(.15,.35,.5));quadro(4.7,4.4,1.3,1.6,(.8,.42,.2));caneca(3.0,.35,40)
    notebook((-1.0,.75,0),12,'doc.png');suporte((1.55,.1,0),-16,'video.png')
    camera((.35,-8.6,2.9),(.25,.4,.95),62,.55,(.6,.2,1.0),sx=.10,kv=.68)
if SHOT=='nb':
    ltz();janela((2.6,4.4));planta(2.9,3.2,1.45);livros(-2.9,1.6,24);caneca(2.35,.0,-30,(.75,.3,.14))
    notebook((0,.3,0),-17,'doc.png')
    if MAC:camera((-1.9,-3.3,2.0),(-.15,-.05,.28),62,.32,(-.35,.1,.2),sx=.1)
    else:camera((-1.5,-6.6,3.1),(.05,.45,.95),58,.42,(0,1.0,1.0),sx=.13,kv=.74)
if SHOT=='tabtec':
    ltz();janela((-3.8,-2.0));livros(2.9,2.4,-24);planta(-2.9,2.6,1.3);caneca(-2.2,.5,150,(.8,.78,.72))
    g=grp((0,.2,0),(0,0,14));rbox('capa',2.6,1.5,.05,.1,PANO,(0,-.42,0),.015,g);teclas(g,2.3,.12,cols=13,z=.05,m=mat('tk2',(.2,.22,.27),.6),p=.19,e=.03);rbox('capa2',2.6,1.75,.05,.1,PANO,(0,1.27,0),.015,g)
    q=grp((0,.44,.05),(66,0,0));q.parent=g;tablet('split.png',par=q,loc=(0,.9,0));rbox('apoio',2.3,1.0,.03,.05,PANO,(0,.6,-.05),.01,q)
    if MAC:camera((-.7,-2.6,2.0),(-.45,.72,.98),62,.3,(-.55,.8,1.0),sx=.12)
    else:camera((1.2,-6.0,2.9),(0,.3,.72),62,.4,(0,.75,.9),sx=.13,kv=.78)
if SHOT=='cad':
    ltz(.8);janela((-4.6,-2.8));luminaria(3.6,4.2,3.2);livros(3.0,1.7,-30);caneca(-2.6,.2,160,(.13,.13,.15));quadro(1.2,4.6,2.2,1.5,(.75,.7,.6))
    r=rbox('regua',2.2,.26,.02,.01,mat('rg',(.86,.68,.36),.45),(-2.35,-1.15,0),.004);r.rotation_euler=(0,0,math.radians(38))
    for k in range(21):o=rbox('tr',.008,.07 if k%5 else .13,.001,.001,PRETO,(0,0,0),0);o.parent=r;o.location=(-1+k*.1,.09 if k%5 else .06,.0205)
    notebook((0,.3,0),14,'cad.png',metal=CINZA)
    if MAC:camera((-.5,-3.0,2.3),(-.2,1.2,1.3),62,.32,(-.3,1.4,1.3),sx=.1)
    else:camera((1.6,-6.8,2.7),(0,.45,.98),58,.42,(0,1.1,1.1),sx=.13,kv=.74)
if SHOT=='tabnao':
    ltz(.8);janela((-4.2,-2.4));livros(-2.7,2.2,20);planta(3.0,3.4,1.4);luminaria(-4.0,5.0,3.4)
    suporte((0,.3,0),-12,'nao.png');caneta((.9,-.85,.05),(90,0,62))
    camera((-1.2,-6.0,2.0),(0,.3,.85),62,.38,(0,.35,.95),sx=.13,kv=.86)
if SHOT=='ler':
    TS=mat('ts',(.42,.45,.5),.95,bump=.5,scale=60);MA=mat('ma',(.72,.42,.2),.95,bump=.9,scale=26);AL1=mat('al1',(.83,.8,.73),.95,bump=.5,scale=70);AL2=mat('al2',(.1,.27,.36),.95,bump=.5,scale=70)
    almofada((0,.4,-.45),(0,0,0),4.8,2.9,.75,TS,1);almofada((-1.7,3.1,1.3),(74,0,4),2.6,1.7,.55,TS,2);almofada((3.2,3.1,1.3),(74,0,-4),2.5,1.7,.55,TS,3)
    almofada((-.1,1.95,.95),(58,0,6),1.35,1.05,.42,AL1,4);almofada((1.95,2.05,1.0),(62,8,-16),1.1,.95,.38,AL2,5);almofada((-2.2,-.2,.34),(0,0,20),1.5,1.5,.18,MA,6);almofada((-1.7,-.9,.42),(4,3,-12),1.3,.9,.14,MA,7)
    luz((-4.6,-.5,4.4),(0,.8,.6),2.4,300,(1,.88,.72),1.8);luz((3.8,-2.6,3.8),(0,.6,.5),2.6,60,(.75,.85,1),2.2);luminaria(-4.2,4.6,4.4);quadro(2.3,5.3,2.2,1.6,(.2,.38,.4),5.85)
    tablet('livro.png' ,1.75,2.52,.95,None,(.1,.74,1.33),(52,0,6))
    if MAC:camera((-1.0,-2.7,2.9),(.05,.8,1.5),62,.34,(.05,.75,1.5),sx=.1)
    else:camera((.3,-5.9,3.6),(.1,.7,1.3),62,.4,(.12,.7,1.5),sx=.13,kv=.82)
if SHOT=='caneta':
    ltz();livros(-2.7,2.0,16);planta(2.6,2.7,1.2);caneca(2.3,1.0,20,(.75,.3,.14))
    g=tablet('pdf.png',2.9,2.0,1.0,None,(0,.25,.0),(0,0,-10));caneta((1.02,-.12,.128),(90,0,-28))
    if MAC:camera((-.1,-2.3,2.0),(.4,.15,.08),62,.5,(.5,.25,.08),sx=.12)
    else:camera((-.2,-4.1,4.2),(0,.3,.05),62,.4,(0,.4,.05),sx=.13,kv=.8)
if SHOT=='kit':
    ltz(1.05);planta(-3.0,2.6,1.0);caneca(2.9,1.8,30)
    tablet('fundo.png',2.55,1.75,.9,None,(-.75,1.15,.0),(0,0,5));g=grp((-.65,-.75,0),(0,0,3));rbox('capa',2.55,1.25,.05,.1,PANO,(0,0,0),.015,g);teclas(g,2.3,.42,cols=13,z=.05,m=mat('tk2',(.2,.22,.27),.6),p=.205,e=.03);caneta((1.12,.25,.05),(90,0,176))
    camera((.0,-3.4,6.6),(-.2,.2,.0),60,.7,(-.4,.3,.05),sx=.12,kv=.78)
if SHOT=='conv':
    ltz(.95);janela((2.8,4.6));planta(-3.1,3.0,1.45);livros(3.1,2.0,-22);quadro(-1.4,4.7,1.9,1.9,(.16,.26,.32))
    # tenda: base e tela formando um V invertido
    g=grp((0,.35,0),(0,0,-15));H_=2.3;an=66
    a=grp((0,-math.cos(math.radians(an))*H_,.02),(an,0,0));a.parent=g
    rbox('tampa',3.4,H_,.055,.12,CINZA,(0,H_/2,-.05),.018,a);rbox('vd',3.37,H_-.03,.004,.11,PRETO,(0,H_/2,.0045),0,a);q=grp((0,H_/2,.0095),(0,0,180));q.parent=a;q.rotation_euler=(0,0,0);rbox('t',3.24,2.03,.002,.05,tela_img(TL+'video.png',1.0),(0,0,0),0,q)
    b=grp((0,math.cos(math.radians(an))*H_,.02),(180-an,0,0));b.parent=g;rbox('base',3.4,H_,.1,.12,CINZA,(0,H_/2,.0),.025,b)
    for x in(-1.1,1.1):cyl(.055,.5,ALU,(x,0,math.sin(math.radians(an))*H_-.01),g,.01).rotation_euler=(0,math.radians(90),0)
    if MAC:camera((-5.6,-2.6,1.7),(-.2,.3,1.1),62,.5,(-.7,.0,1.2),sx=.1)
    else:camera((-4.6,-5.6,2.3),(0,.15,.95),58,.5,(-.3,-.2,1.1),sx=.12,kv=.8)
S.view_settings.exposure=0;S.render.filepath=OUT;bpy.ops.render.render(write_still=True)
