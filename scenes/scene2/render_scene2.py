#!/usr/bin/env python3
"""
Scene 2 — الفكرة الأولى: الألم جزء من الحياة (no voiceover)
Same Antidote system as scene 1: hub_dark / cream / twilight surfaces,
yellow ribbon tags, polaroid cards, dim-behind scrim, RTL, deterministic.
"""
import math, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scene1"))
import render_scene1 as B
from PIL import Image, ImageDraw

W,H,FPS,DUR = 1920,1080,30,18.0
# cached gradient backgrounds (speed)
_bg={}
def canvas(top,bottom):
    k=(top,bottom)
    if k not in _bg: _bg[k]=B.canvas(top,bottom)
    return _bg[k].copy()

def big_text(img,x,y,s,size,color,alpha,dy=0):
    if alpha<=0: return
    lay=B.layer(1200,200); d=ImageDraw.Draw(lay)
    B.txt(d,600,100,s,B.F_BLACK(size),color)
    B.paste(img,lay,x,y+dy,alpha=alpha)

# ---------- extra icons ----------
def icon2(d,kind,cx,cy,s=1.0):
    u=lambda v:v*s
    if kind=="trophy":
        d.arc([B.S(cx-u(84)),B.S(cy-u(60)),B.S(cx-u(28)),B.S(cy-u(4))],90,270,fill=B.ORNG,width=max(1,int(B.S(11*s))))
        d.arc([B.S(cx+u(28)),B.S(cy-u(60)),B.S(cx+u(84)),B.S(cy-u(4))],270,90,fill=B.ORNG,width=max(1,int(B.S(11*s))))
        B.poly(d,[(cx-u(52),cy-u(66)),(cx+u(52),cy-u(66)),(cx+u(38),cy-u(2)),(cx+u(16),cy+u(18)),(cx-u(16),cy+u(18)),(cx-u(38),cy-u(2))],B.YEL)
        B.rr(d,[cx-u(56),cy-u(74),cx+u(56),cy-u(58)],u(8),fill=B.ORNG)
        B.poly(d,[(cx-u(13),cy+u(18)),(cx+u(13),cy+u(18)),(cx+u(20),cy+u(44)),(cx-u(20),cy+u(44))],B.ORNG)
        B.rr(d,[cx-u(44),cy+u(44),cx+u(44),cy+u(64)],u(8),fill=B.INK)
        B.ell(d,[cx-u(14),cy-u(48),cx+u(14),cy-u(20)],fill=B.CORAL)
    elif kind=="hands":  # two speech bubbles + heart
        B.rr(d,[cx-u(72),cy-u(44),cx-u(4),cy+u(22)],u(18),fill=(120,180,255),outline=B.INK,width=4*s)
        B.poly(d,[(cx-u(52),cy+u(20)),(cx-u(24),cy+u(20)),(cx-u(48),cy+u(50))],(120,180,255))
        B.rr(d,[cx+u(4),cy-u(44),cx+u(72),cy+u(22)],u(18),fill=(255,170,190),outline=B.INK,width=4*s)
        B.poly(d,[(cx+u(24),cy+u(20)),(cx+u(52),cy+u(20)),(cx+u(48),cy+u(50))],(255,170,190))
        B.icon(d,"heart",cx,cy-u(14),0.5*s)
    elif kind=="pulse":
        B.rr(d,[cx-u(66),cy-u(46),cx+u(66),cy+u(46)],u(16),fill=B.WHITE,outline=B.INK,width=4*s)
        B.line(d,[(cx-u(52),cy),(cx-u(22),cy),(cx-u(10),cy-u(30)),(cx+u(6),cy+u(30)),(cx+u(18),cy),(cx+u(52),cy)],B.GRN,8*s)
    elif kind=="mountain":
        B.poly(d,[(cx-u(78),cy+u(52)),(cx-u(18),cy-u(48)),(cx+u(30),cy+u(52))],(90,70,140))
        B.poly(d,[(cx-u(6),cy+u(52)),(cx+u(44),cy-u(30)),(cx+u(84),cy+u(52))],(60,44,100))
        B.poly(d,[(cx-u(34),cy-u(24)),(cx-u(18),cy-u(48)),(cx-u(2),cy-u(24)),(cx-u(12),cy-u(16)),(cx-u(22),cy-u(26))],B.WHITE)
        B.line(d,[(cx-u(18),cy-u(48)),(cx-u(18),cy-u(84))],B.INK,6*s)
        B.poly(d,[(cx-u(18),cy-u(84)),(cx+u(26),cy-u(72)),(cx-u(18),cy-u(58))],B.CORAL)
    elif kind=="spiral":
        pts=[]
        for a in range(0,720,8):
            th=math.radians(a); r=u(6+a*0.085)
            pts.append((cx+r*math.cos(th),cy+r*math.sin(th)*0.9))
        d.line([(B.S(x),B.S(y)) for x,y in pts],fill=(120,110,140),width=max(1,int(B.S(7*s))))

