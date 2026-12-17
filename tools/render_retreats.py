import bpy, math, os, time
from mathutils import Vector
OUT='/Users/matador/deploylocal-muse-worktree/site-source/assets/omega/wanderfold'; os.makedirs(OUT,exist_ok=True)
def clear(): bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def mat(name,c,rough=.5,metal=0,coat=0,alpha=1,trans=0,emit=0):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes.get('Principled BSDF'); b.inputs['Base Color'].default_value=(c[0],c[1],c[2],1); b.inputs['Roughness'].default_value=rough
    for k,v in [('Metallic',metal),('Coat Weight',coat),('Alpha',alpha),('Transmission Weight',trans),('Emission Strength',emit)]:
        if k in b.inputs: b.inputs[k].default_value=v
    if emit>0 and 'Emission Color' in b.inputs: b.inputs['Emission Color'].default_value=(c[0],c[1],c[2],1)
    if alpha<1:
        try: m.surface_render_method='DITHERED'
        except Exception: pass
    return m
def setup(bg=(.82,.86,.86)):
    sc=bpy.context.scene; sc.render.resolution_x=1000; sc.render.resolution_y=700; sc.render.resolution_percentage=100
    try: sc.render.engine='BLENDER_EEVEE_NEXT'
    except Exception: sc.render.engine='BLENDER_EEVEE'
    try: sc.view_settings.view_transform='AgX'
    except Exception: pass
    w=sc.world; w.use_nodes=True
    try: b=w.node_tree.nodes.get('Background'); b.inputs[0].default_value=(bg[0],bg[1],bg[2],1); b.inputs[1].default_value=.7
    except Exception: w.color=bg
    return sc
def box(n,loc,sc,m,rot=(0,0,0),bev=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.name=n; o.scale=sc; o.data.materials.append(m)
    if bev>0:
        try: bd=o.modifiers.new('bev','BEVEL'); bd.width=bev; bd.segments=2; o.modifiers.new('wn','WEIGHTED_NORMAL')
        except Exception: pass
    return o
def cyl(n,loc,r,d,m,rot=(0,0,0),bev=.02,v=28):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot,vertices=v); o=bpy.context.object; o.name=n; o.data.materials.append(m)
    if bev>0:
        try: bd=o.modifiers.new('bev','BEVEL'); bd.width=bev; bd.segments=2
        except Exception: pass
    return o
