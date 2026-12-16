#!/usr/bin/env python3
"""
Scene 1 motion graphic — فن اللامبالاة (no voiceover)
Style: Antidote explainer skill from Drive book summary/Skill
  hub_dark #0F071C, signature yellow #F6C927, coral, purple, cream,
  tilted ribbon tags, polaroid cards, dim-behind scrim, RTL Arabic,
  deterministic frame function t = frame/fps, micro-beats < 4.5s.
Render: PIL (raqm Arabic shaping) supersampled -> ffmpeg libx264.
"""
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, DUR = 1920, 1080, 30, 16.0
SS = 1.5  # supersample factor
def S(v): return v * SS

# palette (skill tokens)
HUB=(15,7,28); HUB2=(35,23,51); CREAM=(242,222,200); YEL=(246,201,39)
PUR=(110,53,174); CORAL=(232,74,127); ORNG=(243,115,36); GRN=(43,182,115)
RED=(232,83,88); WHITE=(255,253,249); INK=(28,20,33); TEAL=(38,166,154)
SKIN=(242,177,131); HAIR=(38,28,48)

FD="/usr/share/fonts/truetype/noto/"
def font(name,size):
    return ImageFont.truetype(FD+name, int(S(size)))
F_BLACK=lambda s: font("NotoKufiArabic-Black.ttf",s)
F_XB   =lambda s: font("NotoKufiArabic-ExtraBold.ttf",s)
F_B    =lambda s: font("NotoSansArabic-Bold.ttf",s)
F_XBS  =lambda s: font("NotoSansArabic-ExtraBold.ttf",s)

def clamp(v,a=0.,b=1.): return max(a,min(b,v))
def lerp(a,b,k): return a+(b-a)*k
def mix(c1,c2,k): return tuple(int(lerp(c1[i],c2[i],k)) for i in range(3))
def eo(k): k=clamp(k); return 1-(1-k)**3
def eio(k): k=clamp(k); return k*k*(3-2*k)
def eback(k):
    k=clamp(k); c=1.70158; return 1+(c+1)*(k-1)**3+c*(k-1)**2
def seg(t,a,b): return clamp((t-a)/(b-a)) if b>a else (1. if t>=b else 0.)

def canvas(top,bottom):
    img=Image.new("RGB",(int(S(W)),int(S(H))),top)
    d=ImageDraw.Draw(img)
    for y in range(img.height):
        k=y/img.height
        d.line([(0,y),(img.width,y)],fill=mix(top,bottom,k))
    return img

def layer(w,h):
    return Image.new("RGBA",(int(S(w)),int(S(h))),(0,0,0,0))

def paste(base,lay,cx,cy,alpha=1.0,scale=1.0,rot=0.0):
    if alpha<=0.003 or scale<=0.01: return
    if scale!=1.0:
        lay=lay.resize((max(1,int(lay.width*scale)),max(1,int(lay.height*scale))),Image.LANCZOS)
    if rot:
        lay=lay.rotate(rot,expand=True,resample=Image.BICUBIC)
    if alpha<0.999:
        a=lay.split()[3].point(lambda v:int(v*alpha)); lay.putalpha(a)
    base.paste(lay,(int(S(cx)-lay.width/2),int(S(cy)-lay.height/2)),lay)

def rr(d,box,r,fill=None,outline=None,width=1):
    d.rounded_rectangle([S(box[0]),S(box[1]),S(box[2]),S(box[3])],radius=S(r),
                        fill=fill,outline=outline,width=max(1,int(S(width))) if outline else 1)
def ell(d,box,fill=None,outline=None,width=1):
    d.ellipse([S(box[0]),S(box[1]),S(box[2]),S(box[3])],fill=fill,outline=outline,
              width=max(1,int(S(width))) if outline else 1)
def line(d,pts,fill,width=4,joint="curve"):
    d.line([(S(x),S(y)) for x,y in pts],fill=fill,width=max(1,int(S(width))),joint=joint)
    for x,y in (pts[0],pts[-1]):
        r=width/2; ell(d,[x-r,y-r,x+r,y+r],fill=fill)
def poly(d,pts,fill):
    d.polygon([(S(x),S(y)) for x,y in pts],fill=fill)
