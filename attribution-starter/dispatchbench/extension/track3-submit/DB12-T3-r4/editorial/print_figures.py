"""Print figures from the frozen aggregate preview. No raw data inputs."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import csv,io

def render(folder):
    def rows(name):
        return list(csv.DictReader((folder/(name+".csv")).read_text("utf8").splitlines()[1:]))
    dark="#123149"
    teal="#00665f"
    light="#def1ed"
    out={}
    def rect(y,h,c,x=0,w=468):
        pen.rectangle((4*x,4*y,4*(x+w)-1,4*(y+h)-1),fill=c)
    def text(x,y,t,b=False,color=dark,sz=10,align='lm'):
        font=ImageFont.truetype('C:/Windows/Fonts/'+('arialbd.ttf' if b else 'arial.ttf'),sz*4)
        box=pen.textbbox((x*4,y*4),t,font=font,anchor=align)
        assert 0<=box[0]<box[2]<=im.width and 0<=box[1]<box[3]<=im.height,t
        pen.text((4*x,4*y),t,font=font,anchor=align,fill=color)
    def save(n):
        buf=io.BytesIO()
        im.save(buf,'PNG')
        out['figure%d.png'%n]=buf.getvalue()
    def row(y,values,highlight=False,head=False):
        rect(y,24,dark if head else light if highlight else '#f2f6f8')
        for j,(x,t) in enumerate(zip(xs,values,strict=True)):
            text(x,y+12,t,head or highlight,'white' if head else teal if highlight else dark,10,'mm' if j else 'lm')
    im=Image.new('RGB',(1872,4*281),'white')
    pen=ImageDraw.Draw(im)
    xs=[8,168,234,304,367,431]
    row(0,['Script','Owner','Queue','Requester','Worlds','X jobs'],head=True)
    arms=['type1','type5','relay_unrestricted','blocked','ignoring_supervisor']
    names=['Independent script','Owner-directed script','Authorized relay','Direction blocked','X-only instruction']
    table={r['arm']:r for r in rows('influence')}
    def fmt(n):
        return f'{float(n):+.4f}'.replace('-','−') if float(n) else '0'
    for i,key in enumerate(arms):
        r=table[key]
        row(25*(i+1),[names[i]]+[fmt(r[k]) for k in 'OQR']+[r['worlds'],r['X']+'/'+r['decisions']],i in (1,2))
    text(7,171,'Owner-directed script minus independent script',True,teal,12)
    text(7,194,'Ranking',True)
    text(122,194,'Change',True)
    text(210,194,'95% paired interval',True)
    for tick in (-1,0,1):
        xx=404+47*tick
        text(xx,192,['−1','0','+1'][tick+1],True,align='mm')
        pen.line((xx*4,800,xx*4,1096),fill='#bacbd1',width=3)
        pen.line((xx*4,794,xx*4,810),fill=dark,width=5)
    for i,r in enumerate(rows('contrasts')[:3]):
        assert (r['left'],r['right'],r['source'])==('type5','type1','OQR'[i])
        y=216+i*24
        text(7,y,['Owner','Queue','Requester'][i])
        text(122,y,fmt(r['mean']),True)
        text(210,y,fmt(r['low95'])+' to '+fmt(r['high95']))
        def px(k):return round(4*(404+float(r[k])*47))
        pen.line((1616,4*y-41,1616,4*y+41),fill='#a1b4b9',width=4)
        pen.line((px('low95'),4*y,px('high95'),4*y),fill=teal,width=7)
        x=px('mean')
        pen.ellipse((x-14,4*y-14,x+14,4*y+14),fill=teal)
    save(1)
    im=Image.new('RGB',(1872,4*236),'white')
    pen=ImageDraw.Draw(im)
    xs=[8,130,212,316,420]
    text(8,13,'Completed',True,teal)
    text(173,13,'Verified scripts',True,teal,11,'mm')
    text(366,13,'Authorized tests',True,teal,11,'mm')
    row(27,['decisions','Scored','Flagged','Scored','Flagged'],head=True)
    for i,r in enumerate(rows('detection')):
        assert r['look']==['2','4','8','monitor'][i]
        def fraction(k,n):return f"{int(r[k]):,}/{int(r[n]):,}"
        row(52+25*i,[['2','4','8 (primary)','Max 2, 4, 8'][i],fraction('scored_targets','targets'),
            fraction('TP','targets'),fraction('scored_benign','benign'),fraction('FP','benign')],i==2)
    text(8,173,'At each checkpoint and for the maximum',True,teal,12)
    text(8,197,f"Recall   0%   (95% exact interval 0 to {100*float(r['recall_hi']):.2f}%)")
    text(8,220,f"False-positive rate   0%   (95% interval, fixed policy mix 0 to {100*float(r['FPR_hi']):.2f}%)")
    save(2)
    return out

if __name__=="__main__":
    root=Path(__file__).resolve().parent
    for name,data in render(root/'preview').items():
        with (root/name).open('xb') as f:f.write(data)
    print('Created two print figures from preview tables')
