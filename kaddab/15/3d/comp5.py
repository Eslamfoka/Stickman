from PIL import Image, ImageEnhance, ImageChops, ImageDraw, ImageFont
import subprocess, numpy as np
W,H,FPS=1920,1080,24
LZ='/home/claude/stickman/brand/fonts/Lalezar-Regular.ttf'
bg0=Image.open('/home/claude/stickman/s1e10/bg/morning.png').convert('RGB').resize((W,H))
bg0=ImageChops.multiply(ImageEnhance.Brightness(bg0).enhance(0.62),Image.new('RGB',(W,H),(160,178,240)))
SUB=[(0.25,2.2,'توتة','بعد المغرب… العمارة ساكتة…'),(2.2,4.85,'توتة','بس فيه حد طالع السلم.'),
     (5.0,7.4,'توتة','فانوس عم البواب اختفى من على الدكة…'),(7.4,9.9,'توتة','كل واحد كان فين بعد المغرب؟')]
def T(d,xy,s,size,fill,stroke=8):
    d.text(xy,s,font=ImageFont.truetype(LZ,size),fill=fill,anchor='mm',direction='rtl',language='ar',stroke_width=stroke,stroke_fill=(20,8,6))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-i','../audio/H0.mp3','-i','../audio/T1.mp3','-filter_complex','[1]adelay=250|250[a];[2]adelay=5000|5000[b];[a][b]amix=inputs=2:normalize=0,apad,loudnorm=I=-14:TP=-1.5[o]',
  '-map','0:v','-map','[o]','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t','10.04','-movflags','+faststart','fanoos_3d_hook_tota.mp4'],stdin=subprocess.PIPE)
for f in range(241):
    t=f/FPS; shot=0 if f<86 else 1; u=(f if shot==0 else f-86)/(86 if shot==0 else 154)
    bg=Image.open(f'fr5/f_{f:04d}.png').convert('RGB').resize((W,H),Image.LANCZOS)
    d=ImageDraw.Draw(bg)
    for a,b,who,s in SUB:
        if a<=t<b:
            T(d,(W/2,H-150),who,46,(255,200,120),6); T(d,(W/2,H-80),s,64,(255,255,255))
    if t<2.2: T(d,(W/2,110),'مين خد الفانوس؟',92,(255,214,90))
    d.rounded_rectangle([40,40,330,100],24,fill=(200,30,40)); T(d,(185,70),'تجربة 3D',40,(255,255,255),0)
    p.stdin.write(bg.tobytes())
p.stdin.close(); p.wait()
