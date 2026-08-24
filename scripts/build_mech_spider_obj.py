#!/usr/bin/env python3
"""Generate a clean, editable OBJ approximation of the supplied white scouting mech."""
from math import cos, sin, pi, sqrt
from pathlib import Path

OUT = Path(__file__).parents[1] / 'assets' / 'white_scout_mech.obj'
MTL = OUT.with_suffix('.mtl')
verts, faces, groups = [], [], []
current = 'white_paint'

def use(name):
    global current
    current = name

def v(p):
    verts.append(p); return len(verts)

def face(ids):
    faces.append((current, ids))

def box(c, s, name=None):
    if name: use(name)
    x,y,z=c; a,b,d=(q/2 for q in s)
    ids=[v((x+sx*a,y+sy*b,z+sz*d)) for sx,sy,sz in [(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)]]
    for q in [(0,1,2,3),(4,7,6,5),(0,4,5,1),(3,2,6,7),(1,5,6,2),(0,3,7,4)]: face([ids[i] for i in q])

def cyl(c, r, h, axis='y', name=None, n=12):
    if name: use(name)
    x,y,z=c; rings=[]
    for t in (-h/2,h/2):
        ring=[]
        for i in range(n):
            q=2*pi*i/n; a,b=r*cos(q),r*sin(q)
            ring.append(v((x+a,y+t,z+b) if axis=='y' else (x+t,y+a,z+b) if axis=='x' else (x+a,y+b,z+t)))
        rings.append(ring)
    for i in range(n): face([rings[0][i],rings[0][(i+1)%n],rings[1][(i+1)%n],rings[1][i]])
    face(rings[0][::-1]); face(rings[1])

def wedge(c, s, tip, name=None):
    # tapered blade with rectangular root, pointed outer end; tip is absolute coordinate
    if name: use(name)
    x,y,z=c; a,b,d=(q/2 for q in s)
    base=[v((x-a,y-b,z-d)),v((x+a,y-b,z-d)),v((x+a,y+b,z-d)),v((x-a,y+b,z-d)),v((x-a,y-b,z+d)),v((x+a,y-b,z+d)),v((x+a,y+b,z+d)),v((x-a,y+b,z+d))]
    p1=v((tip[0],tip[1],tip[2]-d*.35)); p2=v((tip[0],tip[1],tip[2]+d*.35))
    # x-positive root end is elongated to point
    face([base[0],base[3],base[7],base[4]]); face([base[0],base[1],base[2],base[3]]); face([base[4],base[7],base[6],base[5]])
    for q in [(base[1],p1,p2,base[5]),(base[2],base[6],p2,p1),(base[1],base[2],p1),(base[5],p2,base[6])]: face(q)

def beam(a,b,r,name):
    # cylinder between points; only horizontal / x-z direction necessary
    ax,ay,az=a; bx,by,bz=b; dx,dy,dz=bx-ax,by-ay,bz-az
    # use simple oriented prism-like 8-sided cylinder using basis
    l=sqrt(dx*dx+dy*dy+dz*dz); ux,uy,uz=dx/l,dy/l,dz/l
    # stable basis
    px,pz=-uz,ux; py=0; qx,qy,qz=-uy*pz, uz*px-ux*pz, ux*py-uy*px
    use(name); rings=[]
    for pt in (a,b):
        ring=[]
        for i in range(8):
            t=2*pi*i/8; ring.append(v((pt[0]+r*(cos(t)*px+sin(t)*qx),pt[1]+r*(cos(t)*py+sin(t)*qy),pt[2]+r*(cos(t)*pz+sin(t)*qz))))
        rings.append(ring)
    for i in range(8): face([rings[0][i],rings[0][(i+1)%8],rings[1][(i+1)%8],rings[1][i]])
    face(rings[0][::-1]); face(rings[1])

