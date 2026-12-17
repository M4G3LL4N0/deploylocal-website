import bpy, math, os, time
from mathutils import Vector
OUT='/Users/matador/deploylocal-muse-worktree/site-source/assets/omega/perimeter'; os.makedirs(OUT,exist_ok=True)
def clear():
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def mat(name,c,rough=0.55,metal=0,coat=0,alpha=1,trans=0,emit=0):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value=(c[0],c[1],c[2],1); b.inputs['Roughness'].default_value=rough
    for k,v in [('Metallic',metal),('Coat Weight',coat),('Alpha',alpha),('Transmission Weight',trans),('Emission Strength',emit)]:
        if k in b.inputs: b.inputs[k].default_value=v
    if emit>0:
        if 'Emission Color' in b.inputs: b.inputs['Emission Color'].default_value=(c[0],c[1],c[2],1)
    if alpha<1:
        try: m.surface_render_method='DITHERED'
        except Exception: pass
    return m
def setup(bg=(0.82,0.88,0.86)):
    sc=bpy.context.scene; sc.render.resolution_x=1000; sc.render.resolution_y=700; sc.render.resolution_percentage=100
    try: sc.render.engine='BLENDER_EEVEE_NEXT'
    except Exception: sc.render.engine='BLENDER_EEVEE'
    try: sc.view_settings.view_transform='AgX'
    except Exception: pass
    w=sc.world; w.use_nodes=True
    try:
        b=w.node_tree.nodes.get('Background'); b.inputs[0].default_value=(bg[0],bg[1],bg[2],1); b.inputs[1].default_value=.65
    except Exception: w.color=bg
    return sc
def box(name,loc,scale,m,rot=(0,0,0),bev=.04):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(m)
    if bev>0:
        try:
            bd=o.modifiers.new('bev','BEVEL'); bd.width=bev; bd.segments=2; o.modifiers.new('wn','WEIGHTED_NORMAL')
        except Exception: pass
    return o
def cyl(name,loc,r,d,m,rot=(0,0,0),bev=.02,verts=28):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot,vertices=verts); o=bpy.context.object; o.name=name; o.data.materials.append(m)
    if bev>0:
        try:
            bd=o.modifiers.new('bev','BEVEL'); bd.width=bev; bd.segments=2
        except Exception: pass
    return o
