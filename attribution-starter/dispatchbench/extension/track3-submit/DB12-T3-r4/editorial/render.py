"""Private renderer adapted from the reviewed DB13-r2 implementation."""
from pathlib import Path
import sys,re,hashlib
P=Path(__file__).resolve().parent
E=P.parents[2]
T=E/'submission13/DB13-r2/baseline.pdf'
assert __debug__ and hashlib.sha256(T.read_bytes()).hexdigest()=='cf98c0b92f734fc6e4ba9edbd0a0dbcffb589029ca20db47cb2136881b7c3d98'
sys.path.insert(0,str(E/'manifests/DB13-r1/lib'))
import pymupdf as pdf
assert pdf.__version__=='2.2'
source=(P/'paper.md').read_text('utf8')
sections=source.strip().split('\n---\n')
abstract=sections[0].splitlines()[3]
sections[0],example=sections[0].split('| Invented example')
sections[1]=sections[1].replace('## A decision before confirmation','| Invented example'+example+'\n## A decision before confirmation')
assert len(abstract.split())>=150 and len(abstract.split())<=250 and len(sections)==10
links=re.findall('https://arxiv.org/abs/[0-9.]+',source)
assert len(links)==4
fonts={k:pdf.Font(fontfile='C:/Windows/Fonts/times'+suffix+'.ttf') for k,suffix in [('Body',''),('Bold','bd'),('Italic','i')]}
ink=(.08,.10,.14)
blue=(.05,.27,.34)
def put(x,y,t,z=11,f='Body',c=ink):
    assert x+fonts[f].text_length(t,z)<555,(x,t)
    page.insert_text((x,y),t,fontname=f,fontsize=z,color=c)
def para(t,z=11.5,f='Body',width=468,x=72,c=ink):
    global y
    line=''
    for w in t.split()+[None]:
        if w is None or fonts[f].text_length(line+' '+w,z)>width:
            put(x,y,line,z,f,c)
            y+=z*1.22
            line=w
        else: line=(line+' '+w).strip()
    y+=6
def make():
    global page,y
    d=pdf.open()
    with pdf.open(T) as template:
        d.insert_pdf(template,from_page=0,to_page=0,links=False,annots=False)
    page=d[0]
    for rect in [(0,344,612,792)]:
        page.add_redact_annot(rect,fill=(1,1,1))
    page.apply_redactions()
    for i,sec in enumerate(sections,1):
        if i>1: page=d.new_page(width=612,height=792)
        for key,font in fonts.items(): page.insert_font(fontname=key,fontbuffer=font.buffer)
        if i==1:
            title=sec.splitlines()[0][2:]
            assert title in page.get_text()
            subtitle='When Identical Agent Choices Hide Different Sources of Control'
            put((612-fonts['Italic'].text_length(subtitle,14))/2,163,subtitle,14,'Italic',blue)
            y=359
            para(abstract,11,'Body',418,97)
            lines=sec.splitlines()[4:]
        else:
            y=79
            lines=sec.splitlines()
        table=False
        for t in lines:
            if not t:continue
            if t.startswith('|'):
                if t.startswith('| ---'):continue
                cells=[x.strip() for x in t.strip('|').split('|')]
                widths={2:[132]+[42]*8,3:[135,333],4:[130,75,70,193],7:([200,135,133] if len(cells)==3 else [157,137,92,82]),8:[135,161,172]}[i]
                x=72
                page.draw_rect((72,y-12,540,y+4),fill=(.90,.94,.95) if not table else (1,1,1),color=None)
                for cell,w in zip(cells,widths,strict=True):
                    face='Body' if table else 'Bold'
                    assert fonts[face].text_length(cell,10.5)<w-6,cell
                    put(x+4,y,cell,10.5,face)
                    x+=w
                page.draw_line((72,y+4),(540,y+4),width=.4,color=(.7,.77,.8))
                table=True
                y+=16
                continue
            if table:y+=3
            table=False
            if t.startswith('## The false-positive'):
                page.draw_rect((72,y-14,540,y+12),fill=(.89,.95,.94),color=None)
                put(84,y+4,t[3:],14,'Bold',blue)
                y+=32
            elif t.startswith('# '):
                para(t[2:],18,'Bold',c=blue)
                y+=5
            elif t.startswith('## '):
                y+=3
                para(t[3:],13,'Bold',c=blue)
            elif t.startswith('!['):
                img=P/Path(t.split('(')[1][:-1]).name
                pix=pdf.Pixmap(str(img))
                ht=468*pix.height/pix.width
                page.insert_image((72,y-7,540,y-7+ht),filename=str(img))
                y+=ht+8
            elif t.startswith('~ '):para(t[2:],10.5,'Italic')
            elif t.startswith('https:'):
                page.insert_link(dict(kind=pdf.LINK_URI,uri=t,**{'from':pdf.Rect(72,y-12,250,y+4)}))
                para(t,11,c=blue)
                y+=6
            else:para(t)
        print(i,round(y))
        assert y<745,(i,y)
        put(72,758,'DispatchBench     /     Track 3',9,'Body',blue)
        put(527,758,str(i),10,'Bold',blue)
    d.set_metadata(dict(title='Whose Tie-Break Wins? When Identical Agent Choices Hide Different Sources of Control',author='Gaurav Sharma'))
    # Windows Times maps hyphen and space to multiple code points.
    for xref in {f[0] for pg in d for f in pg.get_fonts() if f[4] in fonts}:
        cmap=int(d.xref_get_key(xref,'ToUnicode')[1].split()[0])
        stream=d.xref_stream(cmap)
        stream=stream.replace(b'<0010> <00ad>',b'<0010> <002d>')
        stream=stream.replace(b'<0003> <00a0>',b'<0003> <0020>')
        d.update_stream(cmap,stream)
    return d.tobytes(garbage=4,deflate=True,no_new_id=True)
