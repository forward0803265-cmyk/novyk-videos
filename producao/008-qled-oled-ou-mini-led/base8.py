import bpy,math,sys,random
from mathutils import Vector
OUT,W,H,SPP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);SHOT=sys.argv[5];MAC=SHOT.endswith('_m');SHOT=SHOT.replace('_m','');L=len(sys.argv)>6
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.render.engine='CYCLES';c=S.cycles;c.samples=SPP;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=7;c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.caustics_reflective=False;c.caustics_refractive=False
S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.render.image_settings.file_format='PNG'
def mat(n,col,rough=.5,metal=0,coat=0,emis=None,es=0,bump=0,scale=300,spec=.5):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.06
    if emis:b.inputs['Emission Color'].default_value=(*emis,1);b.inputs['Emission Strength'].default_value=es
    if bump:
        n1=t.nodes.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=scale;n1.inputs['Detail'].default_value=6;bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.002
        co=t.nodes.new('ShaderNodeTexCoord');t.links.new(co.outputs['Object'],n1.inputs['Vector']);t.links.new(n1.outputs['Fac'],bp.inputs['Height']);t.links.new(bp.outputs['Normal'],b.inputs['Normal'])
    return m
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
def luz(loc,alvo,size,e,col=(1,1,1),sy=None):
    d=bpy.data.lights.new('a','AREA');d.shape='RECTANGLE';d.size=size;d.size_y=sy or size;d.energy=e;d.color=col;o=bpy.data.objects.new('a',d);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(alvo)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return o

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