def txt(d,x,y,s,f,fill,anchor="mm",stroke=0,stroke_fill=None):
    d.text((S(x),S(y)),s,font=f,fill=fill,anchor=anchor,direction="rtl",language="ar",
           stroke_width=int(S(stroke)),stroke_fill=stroke_fill)
def text_w(s,f):
    d=ImageDraw.Draw(Image.new("RGB",(10,10)))
    b=d.textbbox((0,0),s,font=f,direction="rtl",language="ar")
    return (b[2]-b[0])/SS

def ribbon(text,bg=YEL,fg=INK,size=34,padx=26,pady=12):
    f=F_XBS(size); w=text_w(text,f)+padx*2; h=size*1.55+pady*2
    lay=layer(w+16,h+16); d=ImageDraw.Draw(lay)
    rr(d,[8,8,w+8,h+8],14,fill=bg+(255,),outline=INK+(255,),width=3)
    txt(d,(w+16)/2,(h+16)/2+2,text,f,fg)
    return lay

def scribbles(d,t,color=(52,36,82),n=7,seed=3):
    for i in range(n):
        cx=200+((i*337+seed*91)%1600); cy=120+((i*211+seed*57)%840)
        r=90+((i*53)%130); ph=t*0.25+i
        pts=[]
        for a in range(0,181,10):
            th=math.radians(a*2.2+ph*8)
            rr_=r*(0.55+0.45*math.sin(math.radians(a*1.7)+i))
            pts.append((cx+rr_*math.cos(th),cy+rr_*0.62*math.sin(th)))
        d.line([(S(x),S(y)) for x,y in pts],fill=color,width=max(1,int(S(3))))
    for i in range(26):
        x=(i*173+80)%1880+20; y=(i*257+60)%1000+30
        r=3+(i%3)*2; ell(d,[x-r,y-r,x+r,y+r],fill=(70,50,105))

# ---------- icons (drawn in a w x h box, centre cx,cy) ----------
def icon(d,kind,cx,cy,s=1.0):
    u=lambda v:v*s
    if kind=="phone":
        rr(d,[cx-u(26),cy-u(48),cx+u(26),cy+u(48)],u(10),fill=INK)
        rr(d,[cx-u(19),cy-u(36),cx+u(19),cy+u(30)],u(5),fill=(190,225,255))
        ell(d,[cx-u(5),cy+u(36),cx+u(5),cy+u(46)],fill=WHITE)
        ell(d,[cx+u(14),cy-u(62),cx+u(46),cy-u(30)],fill=RED)
        txt(d,cx+u(30),cy-u(45),"9",F_XBS(24*s),WHITE)
    elif kind=="chat":
        rr(d,[cx-u(52),cy-u(38),cx+u(52),cy+u(26)],u(18),fill=PUR)
        poly(d,[(cx-u(18),cy+u(24)),(cx+u(14),cy+u(24)),(cx-u(14),cy+u(52))],PUR)
        for i,dx in enumerate((-28,0,28)):
            ell(d,[cx+u(dx-8),cy-u(14),cx+u(dx+8),cy+u(2)],fill=WHITE)
    elif kind=="eye":
        d.pieslice([S(cx-u(58)),S(cy-u(40)),S(cx+u(58)),S(cy+u(40))],180,360,fill=WHITE,outline=INK,width=max(1,int(S(4*s))))
        d.pieslice([S(cx-u(58)),S(cy-u(40)),S(cx+u(58)),S(cy+u(40))],0,180,fill=WHITE,outline=INK,width=max(1,int(S(4*s))))
        ell(d,[cx-u(24),cy-u(24),cx+u(24),cy+u(24)],fill=CORAL)
        ell(d,[cx-u(10),cy-u(10),cx+u(10),cy+u(10)],fill=INK)
        ell(d,[cx+u(2),cy-u(16),cx+u(12),cy-u(6)],fill=WHITE)
    elif kind=="bars":
        for i,(dx,h,c) in enumerate(((-42,44,CORAL),(0,78,PUR),(42,58,ORNG))):
            rr(d,[cx+u(dx-15),cy+u(48-h),cx+u(dx+15),cy+u(48)],u(6),fill=c)
        line(d,[(cx-u(62),cy+u(48)),(cx+u(62),cy+u(48))],INK,5*s)
    elif kind=="bell":
        d.pieslice([S(cx-u(40)),S(cy-u(52)),S(cx+u(40)),S(cy+u(28))],180,360,fill=YEL,outline=INK,width=max(1,int(S(4*s))))
        rr(d,[cx-u(40),cy-u(14),cx+u(40),cy+u(30)],u(8),fill=YEL,outline=INK,width=4*s)
        ell(d,[cx-u(11),cy+u(34),cx+u(11),cy+u(56)],fill=ORNG,outline=INK,width=3*s)
        ell(d,[cx-u(8),cy-u(66),cx+u(8),cy-u(50)],fill=INK)
    elif kind=="heart":
        ell(d,[cx-u(46),cy-u(38),cx-u(2),cy+u(6)],fill=CORAL)
        ell(d,[cx+u(2),cy-u(38),cx+u(46),cy+u(6)],fill=CORAL)
        poly(d,[(cx-u(44),cy-u(12)),(cx+u(44),cy-u(12)),(cx,cy+u(54))],CORAL)
    elif kind=="clock":
        ell(d,[cx-u(52),cy-u(52),cx+u(52),cy+u(52)],fill=WHITE,outline=INK,width=6*s)
        line(d,[(cx,cy),(cx,cy-u(34))],INK,7*s)
        line(d,[(cx,cy),(cx+u(26),cy+u(14))],CORAL,7*s)
        ell(d,[cx-u(7),cy-u(7),cx+u(7),cy+u(7)],fill=INK)
    elif kind=="battery":
        rr(d,[cx-u(58),cy-u(30),cx+u(44),cy+u(30)],u(12),fill=WHITE,outline=INK,width=6*s)
        rr(d,[cx+u(48),cy-u(14),cx+u(62),cy+u(14)],u(5),fill=INK)
        rr(d,[cx-u(48),cy-u(20),cx-u(48)+u(34),cy+u(20)],u(7),fill=RED)
    elif kind=="target":
        for r,c in ((54,CORAL),(38,WHITE),(22,CORAL)):
            ell(d,[cx-u(r),cy-u(r),cx+u(r),cy+u(r)],fill=c)
        ell(d,[cx-u(9),cy-u(9),cx+u(9),cy+u(9)],fill=INK)
        line(d,[(cx+u(8),cy-u(8)),(cx+u(52),cy-u(52))],INK,6*s)
        poly(d,[(cx+u(52),cy-u(52)),(cx+u(30),cy-u(50)),(cx+u(50),cy-u(30))],YEL)


