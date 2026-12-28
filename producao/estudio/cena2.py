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
def fone(g,sx=.75,sy=1.6,frame=ALU,back=None,cols=((.01,.03,.2),(.05,.25,.9),(.5,.8,1)),lado='tela',cam=2):
    rbox('corpo',sx,sy,.085,.1,frame,(0,0,0),.018,g)
    if lado=='tela':
        rbox('vidro',sx-.022,sy-.022,.006,.09,PRETO,(0,0,.083),.002,g);rbox('t',sx-.06,sy-.06,.002,.075,tela(cols),(0,0,.0885),0,g);cyl(.017,.002,PRETO,(0,sy/2-.085,.0915),g)
    else:
        rbox('tras',sx-.02,sy-.02,.008,.092,back,(0,0,.082),.004,g)
        if cam==2:
            rbox('ilha',.3,.52,.022,.1,back,(-sx/2+.21,sy/2-.33,.088),.008,g);P=[(-sx/2+.21,sy/2-.2,.085),(-sx/2+.21,sy/2-.45,.085)]
        else:
            rbox('ilha',.5,.42,.022,.1,back,(-sx/2+.31,sy/2-.28,.088),.008,g);P=[(-sx/2+.2,sy/2-.28,.095),(-sx/2+.42,sy/2-.28,.07)]
        for x,y,r in P:
            cyl(r,.03,ALU,(x,y,.115),g,.004);cyl(r*.84,.004,LENTE,(x,y,.1315),g);cyl(r*.4,.004,mat('l2',(.02,.03,.09),.05,0,1),(x,y,.1335),g)
def luz(loc,alvo,size,e,col=(1,1,1),sy=None):
    d=bpy.data.lights.new('a','AREA');d.shape='RECTANGLE';d.size=size;d.size_y=sy or size;d.energy=e;d.color=col;o=bpy.data.objects.new('a',d);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o
def camera(loc,alvo,lens=60,f=4,foco=None):
    d=bpy.data.cameras.new('c');d.lens=lens;d.sensor_fit='VERTICAL';d.sensor_height=36;o=bpy.data.objects.new('c',d);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.camera=o
    if MAC:d.lens=lens;d.shift_x=.1
    elif L:d.lens=lens*{'caixa':1.25,'tampa':1.25,'dupla':1.5,'perto':1.15,'cameras':1.3,'carga':1.2}[SHOT];d.shift_x=.13;d.shift_y=0
    d.dof.use_dof=True;d.dof.aperture_fstop=f;d.dof.focus_distance=(Vector(foco or alvo)-Vector(loc)).length
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;bg=next(n for n in w.node_tree.nodes if n.type=='BACKGROUND');bg.inputs[0].default_value=(.95,.9,.82,1);bg.inputs[1].default_value=.55
# mesa e fundo
bpy.ops.mesh.primitive_plane_add(size=14,location=(0,2,0));bpy.context.object.data.materials.append(wood())
bpy.ops.mesh.primitive_plane_add(size=22,location=(0,7.5,5),rotation=(math.radians(90),0,0));bpy.context.object.data.materials.append(mat('parede',(.62,.56,.47),.9,bump=.05,scale=8))
luz((-4.6,1.2,3.6),(0,.4,.1),2.6,330,(1,.95,.86),2.0);luz((3.4,-1.5,3.6),(0,.4,.2),2.4,70,(.8,.88,1),2.4);luz((0,4.2,3.4),(0,.4,.2),2.6,60 if SHOT in('dupla','perto','cameras') else .001,(1,.97,.93),.7)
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
def teclado(x,y,rz):
    g=grp((x,y,0),(0,0,rz));rbox('base',2.3,.95,.07,.06,mat('tb',(.78,.78,.8),.4),(0,0,0),.012,g);T1=mat('t1',(.9,.9,.9),.5);T2=mat('t2',(.12,.3,.75),.5);T3=mat('t3',(.35,.37,.42),.5)
    for l in range(5):
        for c in range(14):rbox('tc',.138,.15,.06,.025,T2 if (l,c) in((0,0),(2,13)) else T3 if c in(0,13) else T1,(-1.02+c*.157,.34-l*.17,.07),.012,g)
if SHOT in('caixa','cameras','carga'):planta(-1.95,2.15,1.05);teclado(2.25,1.95,-14);livros(-2.25,-.25,16)
if SHOT in('dupla','perto'):
    planta(-2.6,2.6,1.35);livros(2.2,2.4,-20)
    WI=bpy.data.materials.new('jan');WI.use_nodes=True;bb=next(x for x in WI.node_tree.nodes if x.type=='BSDF_PRINCIPLED');bb.inputs['Emission Color'].default_value=(.75,.9,1,1);bb.inputs['Emission Strength'].default_value=2.2
    for wx in(-3.4,-1.9):
        bpy.ops.mesh.primitive_plane_add(size=1,location=(wx,7.4,3.3),rotation=(math.radians(90),0,0));o=bpy.context.object;o.scale=(1.35,3.4,1);o.data.materials.append(WI)
AZUL=mat('azul',(.012,.05,.22),.32,.35,.6);VERDE=mat('verde',(.16,.3,.26),.35,.2,.6);GRAF=mat('graf',(.03,.032,.038),.3,.5,.5)
random.seed(3)

