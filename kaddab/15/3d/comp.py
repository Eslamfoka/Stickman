from PIL import Image, ImageEnhance, ImageChops, ImageDraw, ImageFont
import subprocess, numpy as np
W,H,FPS=1920,1080,24
LZ='/home/claude/stickman/brand/fonts/Lalezar-Regular.ttf'
bg0=Image.open('/home/claude/stickman/s1e10/bg/morning.png').convert('RGB').resize((W,H))
bg0=ImageChops.multiply(ImageEnhance.Brightness(bg0).enhance(0.62),Image.new('RGB',(W,H),(160,178,240)))
SUB=[(0.3,1.9,'البواب','الفانوس… راح فين؟!'),(1.9,3.4,'البواب','أنا صاحي أهو!'),
     (3.8,6.4,'عزيزة','أنا ما طلعتش السلم خالص من المغرب،'),(6.4,7.7,'عزيزة','رجلي واجعاني!'),(7.7,9.8,'عزيزة','حتى العيش وصل لنعناعة بالبكرة!')]
def T(d,xy,s,size,fill,stroke=8):
    d.text(xy,s,font=ImageFont.truetype(LZ,size),fill=fill,anchor='mm',direction='rtl',language='ar',stroke_width=stroke,stroke_fill=(20,8,6))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-i','../audio/B1.mp3','-i','../audio/A1.mp3','-filter_complex','[1]adelay=300|300[a];[2]adelay=3800|3800[b];[a][b]amix=inputs=2:normalize=0,apad,loudnorm=I=-14:TP=-1.5[o]',
  '-map','0:v','-map','[o]','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t','10','-movflags','+faststart','fanoos_3d_test_10s.mp4'],stdin=subprocess.PIPE)
for f in range(240):
    t=f/FPS; shot=0 if f<86 else 1; u=(f if shot==0 else f-86)/(86 if shot==0 else 154)
    z=1.0+0.05*u; cx=W*(0.32 if shot==0 else 0.62)
    bw,bh=W/z,H/z; x0=min(max(cx-bw/2,0),W-bw); y0=(H-bh)/2
    bg=bg0.resize((W,H),Image.BICUBIC,box=(x0,y0,x0+bw,y0+bh))
    fg=Image.open(f'fr/f_{f:04d}.png').convert('RGBA').resize((W,H),Image.LANCZOS)
    bg.paste(fg,(0,0),fg); d=ImageDraw.Draw(bg)
    for a,b,who,s in SUB:
        if a<=t<b:
            T(d,(W/2,H-150),who,46,(255,200,120),6); T(d,(W/2,H-80),s,64,(255,255,255))
    if t<2.2: T(d,(W/2,110),'مين خد الفانوس؟',92,(255,214,90))
    d.rounded_rectangle([40,40,330,100],24,fill=(200,30,40)); T(d,(185,70),'تجربة 3D',40,(255,255,255),0)
    p.stdin.write(bg.tobytes())
p.stdin.close(); p.wait()