# ---------- Lucide icons (ISC, open source) ----------
import os as _os
_ICON_DIR=_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),"..","icons","png")
_icon_cache={}
def lucide(kind):
    if kind not in _icon_cache:
        _icon_cache[kind]=Image.open(_os.path.join(_ICON_DIR,kind+".png")).convert("RGBA")
    return _icon_cache[kind].copy()
def paste_icon(base,kind,cx,cy,size):
    """Paste a Lucide icon centred at (cx,cy) with display size in scene px."""
    paste(base,lucide(kind),cx,cy,scale=(size*SS)/512)

def card(label,kind,bg,badge=None,w=300,h=248):
    lay=layer(w+36,h+36); d=ImageDraw.Draw(lay)
    rr(d,[20,24,w+16,h+28],26,fill=(0,0,0,70))          # shadow
    rr(d,[12,10,w+12,h+10],26,fill=WHITE+(255,))
    rr(d,[30,28,w-6,h-72],20,fill=bg+(255,))
    paste_icon(lay,kind,(w+24)/2,(h-44)/2,128)
    txt(d,(w+24)/2,h-30,label,F_XBS(36),INK)
    if badge:
        ell(d,[w-34,0,w+22,56],fill=RED+(255,),outline=WHITE+(255,),width=4)
        txt(d,w-6,29,badge,F_XBS(30),WHITE)
    return lay

