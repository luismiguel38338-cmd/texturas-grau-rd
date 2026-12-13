#!/usr/bin/env python3
"""Genera iconos y texturas de ejemplo originales para Texturas Grau RD."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(s): return ImageFont.truetype(BOLD, s)

def moto(draw, cx, cy, scale, color=(230,0,24), wheel=(240,240,240)):
    """Moto estilizada dibujada por código."""
    s = scale
    for wx in (cx-150*s, cx+150*s):
        draw.ellipse([wx-62*s, cy-62*s, wx+62*s, cy+62*s], outline=wheel, width=max(2,int(16*s)))
        draw.ellipse([wx-14*s, cy-14*s, wx+14*s, cy+14*s], fill=color)
    pts = [(cx-150*s,cy),(cx-40*s,cy-95*s),(cx+55*s,cy-95*s),(cx+150*s,cy),
           (cx+95*s,cy-130*s),(cx+150*s,cy-175*s)]
    draw.line(pts[:4], fill=color, width=max(2,int(26*s)), joint="curve")
    draw.line([(cx+55*s,cy-95*s),(cx+120*s,cy-165*s)], fill=color, width=max(2,int(20*s)))
    draw.line([(cx-115*s,cy-118*s),(cx-5*s,cy-118*s)], fill=wheel, width=max(2,int(18*s)))  # asiento
    draw.line([(cx+120*s,cy-165*s),(cx+170*s,cy-185*s)], fill=wheel, width=max(2,int(14*s)))  # manubrio

def icono(size, path):
    img = Image.new("RGB", (size,size), (8,8,8)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([size*.04,size*.04,size*.96,size*.96], radius=size*.18, outline=(230,0,24), width=max(2,size//40))
    moto(d, size/2, size*.60, size/512)
    d.text((size/2, size*.86), "GRAU RD", font=font(size//11), fill=(255,255,255), anchor="mm")
    img.save(path)

for sz, name in [(512,"iconos/icono-512.png"),(192,"iconos/icono-192.png"),(180,"iconos/apple-touch-icon.png"),(64,"favicon.png")]:
    icono(sz, os.path.join(BASE,name))

# OG image
img = Image.new("RGB",(1200,630),(8,8,8)); d=ImageDraw.Draw(img)
for i in range(0,1200,60): d.line([(i,630),(i+300,0)], fill=(40,0,6), width=22)
moto(d, 600, 400, 1.15)
d.text((600,110),"TEXTURAS GRAU RD",font=font(92),fill=(255,255,255),anchor="mm")
d.text((600,190),"Motos y personajes · LM PRODUCE",font=font(42),fill=(255,70,85),anchor="mm")
img.save(os.path.join(BASE,"og-image.png"))

def textura(path, titulo, c1, c2, patron, texto):
    W,H=1024,1024; img=Image.new("RGB",(W,H),c1); d=ImageDraw.Draw(img); random.seed(titulo)
    if patron=="rayas":
        for i in range(-H,W,110): d.polygon([(i,H),(i+55,H),(i+55+H,0),(i+H,0)], fill=c2)
    elif patron=="cuadros":
        for x in range(0,W,128):
            for y in range(0,H,128):
                if (x//128+y//128)%2: d.rectangle([x,y,x+128,y+128],fill=c2)
    elif patron=="llamas":
        for _ in range(46):
            x,y=random.randint(0,W),random.randint(H//3,H); r=random.randint(40,150)
            d.polygon([(x-r,y),(x,y-r*2.2),(x+r,y)],fill=c2)
    elif patron=="puntos":
        for x in range(64,W,128):
            for y in range(64,H,128): d.ellipse([x-34,y-34,x+34,y+34],fill=c2)
    elif patron=="degradado":
        for y in range(H):
            t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3)))
    elif patron=="estrellas":
        for _ in range(70):
            x,y,r=random.randint(0,W),random.randint(0,H),random.randint(12,42)
            pts=[(x+r*math.cos(-math.pi/2+i*math.pi/5)*(1 if i%2==0 else .45),
                  y+r*math.sin(-math.pi/2+i*math.pi/5)*(1 if i%2==0 else .45)) for i in range(10)]
            d.polygon(pts,fill=c2)
    d.rectangle([0,H-190,W,H],fill=(0,0,0))
    d.text((W/2,H-128),texto,font=font(88),fill=(255,255,255),anchor="mm")
    d.text((W/2,H-52),"LM PRODUCE · TEXTURAS GRAU RD",font=font(36),fill=(255,70,85),anchor="mm")
    img.save(path)

motos=[
 ("moto-roja-lm","Roja LM Produce",(120,0,10),(230,0,24),"rayas","LM PRODUCE"),
 ("moto-negra-rd","Negra RD",(10,10,12),(60,60,70),"cuadros","REP. DOMINICANA"),
 ("moto-fuego","Fuego Grau",(20,5,0),(255,90,0),"llamas","FUEGO GRAU"),
 ("moto-azul-noche","Azul Noche",(4,10,60),(0,140,255),"degradado","AZUL NOCHE"),
 ("moto-verde-neon","Verde Neón",(0,30,10),(0,230,90),"puntos","VERDE NEÓN"),
 ("moto-dorada","Dorada Real",(50,35,0),(240,190,40),"estrellas","DORADA REAL"),
 ("moto-blanca-roja","Blanca y Roja",(235,235,235),(210,0,30),"rayas","GRAU RD"),
 ("moto-morado","Morado Urbano",(35,0,70),(160,60,255),"degradado","URBANO RD"),
]
pers=[
 ("pers-rojo-lm","Camiseta Roja LM",(140,0,14),(255,255,255),"rayas","LM PRODUCE"),
 ("pers-negro-rd","Negro RD",(12,12,14),(200,0,30),"cuadros","RD"),
 ("pers-fuego","Fuego Urbano",(15,5,0),(255,110,0),"llamas","GRAU"),
 ("pers-azul","Azul Caribe",(0,60,110),(0,220,255),"degradado","CARIBE"),
 ("pers-dorado","Dorado Estrella",(45,32,0),(250,200,60),"estrellas","ESTRELLA"),
 ("pers-verde","Verde Campo",(0,70,30),(140,255,140),"puntos","CAMPO RD"),
]
for slug,t,c1,c2,p,txt in motos: textura(f"{BASE}/texturas/{slug}.png",t,c1,c2,p,txt)
for slug,t,c1,c2,p,txt in pers: textura(f"{BASE}/texturas/{slug}.png",t,c1,c2,p,txt)
print("OK", len(motos)+len(pers), "texturas")