def stamp(text,bg):
    lay=B.ribbon(text,bg,B.WHITE,40,30,14)
    return lay

# ---------- Beat 1: problems keep coming ----------
def beat1(t):
    img=canvas((26,12,48),B.HUB); d=ImageDraw.Draw(img,"RGBA")
    B.scribbles(d,t)
    B.paste(img,B.ribbon("الفكرة الأولى",B.YEL,B.INK,36),505,150,
            alpha=B.eo(B.seg(t,0.1,0.6)),rot=3)
    big_text(img,505,345,"السعادة ليست",84,B.WHITE,B.eo(B.seg(t,0.5,1.1)))
    big_text(img,505,478,"غياب المشاكل",92,B.YEL,B.eo(B.seg(t,1.15,1.75)))
    kk=B.eo(B.seg(t,2.0,2.5))
    if kk>0: B.line(d,[(505+250*kk,562),(505-250*kk,562)],B.CORAL,10)
    lay=B.layer(820,100); ld=ImageDraw.Draw(lay)
    B.txt(ld,410,50,"كلما حللت واحدة، ظهرت أخرى",B.F_XBS(44),(214,198,235))
    B.paste(img,lay,505,680,alpha=B.eo(B.seg(t,2.6,3.2)))
    # problem cards cascade (right side)
    probs=[("مشكلة","bell",(255,242,205),"!",1215,365,-4,0.7),
           ("مشكلة جديدة","phone",(226,246,238),"!",1640,335,3,2.2),
           ("ومشكلة أخرى","chat",(222,240,255),"؟",1440,725,-3,3.3)]
    for label,kind,bg,badge,x,y,rot,a in probs:
        kk=B.seg(t,a,a+0.45)
        if kk<=0: continue
        fl=math.sin(t*1.8+x)*8
        B.paste(img,B.card(label,kind,bg,badge),x,y+fl,alpha=B.eo(kk),
                scale=1.18*max(0.01,B.eback(kk)),rot=rot)
    # solved stamp on first card
    kk=B.seg(t,1.7,2.05)
    if kk>0:
        B.paste(img,stamp("تم حلّها",B.GRN),1215,365,alpha=B.eo(kk),
                scale=max(0.01,B.eback(kk)),rot=14)
    B.paste(img,B.ribbon("المشاكل لن تختفي أبدًا",B.CORAL,B.WHITE,38),505,890,
            alpha=B.eo(B.seg(t,3.55,4.1)),rot=-2,scale=B.eback(B.seg(t,3.55,4.1)))
    return img

# ---------- Beat 2: suffering with / without meaning ----------
def panel(title,pose,accent,icon_kind):
    w,h=700,560; lay=B.layer(w+36,h+36); d=ImageDraw.Draw(lay)
    B.rr(d,[20,26,w+16,h+30],32,fill=(60,35,20,60))
    B.rr(d,[12,10,w+12,h+10],32,fill=B.WHITE+(255,),outline=B.INK+(255,),width=3)
    B.rr(d,[36,34,w-12,150],24,fill=accent+(255,))
    B.txt(d,w/2+12,94,title,B.F_BLACK(54),B.WHITE)
    B.paste(lay,B.character(pose),w/2-130,390,scale=0.62)
    B.paste_icon(lay,icon_kind,w/2+185,380,185)
    return lay

def beat2(t):
    img=canvas((250,238,220),B.CREAM); d=ImageDraw.Draw(img,"RGBA")
    for i in range(22):
        x=(i*211+90)%1860+30; y=(i*167+70)%980+40; r=4+(i%3)*3
        B.ell(d,[x-r,y-r,x+r,y+r],fill=(232,205,170))
    big_text(img,960,140,"الفرق ليس في وجود الألم",72,B.INK,B.eo(B.seg(t,4.9,5.5)))
    # right first (RTL): without meaning, then left: with meaning
    kk=B.seg(t,5.5,6.1)
    if kk>0:
        B.paste(img,panel("معاناة بلا معنى","overwhelmed",(150,140,170),"spiral"),
                1360,545+math.sin(t*1.6)*6,alpha=B.eo(kk),scale=max(0.01,B.eback(kk)),rot=-1.5)
    kk=B.seg(t,6.4,7.0)
    if kk>0:
        B.paste(img,panel("معاناة لها معنى","calm",B.GRN,"mountain"),
                560,545+math.sin(t*1.6+2)*6,alpha=B.eo(kk),scale=max(0.01,B.eback(kk)),rot=1.5)
    B.paste(img,B.ribbon("بل في معناه",B.YEL,B.INK,42),960,935,
            alpha=B.eo(B.seg(t,7.5,8.1)),rot=-2,scale=B.eback(B.seg(t,7.5,8.1)))
    return img