def character(pose="overwhelmed",scale=1.0):
    w,h=460,560; lay=layer(w,h); d=ImageDraw.Draw(lay); cx=w/2
    # torso
    body = TEAL if pose=="calm" else PUR
    poly(d,[(cx-118,560),(cx-96,330),(cx-58,272),(cx+58,272),(cx+96,330),(cx+118,560)],body)
    rr(d,[cx-58,258,cx+58,330],26,fill=body)
    # collar
    poly(d,[(cx-34,268),(cx+34,268),(cx,318)],WHITE)
    # arms
    if pose=="overwhelmed":
        line(d,[(cx-92,340),(cx-168,268),(cx-96,168)],body,44)
        line(d,[(cx+92,340),(cx+168,268),(cx+96,168)],body,44)
        ell(d,[cx-122,138,cx-70,190],fill=SKIN); ell(d,[cx+70,138,cx+122,190],fill=SKIN)
    else:
        line(d,[(cx-92,340),(cx-150,452)],body,44)
        line(d,[(cx+92,340),(cx+150,452)],body,44)
        ell(d,[cx-176,430,cx-124,482],fill=SKIN); ell(d,[cx+124,430,cx+176,482],fill=SKIN)
    # neck + head
    rr(d,[cx-26,228,cx+26,286],12,fill=SKIN)
    ell(d,[cx-88,66,cx+88,262],fill=SKIN)
    ell(d,[cx-98,150,cx-72,196],fill=SKIN); ell(d,[cx+72,150,cx+98,196],fill=SKIN)
    # hair
    d.pieslice([S(cx-92),S(38),S(cx+92),S(210)],180,360,fill=HAIR)
    ell(d,[cx-92,96,cx-58,196],fill=HAIR); ell(d,[cx+58,96,cx+92,196],fill=HAIR)
    ell(d,[cx-60,52,cx+66,118],fill=HAIR)
    # face
    if pose=="overwhelmed":
        line(d,[(cx-52,158),(cx-18,170)],INK,7); line(d,[(cx+52,158),(cx+18,170)],INK,7)
        ell(d,[cx-42,182,cx-26,198],fill=INK); ell(d,[cx+26,182,cx+42,198],fill=INK)
        d.arc([S(cx-26),S(216),S(cx+26),S(252)],200,340,fill=INK,width=max(1,int(S(6))))
        # sweat drops
        for dx,dy in ((-118,120),(118,104)):
            poly(d,[(cx+dx,dy-26),(cx+dx-14,dy+14),(cx+dx+14,dy+14)],(120,205,255))
            ell(d,[cx+dx-14,dy,cx+dx+14,dy+28],fill=(120,205,255))
    else:
        d.arc([S(cx-52),S(160),S(cx-16),S(190)],200,340,fill=INK,width=max(1,int(S(6))))
        d.arc([S(cx+16),S(160),S(cx+52),S(190)],200,340,fill=INK,width=max(1,int(S(6))))
        d.arc([S(cx-30),S(196),S(cx+30),S(240)],20,160,fill=INK,width=max(1,int(S(7))))
        ell(d,[cx-72,196,cx-40,220],fill=(244,150,140)); ell(d,[cx+40,196,cx+72,220],fill=(244,150,140))
    return lay

def battery_meter(d,cx,cy,level):
    w,h=190,58
    rr(d,[cx-w/2,cy-h/2,cx+w/2,cy+h/2],16,fill=(255,255,255,235),outline=INK,width=4)
    rr(d,[cx+w/2+4,cy-14,cx+w/2+22,cy+14],6,fill=INK)
    inner=w-20; fw=max(10,inner*level)
    col=RED if level<0.3 else (ORNG if level<0.55 else GRN)
    # drains from the left in RTL reading: fill anchored right
    rr(d,[cx+w/2-10-fw,cy-h/2+10,cx+w/2-10,cy+h/2-10],10,fill=col)
    txt(d,cx,cy-2,f"{int(level*100)}",F_XBS(30),INK)

CARDS=[
    ("رأي الناس","eye",(255,228,238),"!", 1435,235,-4),
    ("المقارنات","bars",(232,224,255),"٩٩",1740,330, 3),
    ("الرسائل","chat",(222,240,255),"٢٤",1195,360, 4),
    ("التوقعات","bell",(255,242,205),"!",1740,640,-3),
    ("الأخبار","phone",(226,246,238),"٩",1205,665,-4),
    ("إرضاء الجميع","heart",(255,232,220),"",1465,858, 3),
]