def tela_img(path):
    m=bpy.data.materials.new('ti');m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(.002,.002,.003,1);b.inputs['Roughness'].default_value=.05
    co=t.nodes.new('ShaderNodeTexCoord');im=t.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(path);t.links.new(co.outputs['Generated'],im.inputs['Vector']);t.links.new(im.outputs['Color'],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.1;return m
def troca(g,m):
    for o in g.children:
        if o.name.split('.')[0]=='t':o.data.materials.clear();o.data.materials.append(m)
def cabo_c(P,raio=.022):
    cu=bpy.data.curves.new('cb','CURVE');cu.dimensions='3D';cu.bevel_depth=raio;cu.bevel_resolution=6;sp=cu.splines.new('NURBS');sp.points.add(len(P)-1)
    for q,v in zip(sp.points,P):q.co=(*v,1)
    sp.use_endpoint_u=True;sp.order_u=4;o=bpy.data.objects.new('cb',cu);S.collection.objects.link(o);cu.materials.append(CAB);return o
CAB=mat('cabo',(.88,.88,.9),.42);CX=mat('cx',(.84,.85,.88),.6,bump=.05,scale=500);IN=mat('in',(.7,.71,.75),.8,bump=.05)
if SHOT in('caixa','tampa'):
    g=grp((0,.3,0),(0,0,-12));sx,sy,h,t=1.02,1.94,.34,.035
    rbox('f',sx,sy,.03,.01,IN,(0,0,0),0,g)
    for a,b,x,y in((sx,t,0,sy/2-t/2),(sx,t,0,-sy/2+t/2)):rbox('p',a,b,h,.004,CX,(x,y,0),.003,g)
    for x in(-sx/2+t/2,sx/2-t/2):rbox('p',t,sy-2*t+.004,h-.0015,.002,CX,(x,0,0),0,g)
    rbox('berco',sx-.085,sy-.085,.16,.02,IN,(0,0,.03),.004,g)
    p=grp((0,0,.19));p.parent=g;fone(p,frame=ALU)
    camera((.95,-4.3,4.1),(0,.36,.12),62,4,(0,.1,.25))
    if SHOT=='tampa':
        base=[o for o in S.collection.all_objects if o.type in('MESH','CURVE')]
        for o in base:o.hide_render=True
        T=grp((0,.3,0),(0,0,-12));l=rbox('tampa',sx+.05,sy+.05,.4,.02,CX,(0,0,.0),.008,T)
        em=rbox('marca',.3,.03,.001,.015,mat('mk',(.1,.2,.75),.4),(0,0,.4),0,T);S.render.film_transparent=True;S.render.image_settings.color_mode='RGBA'
if SHOT in('dupla','perto'):
    a=grp((-.5,.55,.8),(80,0,10));fone(a,frame=ALU,cols=((.02,.01,.12),(.3,.07,.62),(.9,.38,.3)));b=grp((.5,.45,.835),(80,0,-10));fone(b,.79,1.68,frame=GRAF,cols=((.0,.05,.09),(.02,.36,.46),(.55,.85,.7)))
    if SHOT=='dupla':camera((0,-6.4,1.75),(0,.5,.92),60,2.0,(0,.35,.9))
    else:camera((-1.7,-3.4,1.25),(-.42,.5,1.0),60,2.8,(-.5,.45,1.0))
if SHOT=='cameras':
    a=grp((-.5,.55,.0),(0,0,10));fone(a,frame=ALU,back=AZUL,lado='tras',cam=2);b=grp((.5,.45,.0),(0,0,-10));fone(b,.79,1.68,frame=GRAF,back=VERDE,lado='tras',cam=3)
    camera((-1.5,-1.0,1.5),(-.45,1.0,.1),62,2.2,(-.6,1.12,.12)) if MAC else camera((.1,-3.2,3.9),(0,.62,.05),54,3.5,(0,.95,.12))
if SHOT=='carga':
    a=grp((-.5,.5,0),(0,0,8));fone(a,frame=ALU);troca(a,tela_img('/home/claude/r/bat.png'));b=grp((.52,.42,0),(0,0,-8));fone(b,.79,1.68,frame=GRAF);troca(b,tela_img('/home/claude/r/bat.png'))
    for x,y,rz in((-.5+.8*math.sin(math.radians(8)),.5-.8*math.cos(math.radians(8)),8),(.52-.84*math.sin(math.radians(8)),.42-.84*math.cos(math.radians(8)),-8)):
        q=grp((x,y,.012),(0,0,rz));rbox('plug',.16,.26,.06,.03,CAB,(0,-.13,0),.012,q);dx=math.sin(math.radians(rz));cabo_c([(x+dx*.2,y-.2,.042),(x+dx*.4,y-.42,.04),(x+dx*.9,y-.8,.024),(x+dx*2.2,y-1.4,.024),(x+dx*2.6,y-2.6,.024)])
    camera((-1.3,-2.5,1.25),(-.1,.0,.05),60,2.4,(-.4,-.25,.08)) if MAC else camera((.05,-4.0,4.0),(0,.18,.05),60,3.5,(0,.3,.1))
S.view_settings.exposure=0;S.render.filepath=OUT;bpy.ops.render.render(write_still=True)