# ---------- Beat 3: every goal has a price ----------
def price_tile(title,kind,price,col):
    w,h=400,500; lay=B.layer(w+36,h+36); d=ImageDraw.Draw(lay)
    B.rr(d,[20,26,w+16,h+30],30,fill=(0,0,0,70))
    B.rr(d,[12,10,w+12,h+10],30,fill=B.WHITE+(255,),outline=B.INK+(255,),width=3)
    B.ell(d,[w/2-88,40,w/2+112,240],fill=B.CREAM+(255,))
    B.paste_icon(lay,kind,w/2+12,140,155)
    B.txt(d,w/2+12,305,title,B.F_BLACK(56),B.INK)
    B.line(d,[(70,360),(w-46,360)],(226,216,200),5)
    B.paste(lay,B.ribbon("الثمن",col,B.WHITE,32,22,8),w/2+12,408,rot=-2)
    B.txt(d,w/2+12,472,price,B.F_XBS(44),col)
    return lay

def beat3(t):
    img=canvas((74,34,109),(24,12,44)); d=ImageDraw.Draw(img,"RGBA")
    B.scribbles(d,t,color=(96,62,140),n=5,seed=5)
    B.paste(img,B.ribbon("لكل هدف ثمن",B.YEL,B.INK,38),960,125,
            alpha=B.eo(B.seg(t,8.9,9.4)),rot=2)
    big_text(img,960,240,"اختر الثمن الذي تقبله",70,B.WHITE,B.eo(B.seg(t,9.2,9.8)))
    tiles=[("النجاح","trophy","التعب والمحاولة",B.ORNG,1410),
           ("علاقة ناجحة","hands","حوار صعب أحيانًا",B.CORAL,960),
           ("صحة جيدة","pulse","الانضباط اليومي",B.TEAL,510)]
    for i,(title,kind,price,col,x) in enumerate(tiles):  # right -> left
        a=10.0+i*1.05; kk=B.seg(t,a,a+0.5)
        if kk<=0: continue
        B.paste(img,price_tile(title,kind,price,col),x,640+math.sin(t*1.7+i*1.4)*7,
                alpha=B.eo(kk),scale=max(0.01,B.eback(kk)),rot=(-2,0,2)[i])
        # check pops after price lands
        ck=B.seg(t,a+0.65,a+1.0)
        if ck>0:
            lay=B.layer(100,100); ld=ImageDraw.Draw(lay)
            B.ell(ld,[6,6,94,94],fill=B.GRN+(255,),outline=B.WHITE+(255,),width=5)
            B.line(ld,[(28,52),(45,69),(74,32)],B.WHITE,10)
            B.paste(img,lay,x+185,425,alpha=B.eo(ck),scale=max(0.01,B.eback(ck)))
    return img

# ---------- Beat 4: dim-behind question ----------
def beat4(t):
    img=beat3(14.0); d=ImageDraw.Draw(img,"RGBA")
    k=B.eio(B.seg(t,14.0,14.55))
    d.rectangle([0,0,img.width,img.height],fill=(10,5,20,int(224*k)))
    big_text(img,960,345,"ليس السؤال كيف أعيش بلا ألم؟",66,(214,198,235),
             B.eo(B.seg(t,14.5,15.1)))
    ak=B.eo(B.seg(t,15.15,15.55))
    if ak>0:
        ay=415+math.sin(t*4)*7
        B.line(d,[(960,ay),(960,ay+58*ak)],B.YEL,11)
        B.poly(d,[(932,ay+54*ak),(988,ay+54*ak),(960,ay+92*ak)],B.YEL)
    big_text(img,960,585,"بل ما الألم الذي",88,B.WHITE,B.eo(B.seg(t,15.5,16.1)))
    big_text(img,960,720,"أنت مستعد لتحمّله؟",104,B.YEL,B.eo(B.seg(t,16.15,16.8)))
    kk=B.eo(B.seg(t,16.9,17.4))
    if kk>0: B.line(d,[(960+320*kk,800),(960-320*kk,800)],B.CORAL,10)
    B.paste(img,B.ribbon("المشهد التالي: اختر قيمك",B.YEL,B.INK,34),960,935,
            alpha=B.eo(B.seg(t,17.15,17.65)),rot=-1.5,scale=B.eback(B.seg(t,17.15,17.65)))
    return img

def frame(t):
    if t<4.6: img=beat1(t)
    elif t<8.7:
        img=beat2(t)
        if t<5.2: img=Image.blend(beat1(4.6),img,B.eio(B.seg(t,4.6,5.2)))
    elif t<14.0:
        img=beat3(t)
        if t<9.3: img=Image.blend(beat2(8.7),img,B.eio(B.seg(t,8.7,9.3)))
    else:
        img=beat4(t)
    fade=min(B.seg(t,0,0.35),1-B.seg(t,DUR-0.45,DUR))
    if fade<1:
        img=Image.blend(Image.new("RGB",img.size,B.HUB),img,B.clamp(fade))
    return img.resize((W,H),Image.LANCZOS)

def main():
    here=os.path.dirname(os.path.abspath(__file__))
    out=os.path.join(here,"scene2-fan-allamubala.mp4")
    if "--snap" in sys.argv:
        times=[2.6,4.2,7.8,11.8,13.6,17.5]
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