def beat1(t):
    img=canvas((26,12,48),HUB); d=ImageDraw.Draw(img,"RGBA")
    scribbles(d,t)
    # dashed orbit around character (right side, RTL protagonist)
    cx,cy=1465,520
    for i in range(48):
        if i%2: continue
        a=math.radians(i*7.5+t*6)
        x,y=cx+430*math.cos(a),cy+360*math.sin(a)
        ell(d,[x-5,y-5,x+5,y+5],fill=YEL+(150,))
    # character slide-up
    k=eo(seg(t,0,0.55)); bob=math.sin(t*2.2)*5
    paste(img,character("overwhelmed"),cx,cy+18+bob+(1-k)*130,alpha=k,scale=0.92)
    # battery draining
    lvl=lerp(0.82,0.16,eio(seg(t,0.5,4.0)))
    if t>0.45:
        bl=layer(260,90); bd=ImageDraw.Draw(bl); battery_meter(bd,125,45,lvl)
        pulse=1+ (0.05*math.sin(t*9) if lvl<0.3 else 0)
        paste(img,bl,505,895,alpha=eo(seg(t,0.45,0.8)),scale=pulse*1.45)
        lab=layer(420,70); ld2=ImageDraw.Draw(lab); txt(ld2,210,35,"طاقتك تنزف",F_XBS(36),CORAL)
        paste(img,lab,505,828,alpha=eo(seg(t,0.45,0.9)))
    # clutter cards pop in staggered, floating
    for i,(label,kind,bg,badge,x,y,rot) in enumerate(CARDS):
        a=0.55+i*0.34; kk=seg(t,a,a+0.42)
        if kk<=0: continue
        fl=math.sin(t*1.7+i*1.3)*8
        paste(img,card(label,kind,bg,badge or None),x,y+fl,
              alpha=eo(kk),scale=0.72*max(0.01,eback(kk)),rot=rot)
    # left text block (RTL: text reads first on the right of its block, centred)
    paste(img,ribbon("فن اللامبالاة",YEL,INK,36),505,150+ (1-eo(seg(t,0.1,0.6)))*-40,
          alpha=eo(seg(t,0.1,0.6)),rot=3)
    lines=[("المشكلة ليست",WHITE,86,0.7),("أنك تهتم",WHITE,86,1.25),("كثيرًا",YEL,104,1.8)]
    y=380
    for s,c,sz,a in lines:
        kk=eo(seg(t,a,a+0.5))
        lay=layer(860,170); ld=ImageDraw.Draw(lay); txt(ld,430,85,s,F_BLACK(sz),c)
        paste(img,lay,505+(1-kk)*-70,y,alpha=kk,scale=0.94+0.06*kk); y+=138
    # underline sweep under كثيرًا
    kk=eo(seg(t,2.3,2.9))
    if kk>0: line(d,[(505+190*kk,690),(505-190*kk,690)],CORAL,10)
    kk=eo(seg(t,2.7,3.3))
    if kk>0:
        lay=layer(760,90); ld=ImageDraw.Draw(lay)
        txt(ld,380,45,"طيب، أين المشكلة إذن؟",F_XBS(42),(214,198,235))
        paste(img,lay,505,772,alpha=kk)
    return img

def beat2(t):
    img=beat1(4.2); d=ImageDraw.Draw(img,"RGBA")
    k=eio(seg(t,4.2,4.75))
    d.rectangle([0,0,img.width,img.height],fill=(10,5,20,int(224*k)))
    # phrase reveal
    a1=eo(seg(t,4.55,5.1)); a2=eo(seg(t,5.35,6.0))
    lay=layer(1400,200); ld=ImageDraw.Draw(lay); txt(ld,700,100,"بل تهتم",F_BLACK(96),WHITE)
    paste(img,lay,1040,350+(1-a1)*46,alpha=a1)
    # arrow
    ak=eo(seg(t,5.05,5.45))
    if ak>0:
        ay=455+math.sin(t*4)*7
        line(d,[(1040,ay),(1040,ay+62*ak)],YEL,11)
        poly(d,[(1012,ay+58*ak),(1068,ay+58*ak),(1040,ay+96*ak)],YEL)
    lay=layer(1500,220); ld=ImageDraw.Draw(lay); txt(ld,750,110,"بالأشياء الخاطئة",F_BLACK(118),CORAL)
    paste(img,lay,1040,665+(1-a2)*46,alpha=a2,scale=0.94+0.06*a2)
    kk=eo(seg(t,6.15,6.7))
    if kk>0: line(d,[(1040+330*kk,752),(1040-330*kk,752)],YEL,10)
    paste(img,ribbon("اختر ما يستحق اهتمامك",YEL,INK,38),1040,880,
          alpha=eo(seg(t,6.45,7.0)),rot=-2,scale=eback(seg(t,6.45,7.0)))
    return img