# Fuselage: angular, armored, very low profile.
box((0,0.45,0),(2.55,.72,1.25),'white_paint')
box((.05,.83,.05),(1.7,.28,.9),'white_paint')
box((-.7,.3,-.62),(1.35,.5,.22),'dark_mechanics')
box((.6,.2,-.68),(.68,.46,.2),'dark_mechanics')
# cockpit/sensor hump and inset windshield
box((-.36,1.08,.02),(.65,.55,.68),'white_paint')
box((-.62,1.2,-.36),(.32,.31,.055),'dark_mechanics')
# rear gear housing
cyl((1.17,.52,.0),.53,.35,'x','dark_mechanics',16)
cyl((1.37,.52,-.02),.32,.42,'x','black_rubber',16)
cyl((1.60,.52,-.02),.12,.46,'x','red_accent',12)
# panels/red striping
box((-.98,.22,-.75),(.17,.12,.05),'red_accent')
box((.35,.1,-.77),(.13,.26,.05),'red_accent')
# dorsal antenna/fin
wedge((-.35,1.45,.08),(.24,.7,.18),(-.3,1.95,.08),'white_paint')

# paired forward scythe arms; long black lower blades and white upper booms.
for side in (-1,1):
    z=side*.58
    # shoulder gearbox and white pinned boom
    cyl((-.78,.63,z),.25,.23,'z','dark_mechanics',12)
    cyl((-.78,.63,z*1.15),.08,.30,'z','red_accent',12)
    beam((-.86,.72,z),(-2.2,.75,z*1.45),.13,'white_paint')
    cyl((-2.24,.73,z*1.45),.18,.32,'z','dark_mechanics',12)
    beam((-1.25,.25,z*1.05),(-2.4,-.35,z*1.4),.16,'dark_mechanics')
    wedge((-2.15,-.4,z*1.42),(.72,.16,.16),(-3.25,-.62,z*1.48),'black_rubber')
    box((-2.78,-.58,z*1.48),(.22,.08,.18),'red_accent')

# Two highly visible rear/side articulated blade legs.
for side in (-1,1):
    z=side*.72
    cyl((1.5,.52,z),.32,.25,'z','dark_mechanics',14)
    cyl((1.5,.52,z*1.15),.12,.33,'z','black_rubber',12)
    beam((1.58,.48,z),(2.05,.05,z*1.38),.18,'dark_mechanics')
    cyl((2.08,.03,z*1.38),.28,.28,'z','dark_mechanics',14)
    # white shin slants downward/outward, ending in red tip
    wedge((2.18,-.55,z*1.45),(.55,1.3,.27),(2.8,-1.35,z*1.62),'white_paint')
    box((2.76,-1.31,z*1.62),(.26,.23,.3),'red_accent')
    cyl((2.73,-1.16,z*1.55),.18,.38,'z','black_rubber',12)

# elevated outer flared fins create the distinctive crescent silhouette
for side in (-1,1):
    z=side*.78
    beam((1.18,.73,z),(2.35,1.14,z*1.28),.12,'white_paint')
    wedge((2.47,.75,z*1.3),(.45,1.05,.22),(2.9,1.65,z*1.45),'white_paint')
    cyl((2.25,.6,z*1.3),.2,.25,'z','dark_mechanics',12)

# Small fasteners across shell.
for x,y,z in [(-.9,.82,-.66),(-.4,.85,-.66),(.15,.86,-.65),(.7,.75,-.64),(-.9,.82,.66),(-.4,.85,.66),(.15,.86,.65),(.7,.75,.64)]:
    cyl((x,y,z),.035,.035,'z','black_rubber',8)

with MTL.open('w') as f:
    f.write('''newmtl white_paint\nKd 0.78 0.79 0.77\nKa 0.15 0.15 0.15\nNs 90\n\nnewmtl dark_mechanics\nKd 0.12 0.13 0.14\nKa 0.02 0.02 0.02\nNs 160\n\nnewmtl black_rubber\nKd 0.035 0.04 0.045\nKa 0.01 0.01 0.01\nNs 30\n\nnewmtl red_accent\nKd 0.55 0.025 0.02\nKa 0.1 0.005 0.005\nNs 100\n''')
with OUT.open('w') as f:
    f.write('# White articulated scout mech; generated from image-based reconstruction\nmtllib white_scout_mech.mtl\n')
    for x,y,z in verts: f.write(f'v {x:.6f} {y:.6f} {z:.6f}\n')
    last=None
    for material, ids in faces:
        if material != last: f.write(f'usemtl {material}\n'); last=material
        f.write('f '+' '.join(map(str,ids))+'\n')
print(f'Wrote {OUT} ({len(verts)} vertices, {len(faces)} faces)')