def ell(n,loc,sc,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=loc,rotation=rot,segments=20,ring_count=12); o=bpy.context.object; o.name=n; o.scale=sc; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    return o
def cone(n,loc,r1,r2,d,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(radius1=r1,radius2=r2,depth=d,location=loc,rotation=rot); o=bpy.context.object; o.name=n; o.data.materials.append(m); return o
def area(loc,en,size,col=(1,.95,.85)):
    bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.data.energy=en; l.data.size=size; l.data.color=col; l.rotation_euler=(Vector((0,0,.7))-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return l
def lights(key=(4,-5,6),en=700,col=(1,.93,.82)):
    area(key,en,5,col); area((-4,2,3),220,3,(.82,.9,1)); area((0,5,5),280,3,(.9,1,.92))
def camera(loc,tgt,lens=42):
    bpy.ops.object.camera_add(location=loc); c=bpy.context.object; c.data.lens=lens; c.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=c; return c
def render(n):
    sc=bpy.context.scene; sc.render.filepath=os.path.join(OUT,n); t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',n,round(time.time()-t,1),'s')
def ground(m,z=-.03): box('ground',(0,0,z),(50,50,.06),m,bev=0)
def tree(x,y,s,m,c=(.3,.24,.16)):
    cyl('trunk',(x,y,.7*s),.14*s,1.4*s,mat('trunk',c,.7)); ell('canopy',(x,y,1.9*s),(1.1*s,1.05*s,1.2*s),m)
PAL={
 'desert':{'wall':(.84,.68,.5),'accent':(.72,.29,.16),'roof':(.37,.27,.19),'floor':(.74,.56,.38),'sofa':(.82,.75,.62),'bed':(.95,.88,.78),'pillow':(.72,.29,.16),'bg':(.93,.82,.68),'grd':(.76,.61,.43),'curtain':(.86,.79,.66),'metal':(.35,.25,.16),'plant':(.3,.42,.22)},
 'coast':{'wall':(.92,.92,.88),'accent':(.16,.4,.55),'roof':(.35,.44,.5),'floor':(.77,.68,.54),'sofa':(.88,.87,.8),'bed':(.93,.94,.92),'pillow':(.16,.4,.55),'bg':(.72,.85,.92),'grd':(.78,.73,.58),'curtain':(.93,.94,.9),'metal':(.25,.3,.34),'plant':(.34,.46,.28)},
 'mountain':{'wall':(.45,.31,.2),'accent':(.65,.29,.15),'roof':(.15,.14,.13),'floor':(.48,.34,.22),'sofa':(.58,.47,.35),'bed':(.86,.82,.72),'pillow':(.65,.29,.15),'bg':(.75,.82,.84),'grd':(.43,.46,.34),'curtain':(.83,.79,.68),'metal':(.2,.2,.2),'plant':(.22,.36,.25)},
 'woodland':{'wall':(.78,.85,.76),'accent':(.19,.35,.24),'roof':(.17,.25,.19),'floor':(.62,.5,.34),'sofa':(.72,.78,.66),'bed':(.91,.9,.8),'pillow':(.19,.35,.24),'bg':(.8,.87,.82),'grd':(.28,.39,.24),'curtain':(.9,.9,.82),'metal':(.25,.3,.24),'plant':(.2,.38,.22)},
 'lake':{'wall':(.82,.83,.8),'accent':(.24,.36,.4),'roof':(.22,.25,.27),'floor':(.67,.56,.4),'sofa':(.62,.65,.62),'bed':(.9,.9,.87),'pillow':(.24,.36,.4),'bg':(.72,.82,.88),'grd':(.5,.58,.45),'curtain':(.86,.87,.84),'metal':(.3,.35,.38),'plant':(.27,.4,.26)},
 'villa':{'wall':(.85,.69,.45),'accent':(.55,.29,.18),'roof':(.6,.31,.19),'floor':(.72,.58,.41),'sofa':(.83,.8,.68),'bed':(.95,.89,.78),'pillow':(.55,.29,.18),'bg':(.88,.86,.78),'grd':(.66,.62,.44),'curtain':(.92,.88,.78),'metal':(.35,.3,.22),'plant':(.28,.43,.25)},
}
def palette(tag):
    p=PAL[tag]; M={}
    for k,c in p.items(): M[k]=mat(tag+'_'+k,c)
    M['glass']=mat('glass',( .35,.62,.72),.1,0,.4,.55); M['water']=mat('water',(.2,.58,.68),.08,0,.5,.72); M['white']=mat('white',(.94,.92,.86),.55); M['dark']=mat('dark',(.08,.08,.08),.5); M['sky']=None
    return M
def plant(x,y,z,s,M):
    cyl('pot',(x,y,z+.25*s),.22*s,.5*s,M['metal']); ell('leaf',(x,y,z+.9*s),(.55*s,.5*s,.65*s),M['plant']); ell('leaf2',(x+.2*s,y,z+.6*s),(.35*s,.32*s,.42*s),M['plant'])
def lamp(x,y,z,M):
    cyl('lbase',(x,y,z+.05),.18,.08,M['metal']); cyl('lstem',(x,y,z+.45),.04,.8,M['metal']); cyl('lshade',(x,y,z+.88),.26,.3,mat('shade',(.95,.85,.65),.7,0,0,1,0,.35))
# exterior builders
def ext(prop,tag=None):
    tag=tag or prop; clear(); sc=setup(); M=palette(tag); bgc=M['bg'].node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value[:3]; setup(bgc)
    if tag=='desert':
        ground(M['grd']); box('plinth',(0,0,.25),(11,7,.5),M['floor']); box('house',(0,0,1.8),(9.5,6,2.8),M['wall']); box('roof',(0,0,3.35),(10.4,6.8,.22),M['roof']); box('overhang',(0,-3.5,3.25),(7.5,1.7,.14),M['roof']);
        box('door',(-2.8,-3.04,1.55),(1.2,.12,2.1),M['accent']); box('glass',(.8,-3.04,1.8),(4.4,.1,1.5),M['glass']); box('win',(4.1,-3.05,1.8),(1.0,.1,1.2),M['glass']);
        box('pool',(0,-5.6,-.02),(5.8,2.8,.12),M['white']); box('water',(0,-5.6,.04),(5.2,2.2,.06),M['water']); box('deck',(0,-4.3,.12),(7.2,1.1,.22),M['floor'])
        for x,y,s in [(-6.3,1.2,1.1),(6.4,1.5,1.3),(-5.7,-3.5,.7),(6.0,-4.0,.8)]: tree(x,y,s,M['plant'],(.35,.25,.15))
        for i in range(4): ell('rock',(-4.8+i*1.3,-7.6,.25),(.5,.38,.3),M['accent'] if i%2 else M['metal'])
        lights((5,-7,7),760,(1,.9,.76)); camera((7.8,-12.5,5.2),(0,-2.4,1.3),38)
    elif tag=='coast':
        ground(M['grd']); box('base',(0,0,.55),(10,6.4,1.1),M['wall']); box('upper',(-1,0,2.1),(7.8,5.6,2.0),M['wall']); box('roof',(-1,0,3.2),(8.3,6.0,.18),M['roof']);
        box('band',(-1,-2.82,1.5),(7.9,.22,.25),M['accent']); box('glass1',(.7,-2.86,2.15),(4.7,.12,1.35),M['glass']); box('glass2',(-3.5,-2.83,2.15),(1.5,.1,1.2),M['glass']); box('deck',(1.2,-3.8,.55),(7.5,1.7,.22),M['floor']);
        for x in (-1.5,1.5,4): box('post',(x,-4.45,.78),(.08,1.3,.08),M['metal'])
        box('rail',(1.2,-4.45,1.3),(7.2,.06,.06),M['metal']); box('ocean',(0,-13,.01),(26,12,.06),M['water']); box('boardwalk',(5.4,-5,.3),(1.4,3.6,.18),M['floor']);
        for x,y,s in [(-5.4,1.8,1.1),(5.4,1.4,1.0),(-5.7,-2.2,.7)]: tree(x,y,s,M['plant'],(.45,.4,.3))
        lights((4,-6,6),720,(.95,.97,1)); camera((6.8,-11.8,4.7),(0,-3.2,1.4),38)
    elif tag=='mountain':
        ground(M['grd']); box('base',(0,0,.75),(8.6,6,1.5),mat('stone',(.5,.48,.43),.8)); box('cabin',(0,0,2.2),(7.8,5.5,1.9),M['wall']); box('roofL',(-2.1,0,3.6),(5.1,6.3,.24),M['roof'],rot=(0,-.58,0)); box('roofR',(2.1,0,3.6),(5.1,6.3,.24),M['roof'],rot=(0,.58,0));
        box('porch',(0,-3.4,.9),(8.8,1.4,.2),M['floor'])
        for x in (-3.8,0,3.8): box('post',(x,-3.9,1.8),(.18,.18,1.9),M['roof']);
        box('door',(-1.5,-2.82,1.9),(1.1,.12,1.9),M['accent']); box('glass',(1.5,-2.82,2.1),(3.4,.1,1.2),M['glass']);
        for x,y,s in [(-5.8,2.2,1.5),(-4.8,-1.6,1.1),(5.8,2.4,1.6),(5.2,-1.5,1.0),(0,4.6,1.4),(1.9,7,1.5),(-2.3,7.2,1.6)]: tree(x,y,s,M['plant'],(.32,.22,.15))
        lights((4,-6,6),680,(.9,.94,1)); camera((6.4,-11.2,4.5),(0,-1.6,2.0),38)
    elif tag=='woodland':
        ground(M['grd']); box('base',(0,0,.35),(8.6,6,0.7),M['floor']); box('frame',(0,0,1.7),(7.6,5.2,.15),M['accent']);
        for x in (-3.7,3.7):
            for y in (-2.5,2.5): box('mullion',(x,y,1.7),(.14,.14,2.8),M['accent'])
        box('glassL',(-3.68,0,1.7),(.06,5.0,2.7),M['glass']); box('glassR',(3.68,0,1.7),(.06,5.0,2.7),M['glass']); box('glassB',(0,2.58,1.7),(7.4,.06,2.7),M['glass']);
        box('roofL',(-2.1,0,3.35),(5.2,6.3,.14),M['accent'],rot=(0,-.62,0)); box('roofR',(2.1,0,3.35),(5.2,6.3,.14),M['accent'],rot=(0,.62,0));
        box('deck',(0,-3.7,.25),(7.5,1.7,.2),M['floor']); box('glazdoor',(-1.2,-2.62,1.5),(1.8,.1,2.2),M['glass']);
        for x,y,s in [(-6.1,1.6,1.5),(-5.2,-1.8,1.2),(5.8,2.2,1.6),(5.1,-1.6,1.1),(0,5,1.6),(-3.6,5.6,1.4),(3.3,5.2,1.3)]: tree(x,y,s,M['plant'],(.28,.2,.13))
        for i in range(5): ell('bush',(-4+i*2,-4.6,.35),(.7,.5,.4),M['plant'])
        lights((4,-6,6),640,(.9,.97,.88)); camera((6.2,-10.8,4.0),(0,-1.6,1.7),38)
    elif tag=='lake':
        ground(M['grd']); box('lake',(0,-12,.01),(30,14,.05),M['water']); box('slab',(0,0,.4),(10.4,6.2,.8),M['wall']); box('house',(0,.3,1.8),(9.4,5.4,2.4),M['wall']); box('roof',(0,.3,3.15),(10.6,6.6,.2),M['roof']);
        box('glazing',(0,-2.43,1.85),(8.2,.1,1.7),M['glass']); box('deck',(0,-3.8,.4),(9.4,2.1,.2),M['floor']); box('pier',(2.5,-6.6,.25),(1.8,3.8,.16),M['floor']);
        for x in (-4,-1.3,1.4,4): box('mull',(x,-2.5,1.85),(.1,.12,1.8),M['metal'])
        for x,y,s in [(-6.2,1.5,1.2),(6.3,1.7,1.3),(-6.4,-2.0,.8),(6.1,-2.3,.9)]: tree(x,y,s,M['plant'],(.3,.27,.2))
        for i in range(5): ell('reed',( -4.5+i*.9,-4.6,.5),(.08,.08,.6),M['plant'])
        lights((4,-5,6),640,(.92,.96,1)); camera((6.4,-10.5,4.1),(0,-2.8,1.35),38)
    else: # villa
        ground(M['grd']); box('base',(0,0,.3),(10,8,.6),M['floor']); box('house',(0,1.5,1.75),(9.4,4.6,2.9),M['wall']); box('roof',(0,1.5,3.3),(10,5.2,.25),M['roof']);
        for x in (-3.2,3.2): box('tower',(x,1.2,2.0),(1.4,2.8,.2),M['accent']) if False else box('pil',(x,1.2,1.75),(.35,.35,3.0),M['accent'])
        for x in (-2.4,-1.0,.4,1.8,3.1): box('archwin',(x,-.82,1.8),(.8,.1,1.35),M['glass'])
        box('courtyard',(0,-4.0,.2),(9,4.4,.2),M['floor']); box('pool',(0,-4.2,.26),(4.8,2.4,.1),M['white']); box('water',(0,-4.2,.32),(4.2,1.8,.06),M['water']); box('door',(-3.2,-.85,1.5),(1.0,.12,2.1),M['wood'] if 'wood' in M else M['accent']);
        for x,y in [(-4.6,-1.2),(4.6,-1.2),(-4.8,-5.6),(4.8,-5.6)]: plant(x,y,.25,1.0,M)
        for x,y,s in [(-6.2,2.0,1.1),(6.2,2.2,1.2)]: tree(x,y,s,M['plant'],(.35,.26,.16))
        lights((4,-6,6),680,(1,.92,.8)); camera((6.9,-11.6,4.8),(0,-2.4,1.35),38)
    render(f'{prop}-exterior.png')
def living(prop,pal):
    clear(); sc=setup(); M=palette(pal); bgc=M['bg'].node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value[:3]; setup(bgc); ground(M['floor'])
    box('back',(0,3.0,1.8),(10,.2,3.6),M['wall']); box('side',(-4.9,0,1.8),(.2,6,3.6),M['wall']); box('side2',(4.9,0,1.8),(.2,6,3.6),M['wall'])
    # large glazing wall at front behind camera-ish: place side picture windows
    box('window',(0,2.86,1.9),(4.8,.1,1.8),M['glass'])
    for x in (-2.4,-1.2,0,1.2,2.4): box('mull',(x,2.8,1.9),(.08,.12,1.9),M['metal'])
    box('rug',(0,0,.03),(5.6,4.2,.05),M['curtain']); box('sofaBase',(0,.5,.38),(3.5,1.25,.55),M['sofa']); box('sofaBack',(0,1.02,.78),(3.5,.25,.85),M['sofa']);
    for x in (-1.1,0,1.1): ell('cushion',(x,.48,.75),(.48,.38,.16),M['pillow'])
    box('coffee',(0,-1.1,.38),(1.7,.85,.08),M['metal'])
    for x,y in [(-.7,-.65),(.7,-.65),(-.7,-1.55),(.7,-1.55)]: cyl('leg',(x,y,.18),.04,.36,M['metal'])
    ell('bowl',(0,-1.1,.51),(.24,.24,.09),M['accent']); lamp(2.6,1.1,.3,M); plant(-3.4,1.6,.05,1.05,M)
    # feature wall art
    box('art',(-2.6,2.86,2.2),(1.5,.06,1.1),M['accent']); box('art2',(-1.0,2.86,2.15),(.9,.06,1.35),M['white']); box('cab',(3.3,2.45,.55),(2.2,.6,1.0),M['floor']); box('tv',(3.3,2.12,1.6),(1.8,.08,1.0),M['dark'])
    if pal=='desert': box('arch',(0,1.4,2.55),(1.8,.28,1.2),M['wall'])
    if pal in ('mountain','woodland'): box('beam',(0,0,3.35),(9.6,.25,.25),M['roof']);
    lights((3.5,-4.5,5),700,(1,.92,.82)); camera((4.4,-5.8,3.0),(-.1,1.1,1.25),36); render(f'{prop}-living.png')
def bedroom(prop,pal):
    clear(); sc=setup(); M=palette(pal); setup(M['bg'].node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value[:3]); ground(M['floor'])
    box('wall',(0,2.9,1.8),(10,.2,3.6),M['wall']); box('side',(-4.8,0,1.8),(.2,6,3.6),M['wall']); box('headwall',(0,1.3,1.7),(3.8,.18,1.9),M['curtain']);
    box('bedbase',(0,.2,.35),(3.2,2.6,.4),M['metal']); box('mattress',(0,.2,.65),(3.1,2.5,.35),M['bed']); box('duvet',(0,-.2,.86),(3.15,1.45,.2),M['curtain']);
    for x in (-.7,.7): ell('pillow',(x,.95,.95),(.62,.34,.16),M['pillow'])
    box('bench',(0,-1.55,.42),(2.6,.55,.12),M['sofa'])
    for x in (-1.1,1.1): cyl('leg',(x,-1.55,.21),.05,.42,M['metal'])
    box('rug',(0,-.2,.04),(5.2,4.4,.05),M['sofa']);
    for x in (-2.15,2.15): box('night',(x,.95,.42),(.65,.65,.52),M['floor']); lamp(x,.95,.7,M); ell('book',(x,.85,.8),(.2,.25,.04),M['accent'])
    box('window',(0,2.79,2.1),(3.4,.1,1.3),M['glass']);
    if pal in ('desert','villa'): box('art',(0,2.75,2.55),(1.6,.08,.75),M['accent'])
    else: box('art',(-3,2.75,2.35),(1.1,.08,.85),M['accent'])
    box('chair',(-3.4,-.8,.5),(1.2,1.1,.8),M['pillow']); box('chairback',(-3.4,-.25,.95),(1.2,.18,.85),M['pillow']); plant(3.5,1.3,.05,1.05,M)
    if pal in ('mountain','woodland'): box('beam',(0,0,3.35),(9.6,.24,.24),M['roof'])
    lights((3.5,-4,5),640,(1,.9,.8)); camera((4.5,-5.6,3.0),(0,.5,1.2),36); render(f'{prop}-bedroom.png')
def outdoor(prop,pal):
    clear(); sc=setup(); M=palette(pal); setup(M['bg'].node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value[:3]); ground(M['grd'] if pal!='coast' and pal!='lake' else M['floor'])
    if pal in ('desert','villa'):
        box('pool',(0,0,.06),(8.6,4.8,.12),M['white']); box('water',(0,0,.11),(7.8,4.0,.06),M['water']); box('deck',(0,1.2,.1),(9.4,1.3,.2),M['floor']);
        # pergola + two loungers
        for x in (-4,4): box('pergpost',(x,2.0,1.35),(.16,.16,2.4),M['metal']);
        for x in (-3.5,-2.3,-1.1,.1,1.3,2.5,3.7): box('slat',(x,1.9,2.55),(.12,1.8,.1),M['roof'])
        for x in (-2.4,2.4): box('lounger',(x,-2.9,.38),(1.0,2.3,.18),M['sofa']); box('lback',(x,-1.85,.68),(1.0,.5,.55),M['sofa']);
        plant(-3.7,2.1,.1,1.2,M); plant(3.8,2.1,.1,1.3,M)
        if pal=='villa': box('arcade',(0,4.4,1.7),(10,.3,3.2),M['wall']); [box('col',(x,3.9,1.5),(.35,.35,2.8),M['accent']) for x in (-3.5,-1.5,.5,2.5)]
        else: box('wall',(0,4.6,1.3),(10,.2,2.6),M['wall'])
        lights((4,-5,6),700,(1,.9,.75)); camera((5.5,-7.6,4.2),(0,0,.4),36)
    elif pal=='coast':
        box('ocean',(0,-4.2,.01),(26,10,.05),M['water']); box('deck',(0,1.6,.3),(10,4.2,.22),M['floor']); box('sand',(0,-4.5,0),(18,4,.08),mat('sand',(.83,.75,.58),.9));
        for x in (-3,0,3): box('lounger',(x,1.2,.55),(1.05,2.2,.18),M['sofa']); box('back',(x,2.15,.85),(1.05,.45,.55),M['sofa']);
        cyl('table',(2.0,-.2,.55),.35,.55,M['floor']); cyl('umbrella',(-2.5,.2,1.9),.09,2.8,M['metal']); cone('umb',(-2.5,.2,3.2),1.8,.1,.55,M['accent'])
        box('rail',(0,-.5,1.0),(9.6,.08,.08),M['metal'])
        for x in (-4.6,-2.3,0,2.3,4.6): box('post',(x,-.5,.65),(.08,.08,1.3),M['metal'])
        for x,y in [(-4.5,2.4),(4.5,2.4)]: plant(x,y,.35,1.3,M)
        lights((4,-5,6),720,(.95,.97,1)); camera((5.6,-7.8,4.0),(0,-.2,.6),36)
    elif pal=='mountain':
        box('deck',(0,1.4,.28),(9,4.6,.22),M['floor']); box('cabin',(0,4.9,1.6),(9.4,.3,3.2),M['wall']);
        box('door',(1.9,4.7,1.4),(1.2,.1,2.0),M['accent']); box('window',(-1.6,4.72,1.9),(2.6,.1,1.2),M['glass']);
        for x in (-4,-2,2,4): box('railpost',(x,-.7,.85),(.14,.14,1.2),M['roof']); box('railtop',(0,-.7,1.45),(8.4,.1,.1),M['roof'])
        # firepit with chairs
        cyl('fire',(0,-.4,.38),.75,.16,mat('stonefire',(.35,.33,.3),.85)); ell('flame',(0,-.4,.68),(.3,.3,.32),mat('flame',(1,.45,.08),.3,0,0,1,0,1.2))
        for ang in (.7,2.3,4.0,5.4):
            x=math.cos(ang)*1.9; y=-.4+math.sin(ang)*1.4; box('chair',(x,y,.55),(.7,.7,.5),M['sofa']); box('chairback',(x,y+.28,.85),(.7,.14,.5),M['sofa'])
        for x,y,s in [(-4.7,2.3,1.3),(4.8,2.4,1.4),(-4.6,-2,1.0)]: tree(x,y,s,M['plant'],(.3,.21,.14))
        lights((4,-6,6),640,(1,.86,.7)); camera((5.4,-7.8,4.0),(0,.4,.7),36)
    elif pal=='woodland':
        box('deck',(0,1.2,.28),(9,4.6,.22),M['floor']); box('house',(0,4.9,1.55),(9,.3,3.1),M['glass'])
        for x in (-4.4,-2.2,0,2.2,4.4): box('frame',(x,4.72,1.55),(.1,.12,3.1),M['accent']);
        box('table',(0,-.2,.9),(2.2,1.0,.12),M['floor'])
        for x in (-.9,.9):
            for y in (-.55,.25): cyl('tleg',(x,y,.5),.06,.9,M['accent'])
        ell('lantern',(0,-.2,1.2),(.18,.18,.28),M['white'])
        for x in (-3.3,3.3): box('chair',(x,-.2,.6),(.8,.8,.9),M['sofa']); box('cback',(x,-.2,1.1),(.15,.8,.7),M['sofa'])
        for x,y,s in [(-4.6,2.2,1.3),(4.8,2.3,1.4),(-4.8,-2.8,1.0),(4.6,-2.6,1.1)]: tree(x,y,s,M['plant'],(.26,.2,.13))
        for x,y in [(-3.8,-3),(3.8,-3.2)]: plant(x,y,.05,1.1,M)
        lights((4,-5,6),620,(.9,.97,.86)); camera((5.4,-7.6,3.8),(0,.2,.7),36)
    else: # lake
        box('lake',(0,-6.4,.01),(30,12,.05),M['water']); box('deck',(0,1.0,.3),(10,4.6,.22),M['floor']); box('pier',(-2,-4.2,.2),(2.2,6.4,.14),M['floor']);
        for x in (-1.2,.8):
            for y in (-1.6,-3.4,-5.2,-6.8): cyl('pierpost',(x,y,.5),.1,1.0,M['metal'])
        for x in (2.2,4.2): box('adichair',(x,.1,.6),(.75,.75,.12),M['sofa']); box('adiback',(x,.42,.98),(.75,.12,.72),M['sofa'])
        box('table',(3.2,-1.2,.9),(1.3,.7,.12),M['floor']); ell('lantern',(3.2,-1.2,1.2),(.18,.18,.28),M['white']); plant(-4.1,2.0,.35,1.2,M); plant(4.1,2.4,.35,1.3,M)
        box('rail',(0,-1.3,1.15),(9.8,.06,.06),M['metal'])
        for x in (-4.8,-2.4,0,2.4,4.8): box('rp',(x,-1.3,.72),(.07,.07,.9),M['metal'])
        box('farforest',(0,-16,1.2),(30,.5,2.2),M['plant'])
        lights((4,-5,6),640,(.9,.95,1)); camera((5.5,-7.4,3.8),(0,-.6,.65),36)
    render(f'{prop}-outdoor.png')
props=[('cinnabar-desert','desert'),('salt-arc-coast','coast'),('firline-cabin','mountain'),('mosslight-glasshouse','woodland'),('stillwater-pavilion','lake'),('marigold-court','villa')]
for prop,tag in props:
    ext(prop,tag); living(prop,tag); bedroom(prop,tag); outdoor(prop,tag)