def resource_card(label,kind,level,col):
    w,h=380,470; lay=layer(w+36,h+36); d=ImageDraw.Draw(lay)
    rr(d,[20,26,w+16,h+30],30,fill=(60,35,20,60))
    rr(d,[12,10,w+12,h+10],30,fill=WHITE+(255,),outline=INK+(255,),width=3)
    ell(d,[w/2-92,44,w/2+108,244],fill=CREAM+(255,))
    paste_icon(lay,kind,w/2+8,144,148)
    txt(d,w/2+8,312,label,F_BLACK(58),INK)
    # segmented limited meter
    seg_n=5; filled=round(level*seg_n)
    for i in range(seg_n):
        x=w-38-(i+1)*58  # RTL: fills from right
        rr(d,[x,368,x+46,408],10,fill=(col if i<filled else (226,216,200))+(255,),
           outline=INK+(255,),width=2)
    return lay

def beat3(t):
    img=canvas((250,238,220),CREAM); d=ImageDraw.Draw(img,"RGBA")
    for i in range(22):
        x=(i*211+90)%1860+30; y=(i*167+70)%980+40; r=4+(i%3)*3
        ell(d,[x-r,y-r,x+r,y+r],fill=(232,205,170))
    paste(img,ribbon("مواردك محدودة",PUR,WHITE,38),960,128,
          alpha=eo(seg(t,7.7,8.2)),rot=2)
    kk=eo(seg(t,7.9,8.5))
    lay=layer(1500,150); ld=ImageDraw.Draw(lay)
    txt(ld,750,75,"لا تستطيع منحها لكل شيء",F_BLACK(72),INK)
    paste(img,lay,960,248+(1-kk)*40,alpha=kk)
    res=[("وقتك","clock",0.6,CORAL,1410),("طاقتك","battery",0.4,ORNG,960),("انتباهك","target",0.8,TEAL,510)]
    for i,(label,kind,lvl,col,x) in enumerate(res):  # right -> left (RTL)
        a=8.55+i*0.5; kk=seg(t,a,a+0.5)
        if kk<=0: continue
        fl=math.sin(t*1.8+i*1.4)*7
        paste(img,resource_card(label,kind,lvl,col),x,620+fl,
              alpha=eo(kk),scale=max(0.01,eback(kk)),rot=(-2,0,2)[i])
    kk=eo(seg(t,10.35,10.95))
    if kk>0:
        lay=layer(1300,100); ld=ImageDraw.Draw(lay)
        txt(ld,650,50,"كل نعم لشيء، هي لا لشيء آخر",F_XBS(46),(96,64,120))
        paste(img,lay,960,952,alpha=kk)
    return img

def book_card():
    w,h=430,600; lay=layer(w+60,h+60); d=ImageDraw.Draw(lay)
    rr(d,[34,40,w+26,h+34],26,fill=(0,0,0,90))
    rr(d,[18,14,w+18,h+14],26,fill=(243,115,36,255),outline=INK+(255,),width=3)
    rr(d,[w-24,14,w+18,h+14],20,fill=(214,92,24,255))  # spine on right (RTL book)
    ell(d,[w/2-78,84,w/2+98,260],fill=INK+(255,))
    # abstract cover blocks
    rr(d,[w/2-38,128,w/2+8,204],8,fill=TEAL+(255,))
    rr(d,[w/2+16,150,w/2+58,204],8,fill=YEL+(255,))
    rr(d,[w/2-38,212,w/2+58,238],8,fill=CORAL+(255,))
    txt(d,w/2+10,348,"فن اللامبالاة",F_BLACK(64),WHITE)
    txt(d,w/2+10,424,"لعيش حياة تخالف المألوف",F_B(32),(255,232,210))
    paste(lay,ribbon("مارك مانسون",YEL,INK,36),w/2+10,512,rot=-2)
    return lay