def ell(name,loc,scale,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=loc,rotation=rot,segments=24,ring_count=14); o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    return o
def cone(name,loc,r1,r2,d,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(radius1=r1,radius2=r2,depth=d,location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.data.materials.append(m); return o
def light(loc,en,size=4,col=(1,0.95,0.86)):
    bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.data.energy=en; l.data.size=size; l.data.color=col; l.rotation_euler=(Vector((0,0,.7))-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return l
def lights(key=(4,-5,6),en=650,col=(1,.94,.84)):
    light(key,en,5,col); light((-4,2,3),210,3,(.84,.92,1)); light((0,5,5),260,3,(.88,1,.9))
def camera(loc,tgt,lens=48):
    bpy.ops.object.camera_add(location=loc); c=bpy.context.object; c.data.lens=lens; d=Vector(tgt)-Vector(loc); c.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=c; return c
def render(name):
    sc=bpy.context.scene; sc.render.filepath=os.path.join(OUT,name); t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',name,round(time.time()-t,1),'s')
# palette
forest=mat('forest',(0.08,0.24,0.18),.7); chart=mat('chart',(0.76,0.88,0.24),.6); stone=mat('stone',(0.84,0.82,0.74),.75); char=mat('char',(0.11,0.12,0.12),.6)
navy=mat('navy',(0.05,0.1,0.2),.55); orange=mat('orange',(0.95,0.35,0.1),.45); white=mat('white',(0.95,0.94,0.9),.6); steel=mat('steel',(0.5,0.56,0.6),.3,.7)
glass=mat('glass',(0.3,0.55,0.68),.12,0,.4,.75); wood=mat('wood',(0.47,0.34,0.22),.65); roof=mat('roof',(0.18,0.2,0.19),.7); lawn=mat('lawn',(0.32,0.45,0.24),.8); path=mat('path',(0.68,0.64,0.55),.85)
water=mat('water',(0.2,0.55,0.72),.15,0,.4,.65); drop=mat('drop',(0.35,0.7,0.9),.08,0,.6,.7); soil=mat('soil',(0.28,0.2,0.13),.9); insul=mat('insul',(0.86,0.67,0.45),.85)
ant=mat('ant',(0.16,0.09,0.06),.35,0,.2); term=mat('termite',(0.78,0.66,0.46),.45,0,.1); cock=mat('cockroach',(0.23,0.13,0.08),.28,0,.3); rodent=mat('rodent',(0.38,0.34,0.3),.7); spider=mat('spider',(0.12,0.09,0.08),.45,0,.1)
def ground(m=lawn,z=-.03):
    box('ground',(0,0,z),(40,40,.06),m,bev=0)
def tree(x,y,s=1,m=forest):
    cyl('trunk',(x,y,.7*s),.16*s,1.4*s,wood); ell('canopy',(x,y,1.9*s),(1.1*s,1.05*s,1.2*s),m)
# 1 residential exterior
def residential_ext():
    clear(); setup((.78,.87,.86)); ground()
    box('lot',(0,0,.03),(9,6,.06),path,bev=0)
    box('house',(0,0,1.6),(6.4,4.2,3.2),stone)
    box('roofL',(-1.7,0,3.75),(3.9,4.8,.22),roof,rot=(0,-.52,0)); box('roofR',(1.7,0,3.75),(3.9,4.8,.22),roof,rot=(0,.52,0))
    box('front',(0,-2.13,1.5),(1.1,2.15,.1),wood); box('win1',(-1.9,-2.13,1.9),(1.3,1.1,.08),glass); box('win2',(1.9,-2.13,1.9),(1.3,1.1,.08),glass)
    for x in (-1.9,1.9): box('frame',(x,-2.2,1.9),(1.45,.1,1.25),white,bev=.02)
    box('step',(0,-2.65,.16),(2,.8,.24),stone); box('garage',(2.2,-2.15,.9),(1.4,1.85,.08),forest)
    for x in (-3.6,3.7): tree(x,1.6,.7); 
    for x in (-2.7,-2.1,2.3,2.9): ell('shrub',(x,-2.6,.36),(.36,.3,.36),forest)
    lights((4,-5,6),680); camera((6.6,-9.2,4.3),(0,0,1.75),42); render('residential-exterior.png')
# 2 commercial
def commercial():
    clear(); setup((.8,.87,.92)); ground(mat('lot',(0.45,0.47,0.46),.85))
    box('bldg',(0,0,2.3),(11,6,4.6),white); box('band',(0,-3.03,2.35),(11.05,.12,.55),forest); box('roofband',(0,0,4.64),(11.2,6.2,.22),char)
    for i in range(4):
        for z in (.95,2.0,3.05): box(f'w{i}{z}',(-3.9+i*2.2,-3.05,z),(1.5,.08,1.0),glass)
    box('door',(4.2,-3.06,.75),(1.5,.09,1.5),forest); box('aw',(4.2,-3.2,1.72),(2.1,.9,.14),char)
    box('dock',(3.6,0.2,.5),(2.2,2.7,.2),steel); box('hvac',(-2.6,0,4.95),(1.6,1.2,.5),steel); box('hvac2',(-.6,0,4.9),(1.0,1.0,.4),steel)
    for x in (-5.5,5.8): tree(x,1.8,.75)
    for i in range(5): box(f'stripe',( -4+i*2,-5,.015),(.1,2.6,.01),white,bev=0)
    lights((5,-6,7),760); camera((8,-11,5.6),(0,0,2.3),40); render('commercial-exterior.png')
# 3 envelope cutaway
def cutaway():
    clear(); setup((.83,.88,.84)); ground(mat('gr',(0.75,0.75,0.68),.8))
    box('foundation',(0,0,.3),(7.4,5.2,.6),mat('found',(0.48,0.48,0.45),.85))
    box('floor',(0,0,.68),(7,4.8,.18),wood)
    # back + side walls, front cut open
    box('back',(0,2.4,2.2),(7,.22,3.1),mat('cutwall',(0.82,0.82,0.77),.7)); box('left',(-3.4,0,2.2),(.22,4.8,3.1),mat('cutwall2',(0.76,0.79,0.74),.7)); box('right',(3.4,0,2.2),(.22,4.8,3.1),mat('cutwall3',(0.79,0.8,0.75),.7))
    # exposed wall cavity layers + studs on left cutaway
    box('cavity',(-3.28,-2.34,2.2),(.08,3.0,2.8),mat('cavity',(0.87,0.66,0.36),.8)); 
    for y in (-2.2,-1.4,-.6,.2,1,1.8): box('stud',(-3.38,y,2.2),(.12,.12,2.8),wood)
    box('insul',(-3.25,-1.75,2.2),(.06,1.1,2.5),mat('ins',(0.9,0.84,0.65),.9))
    # roof planes one visible half only
    box('roof',(1.65,0,4.1),(4.2,5.6,.22),roof,rot=(0,.52,0))
    # interior partitions and zone markers
    box('wall',(1.2,0,2.0),(.16,3.2,2.6),stone); box('kitchen',(-1.6,1.6,1.3),(2.8,.9,1.1),wood); box('cab',(-1.6,2.05,2.3),(2.8,.5,.8),forest)
    box('doorway',(-1.6,-.4,1.65),(1.0,.1,2.0),glass)
    for i,(x,y,z,c) in enumerate([(-2.7,-1.8,3.1,'c'),(2.6,1.7,3.3,'o'),(0,1.7,1.1,'c'),(2.6,-1.9,.8,'o'),(-1.8,1.3,2.9,'c')]):
        ell('zone',(x,y,z),(.22,.22,.22),mat('mark'+str(i), (0.9,0.36,0.1) if c=='o' else (0.76,0.9,0.25),.3,0,0,1,0,.4))
    lights((4,-6,7),760); camera((5.8,-8.3,4.6),(0,0,1.9),42); render('envelope-cutaway.png')
# 4 kitchen
def kitchen():
    clear(); setup((.9,.88,.8)); ground(mat('fl',(0.78,0.73,0.62),.7))
    box('wall',(0,2.7,2.0),(9,.2,4.0),stone); box('cabrun',(0,2.1,.55),(6.4,1.0,.95),forest); box('top',(0,2.0,.99),(6.7,1.25,.14),white)
    for x in (-2.5,-1.25,0,1.25,2.5): box('door',(x,1.56,.53),(1.12,.07,.76),mat('cabdoor',(0.12,0.3,0.22),.6)); cyl('knob',(x+.38,1.51,.6),.04,.07,steel,(math.radians(90),0,0))
    box('upper',(0,2.35,2.55),(6.2,.55,1.2),mat('upper',(0.86,0.82,0.72),.6))
    for x in (-2.2,-.8,.6,2): box('udoor',(x,2.05,2.55),(1.15,.06,1.0),mat('ud',(0.15,0.36,0.27),.6))
    box('sink',(-2.1,1.95,1.08),(1.25,.7,.12),steel); cyl('faucet',(-2.1,2.3,1.35),.05,.55,steel); box('spout',(-2.1,2.05,1.62),(.08,.55,.08),steel)
    box('fridge',(3.6,1.7,1.45),(1.4,1.2,2.7),steel); box('fridoor',(3.6,1.08,1.45),(1.34,.06,2.55),mat('fridge',(0.72,0.76,0.78),.3,.5));
    box('island',(0,.4,.72),(3.4,1.3,.14),white); box('ibase',(0,.4,.38),(3,.9,.68),forest)
    for i,y in enumerate((.8,.4,0,-.4)): box('stool',(-1.9,y,.55),(.7,.45,.1),wood); cyl('leg',(-1.9,y,.25),.07,.55,steel)
    ell('fruit',(1.1,2.0,1.2),(.12,.12,.12),mat('fruit',(0.82,0.5,0.15),.5)); ell('fruit2',(.85,2.08,1.2),(.11,.11,.11),mat('fruit2',(0.56,0.7,0.25),.5))
    lights((3,-4,5),650); camera((4.2,-6.5,3.2),(-.1,1.2,1.3),38); render('kitchen-interior.png')
# 5 basement utility
def basement():
    clear(); setup((.65,.7,.72)); ground(mat('conc',(0.48,0.49,0.47),.85))
    box('back',(0,2.9,1.8),(10,.22,3.6),mat('bwall',(0.58,0.59,0.56),.85)); box('left',(-4.9,0,1.8),(.22,5.8,3.6),mat('bwall2',(0.54,0.55,0.52),.85)); box('right',(4.9,0,1.8),(.22,5.8,3.6),mat('bwall3',(0.55,0.56,0.53),.85))
    box('beam',(0,0,3.45),(9.6,.28,.3),wood); box('beam2',(0,-1,3.45),(.28,5.6,.3),wood)
    box('shelf',(-3.2,2.45,1.4),(2.0,.5,.1),steel); box('shelf2',(-3.2,2.45,2.2),(2.0,.5,.1),steel)
    for i in range(3): box('box',(-3.6+i*.55,2.35,1.75),(.48,.45,.5),mat('box'+str(i),(0.62,0.53,0.4),.8))
    cyl('heater',(2.2,2.25,1.65),.55,1.9,steel); cyl('pipe1',(2.2,2.25,2.75),.09,1.6,steel); cyl('pipe2',(2.9,2.4,2.9),.09,4.0,steel,(math.radians(90),0,math.radians(90)))
    box('furnace',(3.6,2.1,1.2),(1.3,1.1,2.3),mat('fur',(0.62,0.64,0.66),.4,.4)); box('vent',(3.6,1.53,1.6),(.8,.06,.5),char)
    box('washer',(-1.4,2.35,.75),(1.2,.9,1.2),white); cyl('wdrum',(-1.4,1.87,.8),.38,.08,glass,(math.radians(90),0,0))
    ell('sump',(1.0,1.9,.12),(.65,.65,.16),mat('sump',(0.3,0.33,0.34),.4)); ell('water',(1.0,1.9,.22),(.48,.48,.07),water)
    box('crate',(-.2,1.8,.45),(.9,.7,.8),wood); box('dehum',(.4,1.9,1.2),(.55,.45,.7),white)
    lights((3,-4,5),580,(.95,.98,1)); camera((4.2,-6.8,3.0),(0,1.2,1.3),36); render('basement-utility.png')
# 6 attic
def attic():
    clear(); setup((.72,.68,.6)); ground(mat('atticfloor',(0.65,0.52,0.36),.8))
    box('floor',(0,0,.1),(10,7,.18),wood)
    # sloped roof halves
    box('roofL',(-2.6,0,2.7),(6.5,7.4,.2),mat('roofin',(0.55,0.35,0.22),.8),rot=(0,-.52,0)); box('roofR',(2.6,0,2.7),(6.5,7.4,.2),mat('roofin2',(0.5,0.32,0.2),.8),rot=(0,.52,0))
    # trusses
    for y in (-2.8,-1.4,0,1.4,2.8):
        box('tie',(0,y,1.2),(7.6,.16,.24),wood); box('rafterL',(-2.2,y,2.55),(4.4,.14,.2),wood,rot=(0,-.52,0)); box('rafterR',(2.2,y,2.55),(4.4,.14,.2),wood,rot=(0,.52,0)); cyl('king',(0,y,2.0),.09,1.9,wood)
    # insulation rolls and stored boxes
    for x,y in [(-2,-1),(0,-1),(2,-1)]: ell('insul',(x,y,.42),(.9,.45,.22),insul)
    for i in range(3): box('carton',(-2.6+i*.7,1.6,.55),(.6,.6,.7),mat('carton'+str(i),(0.68,0.55,0.38),.85))
    # hanging light + vents
    cyl('cord',(0,0.2,2.4),.025,.9,char); ell('bulb',(0,0.2,1.9),(.16,.16,.16),mat('bulb',(1,0.9,0.6),.3,0,0,1,0,1.2))
    box('vent',(3.2,1.2,2.0),(.6,1.1,.08),steel,rot=(0,.9,0))
    for i in range(4): ell('fan',(2.0+i*.3,0.9,2.7-i*.13),(.25,.12,.05),steel)
    lights((3,-5,4),680,(1,.93,.8)); camera((4.0,-7.0,2.6),(0,0,1.35),36); render('attic-study.png')
# 7 landscape interface
def landscape():
    clear(); setup((.78,.86,.9)); ground()
    box('house',(4.6,2,1.5),(5,3.5,3),stone); box('roof',(4.6,2,3.25),(5.6,4.0,.22),roof)
    box('retain',(-1.2,-.4,.28),(7.2,.5,.55),mat('retain',(0.55,0.53,0.47),.85)); box('soil',(-1.2,-1,.32),(7.1,1.2,.48),soil)
    box('path',(0,-3.2,.02),(2.2,6,.06),path); box('step',(0,-.4,.18),(2.4,1,.32),stone)
    for i,x in enumerate((-4,-2.6,-1.2,.4,2.0)):
        ell('shrub',(x,-1.2,.86),(.55,.5,.55),forest)
    for x,y in [(-4.6,1.4),(3.8,-2.4)]: tree(x,y,.9)
    for i in range(6): cyl('fence',(-5+i*.7,3.2,.8),.07,1.5,wood); box('rail',(-3.25,3.2,1.1),(4.2,.08,.12),wood)
    for i in range(4): ell('stone',(-3+i*1.4,-2.2,.18),(.32,.24,.2),mat('stone'+str(i),(0.66,0.64,0.58),.8))
    lights((3,-6,6),680); camera((5.5,-9.2,4.6),(0,-.3,1.0),38); render('landscape-interface.png')
# 8 entry point concept
def entry():
    clear(); setup((.8,.85,.82)); ground(mat('g',(0.55,0.55,0.5),.8))
    box('wall',(0,1.5,2),(9,.4,4),stone); box('door',(-.2,.55,1.65),(2.2,.22,3.0),forest); box('trim',(-.2,.42,1.65),(2.5,.14,3.3),white)
    box('frame',(-.2,.32,1.65),(2.2,.1,3.0),glass); cyl('handle',(0.7,.24,1.65),.07,.5,steel)
    box('threshold',(-.2,.25,.16),(2.8,.9,.22),steel); box('step',(-.2,-.35,.07),(3.4,1.1,.16),stone)
    box('siding',(2.7,1.26,1.8),(2.6,.12,3.2),mat('siding',(0.76,0.75,0.68),.7))
    for z in (.5,1,1.5,2,2.5,3): box('lap',(2.7,1.19,z),(2.6,.06,.08),mat('lap',(0.58,0.6,0.54),.7))
    # conceptual highlight points on threshold perimeter + pipe penetration
    for i,(x,y,z) in enumerate([(-1.35,.2,.2),(.95,.2,.2),(-.2,-.2,.24),(2.6,.55,.9),(1.6,1.2,2.8)]):
        bpy.ops.mesh.primitive_torus_add(major_radius=.22,minor_radius=.04,location=(x,y,z),rotation=(math.radians(90),0,0)); bpy.context.object.data.materials.append(mat('ring'+str(i),(0.95,0.36,0.1),.3,0,0,1,0,.7))
    lights((4,-5,5),650); camera((3.8,-6.2,3.0),(0,.7,1.5),42); render('entry-point.png')
# 9 moisture concept
def moisture():
    clear(); setup((.76,.84,.88)); ground(mat('g',(0.55,0.58,0.58),.8))
    box('slab',(0,0,.25),(8,1.4,.5),mat('slab',(0.55,0.55,0.53),.85))
    # stylized wall assembly cross-section layers
    box('stud1',(-2.7,0,2.2),(.18,1.3,3.2),wood); box('stud2',(0,0,2.2),(.18,1.3,3.2),wood); box('stud3',(2.7,0,2.2),(.18,1.3,3.2),wood)
    box('sheath',(0,0.55,2.2),(8,.12,3.2),mat('sheath',(0.6,0.52,0.38),.8)); box('drywall',(0,-.58,2.2),(8,.12,3.2),mat('drywall',(0.88,0.87,0.82),.7))
    box('soilWet',(-3.2,-1.2,.3),(3.2,1.3,.6),mat('wetsoil',(0.19,0.15,0.11),.65))
    # droplets and moisture gradient band on assembly
    for i in range(10):
        x=-2.7+i*.6; y=.15+((i%3)-1)*.06; z=3.1-(i%4)*.55
        ell('drop',(x,y,z),(.08,.04,.17),drop); ell('damp',(x*0.9,.18,z-.28),(.34,.02,.42),mat('damp'+str(i),(0.35,0.48,0.55),.4,.1,0,.35))
    for i in range(5): ell('puddle',(-3.4+i*.45,-.9,.64),(.3,.22,.06),water)
    # vapor arrow chevrons stylized
    for i in range(4): cone('vapor',(-3.1+i*.65,0.1,1.65),(.22),.02,.4,mat('vapor',(0.65,0.85,0.95),.2,0,0,1,0,.35),(0,math.radians(90),0))
    lights((4,-5,6),620,(.9,.96,1)); camera((4.2,-7.2,3.2),(0,0,1.8),40); render('moisture-concept.png')
# bug builders
def bug(prefix,kind,x=0,y=0,z=.7,scale=1):
    if kind=='ant':
        m=ant; ell('abd',(x,y-.55*scale,z),(.32*scale,.46*scale,.28*scale),m); ell('thorax',(x,y+.05*scale,z+.03),(.24*scale,.3*scale,.22*scale),m); ell('head',(x,y+.52*scale,z+.06),(.27*scale,.25*scale,.23*scale),m)
        for sx in (-1,1):
            for j,yy in enumerate((-.35,-.05,.25)): cyl('leg',(x+sx*(.35+.2*(j==1))*scale,y+yy*scale,z-.15*scale),.035*scale,.85*scale,mat('legant',(0.13,0.07,0.05),.4),(0,sx*1.05,0))
            cyl('antenna',(x+sx*.2*scale,y+.72*scale,z+.35*scale),.028*scale,.65*scale,m,(math.radians(-55),sx*.35,0))
        ell('eye',(x-.15*scale,y+.62*scale,z+.18*scale),(.045*scale,.045*scale,.045*scale),white); ell('eye2',(x+.15*scale,y+.62*scale,z+.18*scale),(.045*scale,.045*scale,.045*scale),white)
    elif kind=='termite':
        m=term; ell('abd',(x,y-.5*scale,z),(.28*scale,.5*scale,.22*scale),m); ell('thorax',(x,y+.1*scale,z),(.22*scale,.28*scale,.19*scale),m); ell('head',(x,y+.5*scale,z),(.23*scale,.22*scale,.2*scale),m)
        ell('wingL',(x-.24*scale,y-.15*scale,z+.25*scale),(.24*scale,.75*scale,.025*scale),mat('wing',(0.86,0.9,0.86),.1,0,0,.35)); ell('wingR',(x+.24*scale,y-.15*scale,z+.25*scale),(.24*scale,.75*scale,.025*scale),mat('wing2',(0.86,0.9,0.86),.1,0,0,.35))
        for sx in (-1,1):
            for yy in (-.35,0,.3): cyl('leg',(x+sx*.25*scale,y+yy*scale,z-.12*scale),.03*scale,.65*scale,m,(0,sx*.95,0))
            cyl('antenna',(x+sx*.13*scale,y+.65*scale,z+.28*scale),.025*scale,.4*scale,m,(math.radians(-45),sx*.25,0))
    elif kind=='cockroach':
        m=cock; ell('body',(x,y-.15*scale,z),(.52*scale,.85*scale,.18*scale),m); ell('shield',(x,y+.45*scale,z+.05),(.42*scale,.32*scale,.15*scale),mat('shield',(0.28,0.17,0.08),.25,0,.4))
        ell('wingline',(x,y-.2*scale,z+.17*scale),(.03*scale,.75*scale,.025*scale),char)
        for sx in (-1,1):
            for i,yy in enumerate((-.45,-.05,.35)):
                cyl('leg',(x+sx*(.42+.22*(i==1))*scale,y+yy*scale,z-.06*scale),.04*scale,.9*scale,m,(0,sx*1.0,0.1*sx)); cyl('spine',(x+sx*.3*scale,y+yy*scale,z-.18*scale),.02*scale,.25*scale,m)
            cyl('antenna',(x+sx*.18*scale,y+.85*scale,z+.22*scale),.035*scale,1.5*scale,m,(math.radians(-78),sx*.32,0)); cyl('ant2',(x+sx*.28*scale,y+.82*scale,z+.2*scale),.03*scale,1.1*scale,m,(math.radians(-65),sx*.55,0))
    elif kind=='rodent':
        m=rodent; ell('body',(x,y-.05*scale,z),(.52*scale,.85*scale,.46*scale),m); ell('head',(x,y+.72*scale,z),(.4*scale,.42*scale,.36*scale),m); ell('snout',(x,y+1.05*scale,z-.05*scale),(.2*scale,.24*scale,.17*scale),m)
        for sx in (-1,1): ell('ear',(x+sx*.34*scale,y+.7*scale,z+.38*scale),(.22*scale,.08*scale,.25*scale),mat('mouseear',(0.55,0.43,0.38),.7)); ell('eye',(x+sx*.22*scale,y+.92*scale,z+.13*scale),(.06*scale,.05*scale,.06*scale),char); ell('paw',(x+sx*.32*scale,y+.4*scale,z-.4*scale),(.16*scale,.22*scale,.08*scale),m)
        ell('nose',(x,y+1.27*scale,z-.03*scale),(.07*scale,.06*scale,.06*scale),mat('nose',(0.72,0.45,0.45),.5))
        # tail made from linked tapered cylinders curving
        for i in range(6):
            a=(i/6)*1.9; cyl('tail',(x-.08*scale+i*.08*scale + .28*scale*math.sin(a), y-.85*scale-.28*scale*i, z-.02*scale+.1*scale*math.cos(a)), .085*scale*(1-i*.14), .38*scale, m, (math.radians(90),0,a*.4))
    elif kind=='spider':
        m=spider; ell('abd',(x,y-.35*scale,z),(.44*scale,.5*scale,.38*scale),m); ell('ceph',(x,y+.28*scale,z),(.3*scale,.32*scale,.26*scale),m)
        for sx in (-1,1):
            for i in range(4):
                ang=(i-1.5)*.36
                cyl('leg',(x+sx*.38*scale,y+.15*scale+(i-1.5)*.18*scale,z+.04*scale),.045*scale,.95*scale,m,(0,sx*(1.1+ang*.3),0)); cyl('leg2',(x+sx*.76*scale,y+.15*scale+(i-1.5)*.24*scale,z-.15*scale),.035*scale,.65*scale,m,(0,sx*.45,0))
            ell('eye',(x+sx*.12*scale,y+.5*scale,z+.14*scale),(.05*scale,.04*scale,.05*scale),white)
        ell('mark',(x,y-.3*scale,z+.35*scale),(.13*scale,.22*scale,.06*scale),mat('spidermark',(0.72,0.35,0.16),.5))
    return
def study(name,kind,bg=(.9,.88,.8),plinth=True,extras=None):
    clear(); setup(bg); ground(mat('gs'+name,(0.83,0.8,0.72),.8))
    if plinth: box('plinth',(0,0,.18),(6.4,4.2,.36),white)
    bug(name,kind,0,0,1.05,1.0)
    if extras=='termite': ell('woodpiece',(1.7,-.4,1.1),(.9,.45,.24),wood)
    if extras=='rodent': box('wallbase',(0,1.1,.8),(6,.3,1.6),mat('base',(0.75,0.72,0.65),.8))
    if extras=='spider': ell('web',(0,0,1.05),(2.2,2.2,.01),mat('webm',(0.9,0.92,0.95),.3,0,0,.25))
    lights((3,-5,6),650); camera((2.8,-6.6,3.2),(0,0,1.05),46); render(name)
# 10 equipment study
def equipment():
    clear(); setup((.86,.88,.82)); ground(mat('g',(0.75,0.74,0.68),.8))
    box('table',(0,0,.45),(7,4.2,.16),white); box('frame',(0,0,.2),(6.4,3.6,.3),forest)
    # clipboard + checklist sheet
    box('board',(-2.1,.3,.58),(1.7,2.2,.08),wood,rot=(0,0,.08)); box('paper',(-2.1,.32,.63),(1.45,1.95,.03),white,rot=(0,0,.08))
    for i in range(5): box('line',(-2.1,.7-i*.32,.655),(1.1,.06,.015),char,bev=0)
    cyl('clip',(-2.1,1.4,.64),.16,.12,steel)
    # flashlight
    cyl('torch',(0,1.1,.66),.16,1.5,char,(0,math.radians(90),.15)); cyl('torchlens',(.85,1.22,.66),.22,.16,mat('lens',(1,0.92,0.6),.15,0,0,1,0,1.0),(0,math.radians(90),.15))
    # moisture meter + probe
    box('meter',(1.1,-1.0,.62),(.65,1.1,.14),forest,rot=(0,0,-.15)); box('display',(1.08,-.82,.7),(.42,.34,.02),mat('disp',(0.75,0.9,0.3),.3,0,0,1,0,.4),rot=(0,0,-.15)); cyl('probe',(1.6,-1.3,.66),.05,1.0,steel,(0,math.radians(90),-.3))
    # inspection mirror, magnifier, gloves, hand light, sample vial
    cyl('mirrorhandle',(-.2,-.9,.65),.07,1.0,steel,(0,math.radians(90),.2)); cyl('mirror',(.42,-.75,.75),.3,.08,glass,(math.radians(78),0,.2))
    cyl('magrim',(2.4,.5,.64),.42,.08,char); cyl('maglens',(2.4,.5,.64),.35,.1,glass); cyl('maghandle',(2.4,.5,.64),.07,1.2,char,(0,math.radians(90),.35))
    for sx in (-1,1): ell('glove',(2.4,-1.5+sx*.3,.6),(.32,.48,.07),mat('glove',(0.2,0.4,0.85),.75))
    for i in range(3): cyl('vial',(0.6+i*.35,-1.7,.68),.12,.32,glass); cyl('vcap',(0.6+i*.35,-1.7,.86),.15,.1,char)
    lights((3,-4,6),680); camera((3.2,-6.2,3.7),(0,0,.6),42); render('inspection-equipment.png')
# 11 zone composition
def zones():
    clear(); setup((.78,.85,.83)); ground(mat('g',(0.4,0.48,0.38),.85))
    # conceptual site/building mini with colored torus zones at perimeter points
    box('house',(0,0,1.5),(6,4.4,3),stone); box('roof',(0,0,3.15),(6.8,5.2,.25),roof)
    for x in (-1.8,0,1.8): box('win',(x,-2.22,1.8),(1.1,.08,1.0),glass)
    box('door',(-2.0,-2.23,1.15),(1.0,.1,2.1),wood); box('walk',(-2,-3.2,.02),(1.6,2.6,.06),path)
    for i,(x,y,z,c) in enumerate([(-3.6,2.8,.45,'c'),(3.8,2.6,.5,'o'),(0,3.3,.3,'c'),(-3.8,-2.2,1.7,'o'),(3.7,-2.0,2.3,'c'),(1.2,0,3.7,'o'),(-1.4,1.8,3.55,'c')]):
        bpy.ops.mesh.primitive_torus_add(major_radius=.42,minor_radius=.07,location=(x,y,z),rotation=(math.radians(90),0,0)); bpy.context.object.data.materials.append(mat('zring'+str(i),(0.95,0.36,0.1) if c=='o' else (0.76,0.9,0.25),.25,0,0,1,0,.5))
    for x in (-4.2,4.2): tree(x,1.8,.8)
    lights((4,-5,7),700); camera((6.8,-9.0,5.2),(0,0,1.55),40); render('inspection-zones.png')

residential_ext(); commercial(); cutaway(); kitchen(); basement(); attic(); landscape(); entry(); moisture();
study('ant-study.png','ant',extras=None); study('termite-study.png','termite',extras='termite'); study('cockroach-study.png','cockroach'); study('rodent-study.png','rodent',extras='rodent'); study('spider-study.png','spider',extras='spider');
equipment(); zones()
