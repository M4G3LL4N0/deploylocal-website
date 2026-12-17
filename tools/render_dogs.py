import bpy, math, os, time
from mathutils import Vector
OUT='/Users/matador/deploylocal-muse-worktree/site-source/assets/omega/goodstride'; os.makedirs(OUT,exist_ok=True)
def mat(name,c,rough=0.6):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes.get('Principled BSDF'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; return m
def ell(name,loc,scale,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,location=loc,rotation=rot,segments=24,ring_count=16); o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    return o
def cyl(name,loc,r,d,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.data.materials.append(m); return o
def cone(name,loc,r1,r2,d,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(radius1=r1,radius2=r2,depth=d,location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.data.materials.append(m); return o
def box(name,loc,scale,m,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(m); return o
def light(loc,en,size,col=(1,1,1)):
    bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.data.energy=en; l.data.size=size; l.data.color=col; l.rotation_euler=(math.radians(52),0,math.radians(20)); return l
def camera(loc,tgt,lens=40):
    bpy.ops.object.camera_add(location=loc); c=bpy.context.object; c.data.lens=lens; d=Vector(tgt)-Vector(loc); c.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=c; return c
def clear():
    bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
def setup():
    sc=bpy.context.scene; sc.render.resolution_x=1000; sc.render.resolution_y=700; sc.render.resolution_percentage=100
    try: sc.render.engine='BLENDER_EEVEE_NEXT'
    except Exception: sc.render.engine='BLENDER_EEVEE'
    sc.world.color=(0.5,0.55,0.48); return sc
def render(name):
    sc=bpy.context.scene; sc.render.filepath=os.path.join(OUT,name); t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',name,round(time.time()-t,1),'s')
def dog(cx,cy,coat,cream,size=1.0,sit=True,ears='fold',pose='stand',facing=0):
    m=mat('coat'+coat.__str__(),coat,0.75); mc=mat('cream'+cream.__str__(),cream,0.8); dark=mat('nose',(0.09,0.08,0.07),0.5); collar=mat('collar',(0.85,0.55,0.15),0.5)
    z0=0
    if sit:
        ell('body',(cx,cy,0.55*size),(0.55*size,0.48*size,0.52*size),m, (math.radians(18),0,0)); ell('chest',(cx,cy+0.3*size,0.62*size),(0.36*size,0.26*size,0.4*size),mc)
        ell('head',(cx+0.05*size,cy+0.42*size,1.12*size),(0.32*size,0.31*size,0.3*size),m); ell('muzzle',(cx+0.05*size,cy+0.68*size,1.04*size),(0.16*size,0.2*size,0.13*size),mc); ell('nose',(cx+0.05*size,cy+0.85*size,1.07*size),(0.055*size,0.04*size,0.045*size),dark)
        for ex in (-0.17,0.17): ell('eye',(cx+0.05*size+ex*size,cy+0.67*size,1.19*size),(0.035*size,0.025*size,0.035*size),dark)
        if ears=='fold': ell('earL',(cx-0.27*size,cy+0.45*size,1.26*size),(0.12*size,0.07*size,0.24*size),m,(0,0.35,0.2)); ell('earR',(cx+0.3*size,cy+0.47*size,1.26*size),(0.12*size,0.07*size,0.24*size),m,(0,-0.35,-0.2))
        elif ears=='up': cone('earL',(cx-0.19*size,cy+0.42*size,1.38*size),0.12*size,0.02*size,0.26*size,m,(-0.1,0.15,0)); cone('earR',(cx+0.22*size,cy+0.42*size,1.38*size),0.12*size,0.02*size,0.26*size,m,(-0.1,-0.15,0))
        else: ell('earL',(cx-0.28*size,cy+0.4*size,1.18*size),(0.11*size,0.1*size,0.28*size),m,(0,0.2,0)); ell('earR',(cx+0.3*size,cy+0.42*size,1.18*size),(0.11*size,0.1*size,0.28*size),m,(0,-0.2,0))
        for lx in (-0.24,0.24): cyl('frontleg',(cx+lx*size,cy+0.38*size,0.26*size),0.1*size,0.52*size,m); ell('paw',(cx+lx*size,cy+0.5*size,0.06*size),(0.13*size,0.2*size,0.07*size),mc)
        ell('hind',(cx-0.23*size,cy-0.25*size,0.37*size),(0.24*size,0.36*size,0.3*size),m); ell('hind2',(cx+0.23*size,cy-0.25*size,0.37*size),(0.24*size,0.36*size,0.3*size),m)
        cyl('tail',(cx+0.46*size,cy-0.34*size,0.5*size),0.07*size,0.55*size,m,(0.9,0,0.35)) if False else ell('tail',(cx+0.5*size,cy-0.38*size,0.56*size),(0.1*size,0.36*size,0.11*size),m,(0.5,0,-0.5))
    else:
        ell('body',(cx,cy,0.62*size),(0.6*size,0.92*size,0.34*size),m); ell('chest',(cx,cy+facing*0.55*size,0.62*size),(0.4*size,0.36*size,0.36*size),mc)
        for lx in (-0.3,0.3):
            for ly in (-0.55,0.55): cyl('leg',(cx+lx*size,cy+ly*size,0.28*size),0.085*size,0.56*size,m); ell('paw',(cx+lx*size,cy+ly*size+0.03*size,0.05*size),(0.11*size,0.16*size,0.06*size),mc)
        hz=0.92*size; hy=cy+facing*0.82*size
        ell('head',(cx,hy,hz),(0.3*size,0.3*size,0.28*size),m); ell('muzzle',(cx,hy+facing*0.24*size,hz-0.06*size),(0.16*size,0.18*size,0.13*size),mc); ell('nose',(cx,hy+facing*0.41*size,hz-0.03*size),(0.055*size,0.04*size,0.045*size),dark)
        for ex in (-0.16,0.16): ell('eye',(cx+ex*size,hy+facing*0.24*size,hz+0.06*size),(0.035*size,0.025*size,0.035*size),dark)
        if ears=='up': cone('earL',(cx-0.18*size,hy,hz+0.27*size),0.11*size,0.02*size,0.25*size,m,(-0.1,0.15,0)); cone('earR',(cx+0.18*size,hy,hz+0.27*size),0.11*size,0.02*size,0.25*size,m,(-0.1,-0.15,0))
        else: ell('earL',(cx-0.27*size,hy,hz+0.1*size),(0.11*size,0.09*size,0.24*size),m,(0,0.3,0)); ell('earR',(cx+0.27*size,hy,hz+0.1*size),(0.11*size,0.09*size,0.24*size),m,(0,-0.3,0))
        ell('tail',(cx,cy-facing*0.88*size,0.8*size),(0.1*size,0.34*size,0.11*size),m,(-0.5,0,0))
    # collar band
    ell('collar',(cx,cy+(0.42 if sit else 0.55*facing)*size,(0.88 if sit else 0.75)*size),(0.3*size,0.14*size,0.09*size) if False else (0.26*size,0.08*size,0.26*size),collar)
def backdrop(c=(0.93,0.87,0.75)):
    box('ground',(0,0,-0.05),(30,30,0.1),mat('ground',c,0.85)); box('backwall',(0,6,3),(30,0.2,7),mat('backwall',c,0.8))
def portrait(name,coat,cream,size,ears,sit):
    clear(); sc=setup(); backdrop((0.93,0.87,0.76)); dog(0,0,coat,cream,size,sit,ears);
    light((3,-4,5),500,4,(1,0.92,0.8)); light((-4,1,3),180,3,(0.85,0.9,1)); camera((2.6,-4.4,2.0),(0,0.2,0.85*size),42); render(name)
def studio():
    clear(); sc=setup(); backdrop((0.86,0.8,0.68)); box('mat',(0,0.2,0.02),(4.5,3.2,0.04),mat('mat',(0.4,0.52,0.37),0.8));
    for x,y in [(-2.2,1.2),(2.4,0.9),(-1.5,-1.4)]: cone('cone',(x,y,0.2),0.18,0.03,0.4,mat('orange',(0.9,0.52,0.2),0.5))
    # hoop
    bpy.ops.mesh.primitive_torus_add(major_radius=0.55,minor_radius=0.045,location=(1.8,-0.4,0.55),rotation=(math.radians(90),0,0)); o=bpy.context.object; o.data.materials.append(mat('hoop',(0.82,0.36,0.24),0.5))
    dog(-0.4,0.2,(0.62,0.4,0.22),(0.92,0.86,0.74),1.0,True,'fold'); light((3,-4,5),520,4,(1,0.93,0.82)); light((-3,1,3),180,2.5); camera((4.0,-5.2,2.5),(0,0.2,0.8),34); render('studio-indoor.png')
def field():
    clear(); sc=setup(); box('ground',(0,0,-0.05),(40,40,0.1),mat('grass',(0.42,0.52,0.32),0.9)); box('sky',(0,12,6),(40,0.2,14),mat('sky',(0.7,0.82,0.9),0.8));
    for x in (-7,-5.5,6,7.5): cone('fence',(x,2.5,0.6),0.1,0.08,1.2,mat('fence',(0.65,0.55,0.4),0.7)); box('rail',(0,2.5,0.85),(15,0.08,0.1),mat('rail',(0.65,0.55,0.4),0.7))
    for x,y in [(-2.3,-1),(2.2,-1.5),(0.2,-3)]: cone('cone',(x,y,0.16),0.15,0.02,0.32,mat('orange2',(0.9,0.55,0.22),0.5))
    dog(0.2,0.5,(0.72,0.58,0.4),(0.95,0.92,0.84),0.95,False,'up',pose='stand',facing=1); light((5,-5,7),700,5,(1,0.94,0.82)); camera((4.6,-6.2,2.9),(0,0.1,0.8),34); render('training-field.png')
def puppy():
    clear(); sc=setup(); backdrop((0.9,0.84,0.73)); box('mat',(0,0.2,0.02),(5,3.6,0.04),mat('mat2',(0.82,0.63,0.42),0.8));
    bpy.ops.mesh.primitive_torus_add(major_radius=0.45,minor_radius=0.05,location=(-1.8,0.7,0.45),rotation=(0,math.radians(90),0)); bpy.context.object.data.materials.append(mat('tunnel',(0.36,0.52,0.66),0.5))
    dog(-0.4,0.1,(0.84,0.62,0.38),(0.97,0.93,0.84),0.7,True,'fold'); dog(1.1,-0.2,(0.3,0.26,0.24),(0.85,0.8,0.72),0.55,True,'up'); light((3,-4,5),500,4,(1,0.93,0.82)); camera((3.6,-4.8,2.4),(0,0.2,0.6),34); render('puppy-class.png')
def equipment():
    clear(); sc=setup(); backdrop((0.88,0.82,0.7)); box('table',(0,0,0.4),(5,2.6,0.1),mat('table',(0.75,0.62,0.46),0.6));
    # treat pouch
    box('pouch',(-1.4,0.2,0.75),(0.9,0.5,0.6),mat('pouch',(0.46,0.55,0.36),0.8)); box('flap',(-1.4,0.2,1.06),(0.92,0.52,0.06),mat('flap',(0.36,0.45,0.28),0.7)); cone('cone2',(0.1,0.3,0.78),0.2,0.03,0.45,mat('orange3',(0.9,0.55,0.22),0.5)); cyl('target',(1.5,0.2,0.72),0.03,1.1,mat('stick',(0.55,0.4,0.28),0.5),(math.radians(70),0,0)); ell('targetball',(1.5,-0.25,1.02),(0.12,0.12,0.12),mat('ball',(0.86,0.38,0.28),0.5)); cyl('clicker',(-0.4,-0.5,0.5),0.08,0.06,mat('clicker',(0.2,0.3,0.45),0.5)); light((2,-4,5),460,4,(1,0.94,0.84)); camera((3.2,-4.5,2.7),(0,0,0.7),36); render('equipment-study.png')
def guide():
    clear(); sc=setup(); backdrop((0.92,0.87,0.76)); dog(-2.6,0.2,(0.62,0.4,0.22),(0.92,0.86,0.74),0.85,True,'fold'); dog(0,0.3,(0.24,0.22,0.2),(0.88,0.84,0.76),0.95,False,'up',facing=1); dog(2.6,0.2,(0.86,0.72,0.5),(0.97,0.94,0.86),0.7,True,'up'); light((4,-5,6),600,5,(1,0.93,0.82)); light((-4,1,3),160,3); camera((4.4,-7.2,2.8),(0,0.2,0.8),34); render('field-guide-lineup.png')
def human_kneel(cx,cy,shirt=(0.32,0.44,0.5),pants=(0.23,0.26,0.3),skin=(0.82,0.62,0.48)):
    ms=mat('shirt',shirt,0.8); mp=mat('pants',pants,0.8); mk=mat('skin',skin,0.7)
    ell('torso',(cx,cy,0.82),(0.3,0.24,0.48),ms,(0.12,0,0)); ell('head',(cx,cy+0.08,1.42),(0.21,0.2,0.23),mk)
    ell('hair',(cx,cy+0.02,1.53),(0.22,0.21,0.15),mat('hair',(0.28,0.2,0.14),0.8))
    ell('leg1',(cx-0.16,cy-0.15,0.3),(0.14,0.4,0.22),mp); ell('leg2',(cx+0.16,cy-0.1,0.3),(0.14,0.4,0.22),mp)
    cyl('arm',(cx+0.34,cy+0.15,0.98),0.075,0.62,ms,(0.4,0,0.65)); ell('hand',(cx+0.55,cy+0.38,0.84),(0.09,0.09,0.09),mk)
    box('pouch',(cx-0.36,cy-0.05,0.62),(0.24,0.18,0.26),mat('pouch2',(0.42,0.52,0.36),0.8))
def extra_portrait():
    portrait('dog-portrait-5.png',(0.5,0.46,0.42),(0.95,0.93,0.88),0.92,'fold',True)
def coaching():
    clear(); sc=setup(); backdrop((0.93,0.87,0.75)); box('mat',(0,0.2,0.02),(5.4,3.4,0.04),mat('mat3',(0.5,0.6,0.42),0.8))
    human_kneel(-1.3,0.4); dog(1.0,0.2,(0.72,0.58,0.4),(0.95,0.92,0.84),1.0,True,'up')
    light((3,-4,5),520,4,(1,0.93,0.82)); light((-3,1,3),180,2.5); camera((2.8,-5.0,2.3),(0,0.3,0.82),36); render('owner-coaching.png')
def sequence(frame):
    clear(); sc=setup(); backdrop((0.93,0.88,0.77)); box('mat',(0,0.2,0.02),(6.4,3.2,0.04),mat('matseq',(0.56,0.64,0.45),0.8))
    for x in (-2.4,2.4): cone('marker',(x,0.5,0.32),0.12,0.04,0.64,mat('marker',(0.9,0.62,0.2),0.5)); ell('top',(x,0.5,0.68),(0.13,0.13,0.13),mat('marker2',(0.86,0.36,0.24),0.5))
    if frame==1: dog(-1.5,0.2,(0.86,0.72,0.5),(0.97,0.94,0.86),0.9,True,'up')
    elif frame==2: dog(-0.2,0.1,(0.86,0.72,0.5),(0.97,0.94,0.86),0.9,False,'up',pose='stand',facing=1)
    else: dog(1.4,0.2,(0.86,0.72,0.5),(0.97,0.94,0.86),0.9,True,'up'); ell('reward',(1.85,0.35,0.92),(0.09,0.09,0.09),mat('reward',(0.86,0.36,0.24),0.5))
    light((4,-5,6),600,5,(1,0.93,0.82)); camera((3.0,-6.4,2.6),(0,0.2,0.7),36); render(f'training-sequence-{frame}.png')
portrait('dog-portrait-1.png',(0.62,0.4,0.22),(0.92,0.86,0.74),1.0,'fold',True)
portrait('dog-portrait-2.png',(0.26,0.24,0.22),(0.86,0.82,0.74),1.05,'up',False)
portrait('dog-portrait-3.png',(0.86,0.72,0.5),(0.97,0.94,0.86),0.72,'fold',True)
portrait('dog-portrait-4.png',(0.78,0.6,0.4),(0.95,0.92,0.84),0.82,'up',False)
studio(); field(); puppy(); equipment(); guide()
extra_portrait(); coaching(); sequence(1); sequence(2); sequence(3)
