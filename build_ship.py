from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import math, random, io, base64, subprocess, zipfile, json, struct
import imageio_ffmpeg
root=Path(__file__).parent
A=128; B=68; OZ=34; OX=64
v={}
def P(x,y,z,c):
 if -OX<=x<OX and -OZ<=y<OZ and 0<=z<96: v[(x,y,z)]=c
gold=['#8d4b16','#b36e22','#e0a738','#ffd06a','#fff1a4']
wood=['#493033','#613632','#784232','#905439','#a6623a']
red=['#63212d','#902637','#ab343c','#c64a42']
ink=['#1a1b2f','#22223a','#2b2941','#333047','#40354a']
def lerp(a,b,t):return a+(b-a)*t
def interp(x,points):
 if x<=points[0][0]: return points[0][1]
 for (a,b),(c,d) in zip(points,points[1:]):
  if x<=c:return lerp(b,d,(x-a)/(c-a))
 return points[-1][1]
def line(p,q,c,r=0):
 n=max(abs(b-a) for a,b in zip(p,q))
 for i in range(n+1):
  u=tuple(round(lerp(a,b,i/max(1,n))) for a,b in zip(p,q))
  for dx in range(-r,r+1):
   for dy in range(-r,r+1):
    for dz in range(-r,r+1):
     if dx*dx+dy*dy+dz*dz<=r*r:P(u[0]+dx,u[1]+dy,u[2]+dz,c)
def box(x1,x2,y1,y2,z1,z2,c):
 for z in range(z1,z2+1):
  for y in range(y1,y2+1):
   for x in range(x1,x2+1):P(x,y,z,c)
