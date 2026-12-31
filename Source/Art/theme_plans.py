"""Simple floor plans for the drafted themes. Run from the repository root; writes docs/images/plan_*.png and one tall sheet of all of them."""
import sys
from PIL import Image, ImageDraw, ImageFont
S=2; W=1080
def F(s,b=True): return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s*S)
# name: title, rule, height, floor colour, ways [(room, room, kind)], rooms {key: (x, y, w, h, label, small text, kind)}
P={
'04_last_broadcast':('The Last Broadcast','Rule: mend the message, one tape at a time',640,(70,86,104),
  [('pad','gate',0),('gate','yard',0),('yard','bunk',0),('yard','gen',0),('yard','radio',0),('radio','up',1),('radio','mach',1),('radio','cel',1),('radio','pad',2)],
  {'pad':(120,330,130,90,'Landing','way in',3),'gate':(285,330,90,60,'Gate','',0),'yard':(440,330,150,150,'Yard','the mast',0),'bunk':(440,150,190,90,'Bunkroom','tape',0),'gen':(440,520,190,90,'Generator','tape',0),
   'radio':(680,330,190,130,'Radio room','the desk',4),'up':(920,170,210,100,'Upstairs','a casket',1),'mach':(935,330,190,100,'Machines','the voice',1),'cel':(920,490,210,100,'Cellar','something',1)}),
'05_pirate_king':("Pirate King's Hoard",'Rule: the race. Somebody else is in here too',640,(110,86,58),
  [('cave','look',0),('look','hall',0),('look','bunk',0),('hall','bridge',0),('bunk','pay',0),('pay','bridge',0),('bridge','king',0),('king','vault',1),('king','cave',2)],
  {'cave':(110,330,140,100,'Sea cave','way in',3),'look':(290,330,130,80,'Lookout','',0),'hall':(480,190,210,100,'Signed traps','fast, risky',2),'bunk':(420,480,150,90,'Bunks','slow, safe',0),'pay':(600,480,160,90,'Paymaster','clues',0),
   'bridge':(680,330,130,80,'Bridge','',0),'king':(850,330,150,110,"King's room",'',4),'vault':(975,160,160,110,'The vault','?',1)}),
'06_fallen_noble':('The Fallen Noble','Rule: be a good guest, or else',640,(104,72,84),
  [('gate','hall',0),('hall','dine',0),('dine','gal',0),('gal','priv',1),('hall','kit',0),('kit','priv',1),('hall','guard',0),('priv','crypt',1),('crypt','gate',2)],
  {'gate':(110,330,140,90,'Gate','way in',3),'hall':(300,330,150,130,'Hall','the rules',0),'dine':(510,200,190,110,'Dining room','the dinner',4),'gal':(735,200,150,90,'Gallery','',0),'guard':(300,520,170,90,"Guards' wing",'keep out',2),
   'kit':(530,440,170,90,'Kitchens','servants’ stair',0),'priv':(790,370,180,110,'Private rooms','clues',0),'crypt':(965,220,160,110,'Chapel','the truth',1)}),
'07_toxic_works':('Toxic Works','Rule: filters are time. Power for two pumps of four',640,(70,98,70),
  [('gate','tank',0),('tank','home',0),('tank','inf',0),('tank','ctrl',0),('tank','chem',0),('ctrl','basin',1),('chem','basin',1),('basin','gate',2)],
  {'gate':(120,330,160,100,'Lockers','way in, filters',3),'tank':(380,330,190,150,'Settling tanks','walkways',0),'home':(330,140,170,90,'Homes','',0),'inf':(330,520,170,90,'Infirmary','clues',0),
   'ctrl':(660,190,180,100,'Control room','pumps',4),'chem':(660,470,180,100,'Chemicals','caustic',2),'basin':(925,330,190,170,'Deep basin','the truth',1)}),
'08_first_king':('Crypt of the First King','Rule: give each door what the painting asks for',640,(112,100,78),
  [('door','paint',0),('paint','hunt',1),('paint','gran',1),('paint','sing',1),('hunt','guard',0),('gran','guard',0),('sing','guard',0),('guard','king',1),('king','door',2)],
  {'door':(110,330,140,90,'Hidden door','way in',3),'paint':(320,330,170,130,'Paintings','',0),'hunt':(560,160,180,90,'Hunters','offer a hunt',0),'gran':(560,330,180,90,'Granary','offer food',0),'sing':(560,500,180,90,'Singers','offer a song',0),
   'guard':(780,330,150,140,"Guards' hall",'asleep',2),'king':(970,330,150,120,'The king','?',4)}),
}
KIND={0:None,1:(58,50,74),2:(128,62,54),3:(84,84,84),4:(172,132,56)}
def plan(k):
    title,rule,h,col,ways,rooms=P[k]; H=h+150; im=Image.new('RGB',(W*S,H*S),(34,32,34)); d=ImageDraw.Draw(im); oy=110
    def c(q): x,y,*_=rooms[q]; return x*S,(y+oy-40)*S
    for a,b,t in ways:
        (x1,y1),(x2,y2)=c(a),c(b)
        if t==2: yb=(h+oy-10)*S; pts=[(x1,y1),(x1,yb),(x2,yb),(x2,y2)]; d.line(pts,fill=(96,150,110),width=10*S,joint='curve')
        else: d.line([(x1,y1),(x2,y1) if abs(x1-x2)<40*S else (x1,y1),(x2,y2)] if abs(x1-x2)<40*S else [(x1,y1),((x1+x2)//2,y1),((x1+x2)//2,y2),(x2,y2)],fill=tuple(int(v*.8) for v in col) if t==0 else (150,120,190),width=(26 if t==0 else 14)*S,joint='curve')
    for q,(x,y,w,hh,l,s,kd) in rooms.items():
        x,y=c(q); f=KIND[kd] or col; d.rounded_rectangle([x-w*S//2,y-hh*S//2,x+w*S//2,y+hh*S//2],14*S,fill=f,outline=(14,12,14),width=5*S)
        sz=21
        while d.textlength(l,font=F(sz))>(w-16)*S: sz-=1
        dy=-13 if s else 0; d.text((x,y+dy*S),l,font=F(sz),fill='white',anchor='mm',stroke_width=2*S,stroke_fill=(20,18,20))
        if s:
            sz=16
            while d.textlength(s,font=F(sz,False))>(w-14)*S: sz-=1
            d.text((x,y+14*S),s,font=F(sz,False),fill=(232,226,214),anchor='mm')
    d.text((24*S,14*S),title,font=F(34),fill=(255,214,120)); d.text((24*S,60*S),rule,font=F(20,False),fill=(222,214,204))
    return im.resize((W,H),Image.LANCZOS)
if __name__=='__main__':
    ims=[]
    for k in P: i=plan(k); i.save(f'docs/images/plan_{k}.png',optimize=True); ims.append(i)
    if len(sys.argv)>1:
        o=Image.new('RGB',(W,sum(i.height for i in ims)+20*(len(ims)-1)+46),(12,12,12)); y=0
        for i in ims: o.paste(i,(0,y)); y+=i.height+20
        ImageDraw.Draw(o).text((W//2,y+10),'green: the short way out    purple: locked or a mystery    red: danger    gold: the heart of it',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',19),fill=(220,214,204),anchor='mm'); o.save(sys.argv[1],optimize=True)