def norm(s):return ''.join(s.split()).replace('\u200b','')
def verify(data):
    doc=pdf.open(stream=data,filetype='pdf')
    assert len(doc)==10 and len(data)<=25_000_000
    assert 'The false-positive rate is at least the twin share times recall.' in doc[6].get_text()
    for number,pg in enumerate(doc,1):
        assert pg.get_text().strip().splitlines()[-1].strip()==str(number)
    assert [a.get('uri') for page in doc for a in page.get_links()]==links
    assert not doc.embfile_count()
    assert not re.search('draft|pending|provisional|awaits',' '.join(pg.get_text() for pg in doc),re.I)
    with pdf.open(T) as prior:
        for i in (1,):
            assert prior[i].get_pixmap().samples==doc[i].get_pixmap().samples
    print('PASS zero status terms, page 2 identical pixels')
    for i,(pg,sec) in enumerate(zip(doc,sections),1):
        txt=norm(pg.get_text())
        for t in sec.splitlines():
            if t.startswith(('![','| ---')):continue
            for part in t.lstrip('#~> ').replace('   /   ','|').split('|'):
                assert norm(part) in txt,(i,part[:45])
        assert 'guidancetext' not in txt and 'TieorBreak' not in txt
        assert len(pg.get_images())==int(i in (5,6))
        if i in (5,6):
            pix=pdf.Pixmap(doc,pg.get_images()[0][0])
            ref=pdf.Pixmap(str(P/f'figure{i-4}.png'))
            assert pix.samples==pdf.Pixmap(ref,0).samples
        pg.get_pixmap()
if __name__=='__main__':
    target=P.parent/'candidate/DispatchBench.pdf'
    data=make()
    verify(data)
    if sys.argv[1:]==['--create']:
        with target.open('xb') as f:f.write(data)
    saved=target.read_bytes()
    verify(saved)
    with pdf.open(stream=saved,filetype='pdf') as a,pdf.open(stream=data,filetype='pdf') as b:
        assert all(x.get_pixmap().samples==y.get_pixmap().samples for x,y in zip(a,b,strict=True))
    print('PASS ten rendered pages and text, figure pixels, four URI targets',len(saved),hashlib.sha256(saved).hexdigest())
