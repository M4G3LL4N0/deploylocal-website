import bpy, math, os, time, random
from mathutils import Vector
OUT='/Users/matador/deploylocal-muse-worktree/site-source/assets/omega/tinttaxonomy'
os.makedirs(OUT,exist_ok=True)
random.seed(33)

def clear():
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)

def mat(name,c,rough=0.25,metal=0.0,coat=0.0,trans=0.0,emit=0.0,alpha=1.0):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes=True; b=m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value=(c[0],c[1],c[2],1)
    b.inputs['Roughness'].default_value=rough
    for k,v in [('Metallic',metal),('Coat Weight',coat),('Coat Roughness',0.06),('Transmission Weight',trans),('Alpha',alpha),('Emission Strength',emit)]:
        if k in b.inputs: b.inputs[k].default_value=v
    if emit>0:
        if 'Emission Color' in b.inputs: b.inputs['Emission Color'].default_value=(c[0],c[1],c[2],1)
        elif 'Emission' in b.inputs: b.inputs['Emission'].default_value=(c[0],c[1],c[2],1)
    if alpha<1 and 'Transmission Weight' not in b.inputs: pass
    try: m.surface_render_method='DITHERED'
    except Exception: pass
    return m

def setup(bg=(0.92,0.86,0.8)):
    sc=bpy.context.scene; sc.render.resolution_x=1000; sc.render.resolution_y=700; sc.render.resolution_percentage=100
    try: sc.render.engine='BLENDER_EEVEE_NEXT'
    except Exception: sc.render.engine='BLENDER_EEVEE'
    try: sc.view_settings.view_transform='AgX'
    except Exception: pass
    w=sc.world; w.use_nodes=True
    try:
        bgn=w.node_tree.nodes.get('Background'); bgn.inputs[0].default_value=(bg[0],bg[1],bg[2],1); bgn.inputs[1].default_value=0.7
    except Exception: w.color=bg
    return sc

def render(name):
    sc=bpy.context.scene; sc.render.filepath=os.path.join(OUT,name); t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',name,round(time.time()-t,1),'s')

def box(name,loc,scale,m,rot=(0,0,0),bevel=0.03):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(m)
    if bevel>0:
        try:
            bd=o.modifiers.new('bev','BEVEL'); bd.width=bevel; bd.segments=3
            o.modifiers.new('wn','WEIGHTED_NORMAL')
        except Exception: pass
    return o

def cyl(name,loc,r,d,m,rot=(0,0,0),bevel=0.02,verts=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot,vertices=verts); o=bpy.context.object; o.name=name; o.data.materials.append(m)
    if bevel>0:
        try:
            bd=o.modifiers.new('bev','BEVEL'); bd.width=bevel; bd.segments=3
            o.modifiers.new('wn','WEIGHTED_NORMAL')
        except Exception: pass
    return o

def ell(name,loc,scale,m,rot=(0,0,0),smooth=True):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=loc,rotation=rot,segments=32,ring_count=20); o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(m)
    if smooth:
        for p in o.data.polygons: p.use_smooth=True
    return o