def radius(x):return interp(x,[(-48,2),(-44,9),(-37,15),(-22,18),(5,19),(22,16),(36,10),(49,2)])
def deck(x):return round(interp(x,[(-48,24),(-39,23),(-30,18),(-21,15),(17,15),(30,18),(41,22),(49,26)]))
for x in range(-48,50):
 d=deck(x); w=radius(x)
 for z in range(1,d+1):
  half=int(w*(.34+.66*(min(z/17,1)**.64)))
  if x>=34 and z<round((x-34)*.57): continue
  if x<=-39 and z<round((-39-x)*.32): continue
  for y in range(-half,half+1):
   if z<d-1 and abs(y)<half-1 and z>3:continue
   g=(x*43+abs(y)*7+z*29)%19
   if z==d:c=['#9e603a','#b87948','#b16c40','#a66540'][(y//3+(x//13)%2)%4]
   elif z in [d-1,d-4]:c=gold[3 if z==d-1 else 2]
   elif d-8<=z<=d-5:c=red[(x//7+int(g==1))%4]
   elif z in [4,7] or z%4==2:c=wood[1]
   else:c=wood[2+int((x//9+z//5)%5==0)]
   P(x,y,z,c)
# raised golden beak, broad facets on both sides
for x in range(29,59):
 top=round(interp(x,[(29,18),(40,22),(49,26),(55,29),(58,33)]))
 bot=round(interp(x,[(29,14),(38,8),(43,8),(47,14),(53,24),(58,32)]))
 half=round(interp(x,[(29,12),(41,6),(49,4),(55,2),(58,0)]))
 for y in range(-half,half+1):
  for z in range(bot,top+1):
   band=(z-bot)/max(1,top-bot)
   c=gold[4 if z==top else (3 if band>.72 else (2 if (x+z//3)%10>3 else 1))]
   if abs(y)==half or z>=top-2 or z<=bot+1:P(x,y,z,c)
# rail, posts, square stern cabin + lanterns
for side in [-1,1]:
 for x in range(-46,48):
  y=side*max(1,int(radius(x))-1); z=deck(x)
  P(x,y,z+4,gold[2]); P(x,y,z+5,gold[3])
  if (x+46)%5==0: line((x,y,z+1),(x,y,z+4),red[1]);P(x,y,z+4,gold[4])
 for x in [-29,-16,-3,10,22]:
  y=side*int(radius(x)); z=deck(x)-6
  for dz in range(-2,3):
   for dx in range(-3,4):
    P(x+dx,y,z+dz,gold[3 if dz>0 else 1])
    if abs(dx)<3 and abs(dz)<2:P(x+dx,y+side,z+dz,'#222038')
  for j in range(0,4):
   yy=y+side*(j+1)
   for zz in [-1,0,1]:
    for xx in [-1,0,1]:P(x+xx,yy,z+zz,'#383743' if (xx+zz+j)%3==0 else '#575160')
   if j>=2:P(x,yy,z,'#161724')
box(-43,-32,-8,8,23,29,'#793144')
for x in [-41,-37,-33]:
 for y in [-8,8]:
  box(x,x+1,y,y,25,27,'#ffcc64')
for x in range(-44,-30):
 for y in range(-10,11):
  P(x,y,30-(abs(y)//6),gold[2] if x in [-44,-31] or abs(y)>8 else ('#a94147' if y%3 else '#c5564b'))
for y in [-9,9]:
 line((-44,y,25),(-44,y,33),gold[1])
 for z,w in [(33,1),(34,2),(35,2),(36,1)]:
  box(-44-w,-44+w,y-w,y+w,z,z,gold[4] if z==35 else gold[2])
# rigging and mast
for mx,z1,z2,r in [(-26,21,73,1),(5,16,83,1)]:
 line((mx,0,z1),(mx,0,z2),gold[2],r)
 line((mx+1,0,z1),(mx+1,0,z2-1),gold[3])
 for z in [z1+2,z1+4,z2-10,z2-2,z2]:line((mx,0,z),(mx,0,z),gold[3],2)
 for yy in [-1,1]:
  line((mx,0,z2-9),(mx-14,14*yy,deck(mx-14)+4),'#a97a43')
  line((mx,0,z2-6),(mx+13,15*yy,deck(mx+13)+4),'#c99955')
  line((mx-4,0,z2-11),(mx-14,14*yy,deck(mx-14)+4),'#6b503d')
# Curved square sails; bow x+; each horizontal slice contains a cambered strip.
glyph={
'H':['101','101','111','101','101'],'a':['000','011','101','101','011'],
'V':['101','101','101','101','010'],'i':['010','000','010','010','010'],
'L':['100','100','100','100','111'],'u':['000','101','101','101','011'],
'k':['100','101','110','110','101']}
def sail(mx,za,zb,w,mark=False):
 cache={}
 for z in range(za,zb+1):
  t=(z-za)/(zb-za)
  ww=round(w*(.66+.34*math.sin(t*math.pi*.89))-(2 if z==za else 0))
  for y in range(-ww,ww+1):
   if t<.12 and abs(y)<2: continue
   u=y/max(1,ww)
   x=mx+round((6.6*math.sin(math.pi*t)**.9)*(1-.72*u*u)+1.4*u+1.1*(1-t))
   cache[(y,z)]=x
   stripe=(abs(y+3)//5)%4
   c=ink[(stripe+int(y>3))%4]
   if z==za or z==zb or abs(y)==ww:c=gold[2 if z==zb or y>0 else 1]
   for dx in [0,1]:P(x+dx,y,z,c)
 for y in range(-w,w+1):P(mx,y,zb+1,gold[2 if y%5 else 3])
 for y in [-w,w]:line((mx,y,zb+1),(mx,y,zb+1),gold[3],1)
 def paint(y,z,c):
  x=cache.get((y,z))
  if x is not None:P(x-1,y,z,c)
  bx=cache.get((-y,z))
  if bx is not None:P(bx+2,-y,z,c)
 if mark:
  for word,top in [('HaVi',55),('Luka',44)]:
   for i,char in enumerate(word):
    for row,cells in enumerate(glyph[char]):
     for col,dot in enumerate(cells):
      if dot=='1':
       for d1 in [0,1]:
        for d2 in [0,1]:paint(i*8+col*2-15+d1,top-2*row-d2,gold[4 if row==0 else 3])
  for y in range(-5,6):
   for z in [57,58,59]:
    if abs(y)<4 or z==59:paint(y,z,gold[3])
   if y in [-5,0,5]:paint(y,60,gold[4]);paint(y,61,gold[4])
sail(-26,34,57,17)
sail(-26,61,68,11)
sail(5,31,62,24,True)
sail(5,66,76,16)
# black swallowtail pennant with gold edging
for y in range(1,25):
 base=79+int(1.8*math.sin(y*.34))
 span=5-int(y/10)
 for z in range(base,base+span+1):
  if y>18 and abs(z-(base+span/2))<1.0:continue
  P(5+round(2*math.sin(y*.27)),y,z,gold[3] if z in [base,base+span] else ink[0])
for y in range(-11,0):
 for k in range(3):P(-26,y,70+k+round(math.sin(y*.6)),red[2+k%2])
# Avatar: broad boots, blue trousers, orange top and yellow cap.
for x,y in [(43,3),(49,-2)]:box(x-2,x+1,y-1,y+2,25,26,'#412c2d')
line((43,4,27),(45,2,33),'#284778',1)
line((49,-1,27),(46,1,33),'#285b93',1)
for z in range(33,39):
 box(44,48,-1,3,z,z,'#f28635' if z>34 else '#bc4c2e')
line((45,-2,37),(43,-3,35),'#c9552d',1);line((43,-3,35),(44,-1,34),'#e6a76a',1)
line((47,3,37),(49,5,36),'#e17735',1);line((49,5,36),(48,3,34),'#eead72',1)
for z in range(39,45):
 w=2 if z in [39,44] else 3
 box(47-w,47+w,1-w,1+w,z,z,'#edab73' if z>39 else '#cf8c5d')
 P(49,1+w,z,'#f9be88')
P(50,3,42,'#342430');P(51,2,41,'#f2ad77');P(50,-1,42,'#342430');P(50,-1,43,'#634337');P(50,3,43,'#634337');P(50,1,40,'#a66a52')
for z in range(44,48):
 w=3 if z>46 else 4
 box(46-w,46+w,1-w,1+w,z,z,'#ffd366' if z>45 else '#d89729')
box(50,52,-2,4,44,44,'#f4b849')
P(47,5,45,'#ffec99');P(46,4,47,'#fff1a1')
# atlas (stack bottom to top), and high-contrast pixels at silhouette edges
ZMAX=max(z for x,y,z in v)+1
layers=[Image.new('RGBA',(A,B)) for _ in range(ZMAX)]
def shade(c,f):
 return tuple(min(255,max(0,round(int(c[i:i+2],16)*f))) for i in (1,3,5))
for (x,y,z),c in v.items():
 above=(x,y,z+1) in v
 f=0.88 if above else 1.02
 if not above and ((x-1,y,z) not in v or (x,y-1,z) not in v):f=1.08
 if above and (x,y-1,z) not in v and (x-1,y,z) not in v:f=.86
 layers[z].putpixel((x+OX,y+OZ),(*shade(c,f),255))
atlas=Image.new('RGBA',(A*8,B*((ZMAX+7)//8)))
for z,l in enumerate(layers):atlas.paste(l,((z%8)*A,(z//8)*B))
atlas.save(root/'HaVi-Luka-slices.png',optimize=True)
# build actual voxel mesh GLB with only exposed faces
dirs=[((1,0,0),[(1,0,0),(1,1,0),(1,1,1),(1,0,1)],1.00),((-1,0,0),[(0,0,0),(0,0,1),(0,1,1),(0,1,0)],.78),
((0,1,0),[(0,1,0),(0,1,1),(1,1,1),(1,1,0)],.87),((0,-1,0),[(0,0,0),(1,0,0),(1,0,1),(0,0,1)],.94),
((0,0,1),[(0,0,1),(1,0,1),(1,1,1),(0,1,1)],1.08),((0,0,-1),[(0,0,0),(0,1,0),(1,1,0),(1,0,0)],.69)]
from array import array
p=array('f');col=bytearray();idx=array('I')
def lin8(x):
 x=x/255
 return round(255*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4))
for (x,y,z),c in v.items():
 for (dx,dy,dz),corners,k in dirs:
  if (x+dx,y+dy,z+dz) in v:continue
  j=len(p)//3
  for a,b,d in corners:p.extend(((x+a)*.065,(z+d)*.065,-(y+b)*.065))
  col.extend(bytes((*map(lin8,shade(c,k)),255))*4); idx.extend((j,j+1,j+2,j,j+2,j+3))
def align(b,pad=b'\0'):return b+pad*((-len(b))%4)
blobs=[p.tobytes(),bytes(col),idx.tobytes()]
ofs=[0,len(blobs[0]),len(blobs[0])+len(blobs[1])]
data=b''.join(blobs)
sc={'asset':{'version':'2.0','generator':'HaVi Luka voxel slice source'},'extensionsUsed':['KHR_materials_unlit'],'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'name':'HaVi Luka','mesh':0}],'materials':[{'name':'Pixel palette and face shading','extensions':{'KHR_materials_unlit':{}}}], 'meshes':[{'primitives':[{'material':0,'attributes':{'POSITION':0,'COLOR_0':1},'indices':2}]}],'buffers':[{'byteLength':len(data)}],'bufferViews':[dict(buffer=0,byteOffset=o,byteLength=len(b),target=t) for o,b,t in zip(ofs,blobs,[34962,34962,34963])],'accessors':[{'bufferView':0,'componentType':5126,'type':'VEC3','count':len(p)//3,'min':[min(p[i::3]) for i in range(3)],'max':[max(p[i::3]) for i in range(3)]},{'bufferView':1,'componentType':5121,'type':'VEC4','normalized':True,'count':len(col)//4},{'bufferView':2,'componentType':5125,'type':'SCALAR','count':len(idx)}]}
h=align(json.dumps(sc,separators=(',',':')).encode(),b' ')
with open(root/'HaVi-Luka.glb','wb') as f:
 f.write(struct.pack('<4sII',b'glTF',2,12+8+len(h)+8+len(data)))
 f.write(struct.pack('<I4s',len(h),b'JSON')+h+struct.pack('<I4s',len(data),b'BIN\0')+data)
# low-res turntable, pixel scaling retained
W=248;H=248;S=1.58;EL=.58;STEP=1.44;CX=123;CY=195
D=ImageDraw.Draw
bg=Image.new('RGB',(W,H))
d=D(bg)
for y in range(H):
 t=y/H
 a=(20,27,59);b=(110,72,102)
 rgb=tuple(round(lerp(a[i],b[i],t)) for i in range(3)) if y<184 else (21,47,76)
 d.line((0,y,W,y),fill=rgb)
rr=random.Random(19)
for _ in range(84):
 x=rr.randint(1,247);y=rr.randint(2,180)
 d.point((x,y),fill=rr.choice(['#7c7297','#433d6c','#555180','#8e759c']))
d.ellipse((185,121,220,156),fill='#c98076')
for y in range(134,157,3):d.line((187,y,218,y),fill='#d68f79',width=1)
for y,palette in [(169,'#514460'),(176,'#433e59'),(183,'#2f3b55')]:
 for x in range(W):
  z=round(5*math.sin(x*.048+y)+3*math.sin(x*.13-y)+(4 if x>180 else -3))
  d.line((x,y+z,x,183),fill=palette)
for y in range(185,248):
 t=(y-185)/63
 d.line((0,y,W,y),fill=tuple(round(lerp(a,b,t)) for a,b in zip((36,63,90),(20,39,68))))
specks=[(rr.randrange(248),rr.randrange(187,247),rr.randrange(1,11),rr.choice(['#3b6385','#4b749a','#587895','#696d86'])) for _ in range(105)]
SS=3
def frame(a,phase):
 im=bg.copy().convert('RGBA'); draw=D(im)
 for x,y,w,c in specks:
  q=(x+round(3*math.sin(phase+y*.25)))%W
  draw.line((q,y,min(W-1,q+w),y),fill=c)
 bob=1.3*math.sin(phase*2)
 draw.ellipse((36,190,211,212),fill='#152d4a')
 im=im.resize((W*SS,H*SS),Image.Resampling.NEAREST)
 t=math.radians(a);c=math.cos(t);s=math.sin(t)
 for z,l in enumerate(layers):
  zh=CY+bob-z*STEP
  m=(c/S,s/(S*EL),OX-c*CX/S-s*zh/(S*EL),-s/S,c/(S*EL),OZ+s*CX/S-c*zh/(S*EL))
  y0=max(0,math.floor((zh-63)*SS)); y1=min(H*SS,math.ceil((zh+63)*SS))
  if y1<=y0: continue
  fine=(m[0]/SS,m[1]/SS,m[2]+m[1]*(y0/SS),m[3]/SS,m[4]/SS,m[5]+m[4]*(y0/SS))
  o=l.transform((W*SS,y1-y0),Image.Transform.AFFINE,fine,Image.Resampling.NEAREST)
  im.alpha_composite(o,(0,y0+SS)); im.alpha_composite(o,(0,y0))
 draw=D(im)
 for j in range(50):
  u=j/49; x=int(43+162*u); y=198+int(3*math.sin(u*20+phase))+int(2*math.cos(u*45+phase*2))
  amount=.38+.32*math.sin(j*2.37+phase*2)
  color=shade(['#5688a6','#78abc0','#a2c8ca'][j%3],.58+.42*amount)
  draw.line((x*SS,y*SS,(x+1+int(j%4==0))*SS,y*SS),fill=color,width=SS)
 # restrained title, orthographic test label
 draw.text((13*SS,12*SS),'HaVi Luka',font=font,fill='#ffdb88')
 draw.text((13*SS,29*SS),'SPRITE STACK / 02',font=small,fill='#ddd4e4')
 return im.convert('RGB')
try:
 font=ImageFont.truetype('C:/Windows/Fonts/georgiab.ttf',14*SS);small=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',7*SS)
except OSError:font=small=ImageFont.load_default()
frame(41,0).resize((744,744),Image.Resampling.NEAREST).save(root/'HaVi-Luka-cover.png')
cmd=[imageio_ffmpeg.get_ffmpeg_exe(),'-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W*SS}x{H*SS}','-r','48','-i','-','-an','-vcodec','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',str(root/'HaVi-Luka-turntable.mp4')]
with subprocess.Popen(cmd,stdin=subprocess.PIPE) as ff:
 for i in range(288):
  u=i/288
  ff.stdin.write(frame(41+360*u,2*math.pi*u).tobytes())
 ff.stdin.close()
 assert ff.wait()==0
 atlas_bytes=(root/'HaVi-Luka-slices.png').read_bytes()
data_uri='data:image/png;base64,'+base64.b64encode(atlas_bytes).decode()
html='''<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width, initial-scale=1"><title>HaVi Luka | Sprite Stack</title>
<style>*{box-sizing:border-box}body{background:#10192b;color:#f7daa5;margin:0;display:grid;place-items:center;min-height:100svh;font:16px system-ui}.card{width:min(94vw,660px);padding:18px;background:#172338;border-radius:20px}header{display:flex;justify-content:space-between;align-items:center;padding:0 0 12px}h1{margin:0;font:700 26px Georgia}small{color:#bfc9dc}canvas{display:block;width:100%;aspect-ratio:1;image-rendering:auto;background:#273853;border-radius:14px;touch-action:none;cursor:grab}canvas:active{cursor:grabbing}footer{display:flex;gap:8px;padding-top:12px;flex-wrap:wrap}button{color:#f6d596;background:#263650;border:1px solid #465577;border-radius:9px;padding:10px;cursor:pointer}</style>
<div class=card><header><h1>HaVi Luka</h1><small>SPRITE STACK · LAYER_COUNT layers</small></header><canvas id=c width=768 height=768></canvas><footer><button id=spin>Pause / Spin</button><button id=reset>Reset view</button><button id=layers>Explode layers</button></footer></div>
<script>
const c=document.querySelector('canvas'),x=c.getContext('2d'),atlas=new Image();atlas.src='ATLAS_DATA';
let a=41*Math.PI/180,last=0,auto=true,explode=false,gap=1.42,target=1.42,drag=false,sx=0;
const reset=document.getElementById('reset'),spin=document.getElementById('spin'),layers=document.getElementById('layers');
spin.onclick=()=>auto=!auto;reset.onclick=()=>{a=41*Math.PI/180;auto=false;explode=false;target=1.42;layers.textContent='Explode layers'};
layers.onclick=()=>{explode=!explode;target=explode?2.14:1.42;layers.textContent=explode?'Stack layers':'Explode layers'};
c.onpointerdown=e=>{drag=true;auto=false;sx=e.clientX;c.setPointerCapture(e.pointerId)};
c.onpointermove=e=>{if(drag){a+=(e.clientX-sx)*.012;sx=e.clientX}};
c.onpointerup=c.onpointercancel=()=>{drag=false};
function frame(ms){let dt=last?Math.min(40,ms-last):0;last=ms;if(auto)a+=dt*(Math.PI/3000);gap+=(target-gap)*.14;
const SS=c.width/256;x.setTransform(SS,0,0,SS,0,0);x.imageSmoothingEnabled=false;const grad=x.createLinearGradient(0,0,0,256);grad.addColorStop(0,'#1b2444');grad.addColorStop(.72,'#685472');grad.addColorStop(.73,'#264564');grad.addColorStop(1,'#172d48');x.fillStyle=grad;x.fillRect(0,0,256,256);x.fillStyle='#162e48';x.beginPath();x.ellipse(128,204,87,10,0,0,Math.PI*2);x.fill();
const S=1.62,e=.58,C=Math.cos(a),T=Math.sin(a);
if(atlas.complete)for(let z=0;z<LAYER_COUNT;z++){x.setTransform(SS*S*C,SS*S*e*T,-SS*S*T,SS*S*e*C,SS*128,SS*(200-z*gap));x.drawImage(atlas,z%8*128,Math.floor(z/8)*68,128,68,-64,-34,128,68);x.setTransform(SS*S*C,SS*S*e*T,-SS*S*T,SS*S*e*C,SS*128,SS*(199-z*gap));x.drawImage(atlas,z%8*128,Math.floor(z/8)*68,128,68,-64,-34,128,68);}
x.resetTransform();requestAnimationFrame(frame)}requestAnimationFrame(frame);
</script>'''.replace('LAYER_COUNT',str(ZMAX)).replace('ATLAS_DATA',data_uri)
(root/'HaVi-Luka-preview.html').write_text(html,encoding='utf8')
(root/'README.txt').write_text(f'''HaVi Luka / sprite-stacked voxel model
Open HaVi-Luka-preview.html in a browser; drag to rotate. Explode layers reveals the PNG stack.
HaVi-Luka-slices.png: {ZMAX} vertically ordered layers, 128x68 pixels per cell; 8 columns (row-major, bottom first).
HaVi-Luka.glb: true voxel mesh, units = meters; Y-up, bow toward +X. Vertex colors with unlit material.
No reference image embedded. Geometry and ship livery are constructed programmatically.
''',encoding='utf8')
with zipfile.ZipFile(root/'HaVi-Luka-assets.zip','w',zipfile.ZIP_DEFLATED) as f:
 for n in ['HaVi-Luka.glb','HaVi-Luka-preview.html','HaVi-Luka-slices.png','HaVi-Luka-cover.png','README.txt',Path(__file__).name]:
  f.write(root/n,n)
print(json.dumps({'voxels':len(v),'layers':ZMAX,'triangles':len(idx)//3,'sizes':{p.name:p.stat().st_size for p in root.glob('HaVi-*')}}))
