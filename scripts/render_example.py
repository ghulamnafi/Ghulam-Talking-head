# CONTOH render dari satu video nyata (Suara Berkelas). Ubah segs (potongan), fit (shot lebar), keys (kata kunci), dan nama file sesuai proyek Anda.
# Syarat: Python 3, Pillow, numpy, ffmpeg. File sumber harus bernama in.mp4 di folder kerja.
import subprocess as sp, numpy as np, sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FPS=30;W,H=1080,1920;AC=(166,255,26)
segs=[(0,6.85),(7,8.65),(9.45,11.65),(12.65,16.05),(32.55,36.85),(37.4,48),(49.2,60.7),(69.1,76.7),(86,92.95),(93.7,97.2)]
fit=[(50.5,55.3),(57.9,60.9),(56.8,57.9),(69.1,76.7),(85.9,87.2),(89.9,93.7)]
# source time, duration, big, small
keys=[(3.2,3.2,"manifesting?",""),(7.2,2,"2018","awal mimpinya"),(13,3,"podcast","yang berkelas"),
(33,3.5,"Covid","tidak ada harapan"),(37.6,2.2,"menyerah",""),(43.4,1.8,"ditolak",""),(46.4,1.6,"dikubur?",""),
(49.2,2.4,"2023","titik balik"),(56,2,"eksekusi",""),(74,2.7,"#1","Suara Berkelas"),(86,2.6,"bermimpi","itu gratis"),(91,1.9,"berani","")]
# day one already large on screen
SER="/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf";SAN="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
def font(p,s):
    f=ImageFont.truetype(p,s)
    if p==SER:
        try:f.set_variation_by_name("Bold Italic")
        except Exception:pass
    return f
def label(big,small):
    s=190
    while font(SER,s).getlength(big)>900:s-=5
    im=Image.new("RGBA",(W,420));g=Image.new("RGBA",(W,420))
    ImageDraw.Draw(g).text((W/2,190),big,font=font(SER,s),fill=AC+(255,),anchor="mm")
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(22)));im.alpha_composite(g.filter(ImageFilter.GaussianBlur(7)));im.alpha_composite(g)
    d=ImageDraw.Draw(im)
    if small:d.text((W/2,325),small,font=font(SAN,54),fill="white",anchor="mm")
    x0,y0,x1,y1=60,50,1020,385
    d.rectangle((x0,y0,x1,y1),outline=AC+(150,),width=3)
    for x in(x0,540,x1):
        for y in(y0,y1):d.ellipse((x-9,y-9,x+9,y+9),fill="white")
    return im
labs=[label(k[2],k[3]) for k in keys]
grad=Image.new("RGBA",(W,H))
a=np.zeros((H,W,4),np.uint8);a[1250:,:,3]=(np.linspace(0,190,H-1250))[:,None];grad=Image.fromarray(a)
enc=sp.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p v.mp4".split(),stdin=sp.PIPE)
for si,(a0,b) in enumerate(segs):
    n=round((b-a0)*FPS)
    dec=sp.Popen(f"ffmpeg -v error -ss {a0} -i in.mp4 -vf fps={FPS} -frames:v {n} -f rawvideo -pix_fmt rgb24 -".split(),stdout=sp.PIPE)
    for i in range(n):
        raw=dec.stdout.read(1920*1080*3)
        if len(raw)<1920*1080*3:break
        src=Image.frombytes("RGB",(1920,1080),raw);t=a0+i/FPS
        if any(x<=t<y for x,y in fit):
            fr=src.resize((270,152)).crop((92,0,178,152)).resize((W,H)).filter(ImageFilter.GaussianBlur(30)).point(lambda v:v//2)
            fr.paste(src.resize((W,608),Image.LANCZOS),(0,560))
        else:
            z=1.0+(0.02 if si%2 else 0)+0.025*i/n
            cw=770/z;ch=min(1080,cw*1535/1080);x=965-cw/2;y=(1080-ch)*0.35
            fr=src.resize((270,152)).crop((92,0,178,152)).resize((W,H)).filter(ImageFilter.GaussianBlur(30)).point(lambda v:v//2)
            fg=src.resize((1080,1535),Image.BICUBIC,box=(x,y,x+cw,y+ch)).convert("RGBA")
            m=np.full((1535,1080),255,np.uint8);r=np.linspace(0,255,90).astype(np.uint8);m[:90]=r[:,None];m[-90:]=r[::-1,None]
            fr.paste(fg,(0,110),Image.fromarray(m))
        fr=fr.convert("RGBA");fr.alpha_composite(grad)
        for (st,du,*_),lb in zip(keys,labs):
            if st<=t<st+du:
                p=min(1,(t-st)/0.25);e=1-(1-p)**3
                l=lb.copy();l.putalpha(l.getchannel("A").point(lambda v:int(v*e)))
                fr.alpha_composite(l,(0,int(1370+60*(1-e))))
        out=fr.convert("RGB")
        if si and i<6:
            k=(1-i/6)*0.75
            out=Image.blend(out,Image.new("RGB",(W,H),(225,255,170)),k)
        enc.stdin.write(out.tobytes())
    dec.wait()
enc.stdin.close();enc.wait()
fc="".join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={b-a-0.04}:d=0.04,apad,atrim=0:{round((b-a)*FPS)/FPS}[a{i}];" for i,(a,b) in enumerate(segs))
fc+="".join(f"[a{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1,loudnorm=I=-16:TP=-1.5[a]"
sp.run(["ffmpeg","-v","error","-y","-i","in.mp4","-i","v.mp4","-filter_complex",fc,"-map","1:v","-map","[a]","-c:v","copy","-c:a","aac","-ar","48000","-b:a","192k","-movflags","+faststart","Suara Berkelas 60 detik.mp4"],check=True)