def torus(name,loc,major,minor,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=major,minor_radius=minor,location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.data.materials.append(m); return o

def area(loc,en,size,col=(1,1,1)):
    bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.data.energy=en; l.data.size=size; l.data.color=col
    l.rotation_euler=(Vector((0,0,0.6))-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return l

def camera(loc,tgt,lens=52):
    bpy.ops.object.camera_add(location=loc); c=bpy.context.object; c.data.lens=lens; d=Vector(tgt)-Vector(loc); c.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=c; return c

def lights(key=(4,-5,6),en=650,size=5,col=(1,0.93,0.84),fill=(-4,2,3),fen=220,rim=(0,5,4),ren=320):
    area(key,en,size,col); area(fill,fen,3.5,(0.82,0.9,1)); area(rim,ren,3,(1,0.95,0.85))

def ground(m,c=(0.93,0.87,0.79),z=-0.02):
    box('ground',(0,0,z),(40,40,0.06),m,bevel=0)

# --- palette ---
COL={'cherry':(0.78,0.03,0.07),'cobalt':(0.03,0.16,0.72),'bubblegum':(0.95,0.38,0.62),'butter':(0.96,0.76,0.16),'mint':(0.36,0.77,0.52),'lilac':(0.58,0.39,0.82),'espresso':(0.16,0.09,0.06),'champagne':(0.86,0.72,0.47),'porcelain':(0.95,0.93,0.9),'ink':(0.055,0.055,0.08),'tangerine':(0.93,0.3,0.08),'teal':(0.03,0.46,0.5)}

def bottle(name,x,y,color,cap=(0.07,0.06,0.07),h=1.2,r=0.3,glass=None,square=False,label='cream'):
    base=COL.get(color,color) if isinstance(color,str) else color
    body_m=mat('body_'+name+str(color),base,0.12,0.0,0.7)
    capm=mat('cap_'+name,cap,0.2,0.6 if cap==(0.07,0.06,0.07) else 0.1,0.4)
    ringm=mat('ring_'+name,(0.82,0.65,0.28),0.22,0.8)
    labelm=mat('label_'+name,COL['porcelain'] if label=='cream' else COL.get(label,label),0.5,0.0,0.0)
    z=0
    if square:
        body=box(name+'_body',(x,y,z+h*0.42),(r*1.75,r*1.15,h*0.76),body_m,bevel=0.06)
        box(name+'_cap',(x,y,z+h*0.93),(r*0.9,r*0.75,h*0.18),capm,bevel=0.04)
        box(name+'_ring',(x,y,z+h*0.82),(r*0.95,r*0.8,h*0.035),ringm,bevel=0.01)
        box(name+'_label',(x,y-0.0,z+h*0.4),(r*1.76,0.012,h*0.24),labelm,bevel=0.0)
    else:
        cyl(name+'_body',(x,y,z+h*0.42),r,h*0.78,body_m,bevel=0.06)
        ell(name+'_shoulder',(x,y,z+h*0.81),(r*0.86,r*0.86,h*0.12),body_m)
        cyl(name+'_neck',(x,y,z+h*0.90),r*0.48,h*0.11,body_m,bevel=0.02)
        cyl(name+'_ring',(x,y,z+h*0.965),r*0.58,h*0.035,ringm,bevel=0.01)
        cyl(name+'_cap',(x,y,z+h*1.10),r*0.66,h*0.24,capm,bevel=0.04)
        cyl(name+'_label',(x,y-0.001,z+h*0.4),r*1.015,h*0.2,labelm,bevel=0.008,verts=48)


def nail(name,x,y,z,color,length=0.8,width=0.34,shape='almond',rot=0,tip=None,material='gloss',accent=None,pattern=None,accent_color=None,base=None):
    c=COL.get(color,color) if isinstance(color,str) else color
    if material=='matte': m=mat('nail_'+name,base or c,0.75,0.0,0.0)
    elif material=='chrome': m=mat('nail_'+name,base or c,0.08,1.0,0.2)
    elif material=='pearl': m=mat('nail_'+name,base or c,0.16,0.35,0.7)
    else: m=mat('nail_'+name,base or c,0.08,0.0,0.85)
    L=length; W=width
    if shape=='square': W*=1.05; L*=0.98
    elif shape=='coffin': W*=1.02; L*=1.08
    elif shape=='oval': W*=0.95; L*=1.03
    elif shape=='round': W*=0.98; L*=0.92
    elif shape=='almond': W*=0.92; L*=1.1
    body=ell(name+'_tip',(x,y,z+0.05),(W,L,0.13),m,rot=(math.radians(90),0,rot))
    # tip accent (french) : thin curved sliver at far end
    if tip:
        tcol=COL.get(tip,tip)
        tm=mat('tip_'+name,tcol,0.15,0.0,0.75)
        ty=y+math.cos(rot)*L*0.78; tx=x+math.sin(rot)*L*0.78
        ell(name+'_tipband',(tx,ty,z+0.17),(W*0.94,W*0.22,0.035),tm,rot=(0,0,rot))
    if pattern:
        pm=mat('pat_'+name,COL.get(accent_color or 'ink',(0.1,0.1,0.1)),0.15,0.0,0.6)
        if pattern=='stripe':
            for k in (-0.28,0,0.28):
                box(name+'_p',(x,y+k*L,z+0.175),(W*1.35,0.055,0.022),pm,rot=(0,0,rot),bevel=0)
        elif pattern=='slice':
            for k in (-0.3,0.0,0.3):
                ell(name+'_p',(x+k*W*0.65,y,z+0.185),(W*0.22,W*0.55,0.025),pm,rot=(0,0,rot))
        elif pattern=='dots':
            for dx,dy in [(-0.28,0.28),(0.25,0.12),(-0.12,-0.15),(0.3,-0.35),(-0.28,-0.5)]:
                ell(name+'_p',(x+dx*W,y+dy*L,z+0.175),(W*0.17,W*0.17,0.025),pm)
        elif pattern=='checker':
            for ix in (-1,0,1):
                for iy in (-1,0,1):
                    if (ix+iy)%2==0: box(name+'_p',(x+ix*W*0.38,y+iy*L*0.28,z+0.175),(W*0.36,L*0.26,0.022),pm,rot=(0,0,rot),bevel=0)
        elif pattern=='wave':
            for k in (-0.45,-0.15,0.15,0.45):
                torus(name+'_p',(x,y+k*L*0.6,z+0.17),W*0.36,0.035,pm,(0,0,rot))
    if accent:
        am=mat('acc_'+name,COL.get(accent,accent),0.1,0.0,0.8)
        ax=x+math.sin(rot)*W*0.45; ay=y+math.cos(rot)*W*0.45
        ell(name+'_acc',(ax,ay,z+0.205),(W*0.19,W*0.42,0.05),am,rot=(0,0,rot))


def nail_row(colors,shapes=None,tips=None,materials=None,patterns=None,accents=None,z=0.18,y=0,gap=0.85,x0=-1.7,length=0.82,width=0.36,accent_color=None):
    shapes=shapes or ['almond']*len(colors); tips=tips or [None]*len(colors); materials=materials or ['gloss']*len(colors); patterns=patterns or [None]*len(colors); accents=accents or [None]*len(colors)
    for i,c in enumerate(colors):
        x=x0+i*gap
        cyl(f'stand{i}',(x,y,z-0.13),0.26,0.08,mat('standm'+str(i),(0.94,0.9,0.84),0.35,0.0,0.3),bevel=0.02)
        nail(f'n{i}',x,y,z,c,length,width,shapes[i],0,tips[i],materials[i],accents[i],patterns[i],accent_color)

# 1 collection lineup bottles
clear(); sc=setup((0.95,0.85,0.82)); gm=mat('g1',(0.96,0.85,0.82),0.5); ground(gm)
box('plinth',(0,0,0.22),(5.6,2.0,0.44),mat('plinth',(0.95,0.82,0.74),0.35,0,0.3),bevel=0.08)
cols=['cherry','cobalt','bubblegum','butter','mint','lilac']
for i,c in enumerate(cols): bottle(f'b{i}',-2.0+i*0.8,0,c,h=1.15,r=0.27,cap=(0.08,0.07,0.09) if i%2==0 else (0.9,0.86,0.8))
lights(); camera((0.2,-6.2,2.6),(0,0,0.85),52); render('polish-bottles-collection.png')

# 2 hero bottle cherry
clear(); sc=setup((0.78,0.04,0.08)); gm=mat('g2',(0.82,0.06,0.1),0.2,0,0.6); ground(gm)
box('pod',(0,0,0.2),(2.6,2.0,0.4),mat('pod',(0.94,0.88,0.84),0.3,0,0.4),bevel=0.12)
bottle('hero',0,0,'cherry',cap=(0.05,0.04,0.05),h=1.9,r=0.5)
ell('orb',(1.3,-0.3,0.38),(0.34,0.34,0.34),mat('orb',(0.95,0.77,0.2),0.12,0,0.8))
lights(key=(4,-5,6),en=700); camera((1.6,-5.4,2.4),(0,0,0.95),58); render('polish-bottle-hero.png')

# 3 sculptural packaging
clear(); sc=setup((0.93,0.88,0.8)); ground(mat('g3',(0.92,0.86,0.78),0.5))
box('p1',(-0.9,0.2,0.45),(1.1,0.95,0.9),mat('pk1',(0.03,0.16,0.72),0.3,0,0.4),bevel=0.08,rot=(0,0,0.15))
box('p2',(0.35,0.45,0.6),(1.0,1.0,1.2),mat('pk2',(0.95,0.4,0.62),0.25,0,0.5),bevel=0.1,rot=(0,0,-0.18))
bottle('pk',1.45,-0.2,'cherry',h=1.2,r=0.3,square=False)
box('strip',(-0.9,-0.32,0.55),(0.9,0.02,0.16),mat('stripm',(0.97,0.9,0.8),0.5),bevel=0)
torus('ring',(0.35,-0.35,0.55),0.36,0.06,mat('ringm',(0.94,0.77,0.2),0.15,0.7,0.4),(math.radians(90),0,0))
lights(); camera((2.4,-6.0,2.6),(0.2,0,0.75),52); render('packaging-sculptural.png')

# 4-7 material studies (4 discs + spheres)
def material_study(fname,matfn,bg,titlecolors):
    clear(); sc=setup(bg); ground(mat('gms'+fname,tuple(v*0.92 for v in bg),0.4))
    for i,c in enumerate(titlecolors):
        m=matfn(fname+str(i),c)
        cyl(f'd{i}',(-1.95+i*1.3,0,0.08),0.55,0.16,m,bevel=0.04)
        ell(f's{i}',(-1.95+i*1.3,0.0,0.62),(0.38,0.38,0.38),m)
        box(f'b{i}',(-1.95+i*1.3,0.75,0.14),(1.05,0.55,0.26),mat('pl'+fname+str(i),(0.95,0.92,0.86),0.5),bevel=0.06)
    lights(key=(4,-5,7),en=700,size=6); camera((0,-5.6,2.5),(0,0.15,0.5),56); render(fname)
material_study('material-gloss.png',lambda n,c:mat('mg'+n,c,0.04,0,1.0),(0.96,0.89,0.82),(COL['cherry'],COL['cobalt'],COL['bubblegum'],COL['butter']))
material_study('material-matte.png',lambda n,c:mat('mm'+n,c,0.82,0,0.0),(0.94,0.9,0.84),(COL['tangerine'],COL['teal'],COL['lilac'],COL['mint']))
material_study('material-metallic-chrome.png',lambda n,c:mat('mc'+n,c,0.06,1.0,0.35),(0.13,0.12,0.14),((0.86,0.87,0.9),(0.72,0.52,0.28),(0.2,0.35,0.8),(0.75,0.4,0.62)))
material_study('material-pearl.png',lambda n,c:mat('mp'+n,c,0.14,0.45,0.9,trans=0.18),(0.92,0.87,0.92),((0.96,0.8,0.84),(0.82,0.9,0.96),(0.98,0.93,0.76),(0.88,0.84,0.98)))

# 8 nail tips color collection
clear(); sc=setup((0.96,0.91,0.82)); ground(mat('gn',(0.95,0.89,0.8),0.5))
box('plinth',(0,0,0.1),(4.7,1.7,0.2),mat('npl',(0.97,0.94,0.88),0.3,0,0.4),bevel=0.08)
nail_row(['cherry','cobalt','bubblegum','butter','mint'],shapes=['round','oval','almond','square','coffin'],z=0.2)
lights(); camera((0,-5.0,2.6),(0,0,0.35),58); render('nail-tips-color-collection.png')

# 9 geometric
clear(); sc=setup((0.92,0.87,0.95)); ground(mat('gg',(0.9,0.85,0.94),0.5))
box('plinth',(0,0,0.1),(4.7,1.7,0.2),mat('npl2',(0.97,0.94,0.88),0.3,0,0.4),bevel=0.08)
nail_row(['butter','cobalt','bubblegum','cherry','mint'],shapes=['square','coffin','almond','oval','round'],patterns=['checker','stripe','dots','slice','wave'],accent_color='ink',z=0.2)
lights(); camera((0,-5.0,2.6),(0,0,0.35),58); render('nail-art-geometric.png')

# 10 gradient (layered shades)
clear(); sc=setup((0.9,0.93,0.96)); ground(mat('ggr',(0.88,0.92,0.95),0.5))
box('plinth',(0,0,0.1),(4.7,1.7,0.2),mat('npl3',(0.97,0.94,0.88),0.3,0,0.4),bevel=0.08)
grads=['cobalt','bubblegum','cherry','tangerine','teal']
for i,c in enumerate(grads):
    x=-1.7+i*0.85; cyl(f'st{i}',(x,0,0.07),0.27,0.08,mat('stg'+str(i),(0.95,0.92,0.86),0.4),bevel=0.02)
    nail(f'base{i}',x,0,0.2,'porcelain',0.84,0.37,['almond','coffin','oval','square','round'][i],0)
    # layered colored gradient bands shrinking toward base using thin ellipsoids over the tip
    cols=[c,('bubblegum' if c=='cobalt' else 'cobalt'),'lilac','butter','mint']
    for k,(frac,col2) in enumerate([(0.15,cols[0]),(0.38,cols[0]),(0.3,cols[1]),(0.24,cols[2])]):
        mm=mat('gr'+str(i)+str(k),COL[col2],0.1,0,0.8)
        yy=0.15+frac*0.3
        ell(f'gr{i}_{k}',(x,yy,0.33-0.006*k),(0.37*0.9,0.34-0.04*k,0.12),mm)
lights(); camera((0,-5.0,2.6),(0,0,0.35),58); render('nail-art-gradient.png')

# 11 abstract
clear(); sc=setup((0.98,0.88,0.85)); ground(mat('ga',(0.96,0.85,0.8),0.5))
box('plinth',(0,0,0.1),(4.7,1.7,0.2),mat('npl4',(0.97,0.94,0.88),0.3,0,0.4),bevel=0.08)
nail_row(['porcelain','cobalt','butter','bubblegum','cherry'],shapes=['coffin','square','round','oval','almond'],tips=['cherry','butter','cobalt','porcelain','butter'],patterns=['dots','wave','slice','stripe','checker'],accents=[None,'cherry',None,'mint',None],accent_color='ink',z=0.2)
lights(); camera((0,-5.0,2.6),(0,0,0.35),58); render('nail-art-abstract.png')

# 12 manicure station
clear(); sc=setup((0.95,0.87,0.78)); gm=mat('gm',(0.9,0.82,0.71),0.55); ground(gm)
box('back',(0,2.6,1.9),(8,0.2,3.8),mat('wall',(0.94,0.84,0.76),0.6),bevel=0)
box('desk',(0,0.5,0.75),(4.2,1.5,0.16),mat('desk',(0.96,0.93,0.86),0.3,0,0.4),bevel=0.07)
for x in (-1.7,1.7): box('leg',(x,0.5,0.36),(0.16,1.3,0.72),mat('leg',(0.2,0.15,0.12),0.4))
ell('cushion',(-1.1,-0.1,0.98),(0.75,0.45,0.14),mat('cush',(0.95,0.42,0.6),0.6))
cyl('lampbase',(1.35,0.25,0.87),0.22,0.08,mat('lampb',(0.85,0.65,0.3),0.2,0.8))
cyl('lampstem',(1.35,0.25,1.35),0.045,0.9,mat('lamps',(0.85,0.65,0.3),0.2,0.8))
ell('lampshade',(1.35,0.25,1.82),(0.38,0.38,0.22),mat('lampsh',(0.04,0.16,0.7),0.25,0,0.4))
for i,c in enumerate(['cherry','bubblegum','butter']): bottle(f'mb{i}',0.2+i*0.55,0.55,c,h=0.62,r=0.15,cap=(0.9,0.87,0.8))
box('towel',(-0.2,0.5,0.86),(1.0,0.55,0.04),mat('towel',(0.35,0.75,0.62),0.85),bevel=0.02)
ell('stool',(0,1.55,0.42),(0.65,0.55,0.35),mat('stool',(0.95,0.4,0.6),0.55))
box('stoolbase',(0,1.55,0.1),(0.7,0.5,0.2),mat('sb',(0.17,0.16,0.15),0.4))
# art frame
box('frame',(0,2.46,2.2),(1.6,0.08,1.2),mat('fr',(0.05,0.05,0.08),0.4),bevel=0.03)
box('art1',(-0.32,2.40,2.2),(0.55,0.04,0.9),mat('a1',COL['butter'],0.4,0,0.3),bevel=0)
box('art2',(0.36,2.39,2.2),(0.55,0.04,0.9),mat('a2',COL['cobalt'],0.4,0,0.3),bevel=0)
area((1.5,-2.5,3.5),620,5,(1,0.93,0.82)); area((-2,0,3),240,3); camera((2.6,-6.4,3.1),(0,0.8,1.05),38); render('manicure-station.png')

# 13 pedicure environment
clear(); sc=setup((0.9,0.86,0.8)); ground(mat('gp',(0.86,0.79,0.69),0.55))
box('wall',(0,2.6,1.9),(8,0.2,3.8),mat('wp',(0.2,0.18,0.17),0.5),bevel=0)
ell('chairback',(0,1.25,1.5),(0.95,0.3,0.85),mat('cb',(0.8,0.68,0.5),0.5))
ell('chairseat',(0,0.9,0.85),(1.0,0.85,0.25),mat('cs',(0.88,0.78,0.62),0.5))
box('chairbase',(0,0.9,0.38),(1.2,1.1,0.55),mat('chb',(0.16,0.13,0.11),0.35,0,0.2),bevel=0.1)
box('basinbase',(0,-0.65,0.25),(2.2,1.5,0.5),mat('bb',(0.95,0.93,0.88),0.25,0,0.5),bevel=0.12)
cyl('basinrim',(0,-0.65,0.56),0.62,0.14,mat('br',(0.82,0.84,0.86),0.12,0.6,0.4),bevel=0.05)
cyl('water',(0,-0.65,0.63),0.48,0.02,mat('water',(0.15,0.55,0.62),0.05,0.0,0.6,trans=0.2),bevel=0)
box('towel',(-1.2,0.1,0.35),(0.8,1.5,0.14),mat('tw',(0.95,0.42,0.6),0.85),bevel=0.06)
# plant / shelf / bottles
cyl('pot',(1.7,1.7,0.35),0.32,0.6,mat('pot',(0.9,0.75,0.45),0.6),bevel=0.04)
for k,ang in enumerate([-0.5,0,0.5]):
    cyl(f'leaf{k}',(1.7+math.sin(ang)*0.3,1.7,1.1+0.15*k),0.08,1.4,mat('leaf',(0.25,0.45,0.3),0.6),(0,ang*0.6,0))
box('shelf',(0,2.45,1.45),(2.6,0.35,0.12),mat('sh',(0.85,0.68,0.4),0.35,0,0.2),bevel=0.03)
for i,c in enumerate(['cherry','bubblegum','butter','cobalt']): bottle(f'ps{i}',-0.9+i*0.55,2.4,c,h=0.7,r=0.15,cap=(0.9,0.87,0.8))
area((1.8,-2.8,3.6),680,5,(1,0.92,0.8)); area((-2.5,-0.5,2.8),230,3,(0.82,0.9,1)); camera((3.0,-6.2,2.9),(0,0.5,0.9),36); render('pedicure-environment.png')

# 14 studio interior
clear(); sc=setup((0.96,0.89,0.8)); ground(mat('gsi',(0.93,0.85,0.74),0.45))
box('back',(0,3.0,2.0),(10,0.2,4.2),mat('wall2',(0.96,0.88,0.79),0.6),bevel=0)
# arches
for i,(x,c) in enumerate([(-2.5,'cherry'),(0,'cobalt'),(2.5,'butter')]):
    box(f'archL',(x-0.8,2.84,1.6),(0.24,0.2,2.6),mat('al'+str(i),COL[c],0.4,0,0.2),bevel=0.06)
    box(f'archT',(x,2.84,2.9),(1.8,0.2,0.24),mat('at'+str(i),COL[c],0.4,0,0.2),bevel=0.06)
    box(f'archR',(x+0.8,2.84,1.6),(0.24,0.2,2.6),mat('ar'+str(i),COL[c],0.4,0,0.2),bevel=0.06)
    box(f'shelf{i}',(x,2.7,0.95),(1.4,0.5,0.12),mat('sh'+str(i),(0.98,0.94,0.87),0.35,0,0.3),bevel=0.03)
    for j,cc in enumerate([c,'bubblegum','mint']): bottle(f'sb{i}{j}',x-0.42+j*0.42,2.65,cc,h=0.62,r=0.16,cap=(0.06,0.06,0.07))
box('island',(0,1.5,0.55),(4.4,1.2,0.7),mat('isl',(0.97,0.94,0.89),0.25,0,0.5),bevel=0.14)
box('islandtop',(0,1.5,0.95),(4.7,1.45,0.12),mat('it',(0.15,0.12,0.11),0.18,0,0.4),bevel=0.05)
for i,c in enumerate(['bubblegum','cherry','cobalt','butter','mint']): bottle(f'isb{i}',-1.4+i*0.7,1.45,c,h=0.8,r=0.2)
cyl('plantpot',(3.6,0.8,0.3),0.35,0.6,mat('pp',(0.8,0.6,0.35),0.6),bevel=0.04)
for k in range(5): ell(f'pl{k}',(3.6+0.2*math.sin(k*1.4),0.8,0.85+0.18*k),(0.28,0.2,0.42),mat('pl'+str(k),(0.26,0.44,0.3),0.6),(0,0.35*math.sin(k),0))
ell('pendant1',(-1.2,0,2.6),(0.3,0.3,0.3),mat('pend',(0.96,0.78,0.2),0.2,0,0.5)); cyl('cord',(-1.2,0,3.4),0.02,1.4,mat('cord',(0.1,0.1,0.1),0.4),bevel=0)
ell('pendant2',(1.2,0,2.6),(0.3,0.3,0.3),mat('pend2',(0.95,0.4,0.6),0.2,0,0.5)); cyl('cord2',(1.2,0,3.4),0.02,1.4,mat('cord2',(0.1,0.1,0.1),0.4),bevel=0)
area((2,-2.5,3.6),700,5,(1,0.93,0.82)); area((-2,0,3),260,3,(0.95,0.9,1)); camera((0,-7.4,3.0),(0,1.0,1.15),35); render('studio-interior.png')

# 15 still-life cobalt
clear(); sc=setup((0.74,0.82,0.96)); ground(mat('gs1',(0.12,0.22,0.6),0.35,0,0.3))
box('pod1',(-0.9,0,0.35),(1.6,1.4,0.7),mat('pod1',(0.95,0.42,0.62),0.3,0,0.4),bevel=0.14)
box('pod2',(0.75,0.2,0.65),(1.4,1.2,1.3),mat('pod2',(0.96,0.78,0.2),0.28,0,0.4),bevel=0.16)
bottle('sl1',-0.9,-0.1,'butter',h=1.25,r=0.33,cap=(0.05,0.05,0.07))
bottle('sl2',0.75,0.12,'cherry',h=1.15,r=0.32)
torus('ringc',(0, -0.9, 0.15),0.42,0.09,mat('rc',(0.95,0.42,0.62),0.12,0.2,0.7),(math.radians(78),0,0))
ell('ball',(1.75,-0.4,0.27),(0.27,0.27,0.27),mat('ball',(0.36,0.77,0.52),0.08,0,0.8))
lights(key=(4,-5,7),en=700); camera((2.1,-6.0,2.7),(0.15,0,0.75),50); render('still-life-cobalt.png')

# 16 still-life chrome
clear(); sc=setup((0.16,0.12,0.1)); ground(mat('gs2',(0.2,0.15,0.12),0.25,0.1,0.3))
box('s2pod',(0,0,0.3),(3.8,1.7,0.6),mat('s2p',(0.88,0.8,0.66),0.32,0,0.4),bevel=0.14)
box('s2strip',(0,-0.82,0.24),(3.6,0.06,0.42),mat('s2s',(0.84,0.65,0.33),0.15,0.75,0.4),bevel=0.02)
bottle('ch1',-1.15,0.05,'espresso',cap=(0.88,0.68,0.35),h=1.45,r=0.36)
bottle('ch2',-0.25,0.2,'champagne',cap=(0.12,0.1,0.09),h=1.15,r=0.33,square=True)
bottle('ch3',0.75,0.02,'porcelain',cap=(0.88,0.68,0.35),h=1.25,r=0.31)
torus('chrome',(1.55,-0.45,0.28),0.34,0.075,mat('cr',(0.82,0.84,0.88),0.05,1.0,0.3),(1.25,0,0.2))
ell('chromeorb',(1.3,0.55,0.52),(0.34,0.34,0.34),mat('co',(0.86,0.87,0.9),0.04,1.0,0.3))
area((3,-4,5.5),600,4,(1,0.87,0.7)); area((-3,1,3),160,2.5,(0.9,0.82,0.98)); area((0,4,4),380,3,(1,0.93,0.8)); camera((1.7,-6.2,2.6),(0.1,0,0.8),52); render('still-life-chrome.png')