def beat4(t):
    img=canvas((74,34,109),(20,10,38)); d=ImageDraw.Draw(img,"RGBA")
    scribbles(d,t,color=(96,62,140),n=5,seed=8)
    for i in range(40):
        if i%2: continue
        a=math.radians(i*9+t*5); x,y=560+400*math.cos(a),540+370*math.sin(a)
        ell(d,[x-5,y-5,x+5,y+5],fill=YEL+(140,))
    kk=seg(t,11.85,12.45)
    paste(img,book_card(),560,545+math.sin(t*1.6)*8,alpha=eo(kk),
          scale=max(0.01,eback(kk)),rot=3)
    # calm character right
    kk2=eo(seg(t,12.25,12.85))
    paste(img,character("calm"),1435,600+(1-kk2)*90,alpha=kk2,scale=0.88)
    # green checks pop around him
    for i,(x,y) in enumerate(((1205,540),(1670,520),(1435,905))):
        a=13.0+i*0.35; k3=seg(t,a,a+0.4)
        if k3<=0: continue
        lay=layer(110,110); ld=ImageDraw.Draw(lay)
        ell(ld,[8,8,102,102],fill=GRN+(255,),outline=WHITE+(255,),width=5)
        line(ld,[(32,57),(50,75),(80,36)],WHITE,11)
        paste(img,lay,x,y+math.sin(t*2.4+i)*6,alpha=eo(k3),scale=max(0.01,eback(k3)))
    # question (dim-behind style text, right-top)
    a1=eo(seg(t,12.6,13.2)); a2=eo(seg(t,13.25,13.9))
    lay=layer(900,170); ld=ImageDraw.Draw(lay); txt(ld,450,85,"ما الذي يستحق",F_BLACK(84),WHITE)
    paste(img,lay,1400,205+(1-a1)*40,alpha=a1)
    lay=layer(900,190); ld=ImageDraw.Draw(lay); txt(ld,450,95,"اهتمامك فعلًا؟",F_BLACK(96),YEL)
    paste(img,lay,1400,330+(1-a2)*40,alpha=a2)
    paste(img,ribbon("المشهد التالي: الألم جزء من الحياة",YEL,INK,34),960,985,
          alpha=eo(seg(t,14.3,14.9)),rot=-1.5,scale=eback(seg(t,14.3,14.9)))
    return img

def frame(t):
    if t<4.2: img=beat1(t)
    elif t<7.4: img=beat2(t)
    elif t<11.6:
        img=beat3(t)
        if t<8.0: img=Image.blend(beat2(7.4),img,eio(seg(t,7.4,8.0)))
    else:
        img=beat4(t)
        if t<12.2: img=Image.blend(beat3(11.6),img,eio(seg(t,11.6,12.2)))
    # gentle fade in/out
    fade=min(seg(t,0,0.35),1-seg(t,DUR-0.45,DUR))
    if fade<1:
        img=Image.blend(Image.new("RGB",img.size,HUB),img,clamp(fade))
    return img.resize((W,H),Image.LANCZOS)

def main():
    here=os.path.dirname(os.path.abspath(__file__))
    out=os.path.join(here,"scene1-fan-allamubala.mp4")
    if "--snap" in sys.argv:
        times=[2.0,3.8,6.8,11.2,14.0,15.6]
        tiles=[]
        for t in times:
            im=frame(t); im.save(os.path.join(here,f"snap-{t:.1f}.png"))
            tiles.append(im.resize((640,360),Image.LANCZOS))
        sheet=Image.new("RGB",(1280,1080),(20,20,20))
        for i,im in enumerate(tiles):
            sheet.paste(im,((i%2)*640,(i//2)*360))
        sheet.save(os.path.join(here,"contact-sheet.jpg"),quality=88)
        print("snaps done"); return
    cmd=["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24",
         "-s",f"{W}x{H}","-r",str(FPS),"-i","-",
         "-c:v","libx264","-preset","medium","-crf","18","-pix_fmt","yuv420p",
         "-movflags","+faststart",out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    n=int(DUR*FPS)
    for f in range(n):
        p.stdin.write(frame(f/FPS).tobytes())
        if f%60==0: print(f"frame {f}/{n}",flush=True)
    p.stdin.close(); p.wait()
    print("done",out,p.returncode)

if __name__=="__main__":
    main()
