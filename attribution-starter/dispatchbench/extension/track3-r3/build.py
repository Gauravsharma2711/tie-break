from pathlib import Path
import hashlib,sys,zipfile,tempfile,subprocess,os,re
D=Path(__file__).resolve().parent
R=D.parent/'track3-r2'
C=D/'candidate'
E=D/'editorial'
for d in [C,E,D/'proofs']: d.mkdir(exist_ok=True)
def digest(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def verify():
    assert digest(R/'scope.sha256')=='cf505f2c6433ce78df2820c9074e8d03a1ee3e627d5e8812147b2d6ea19f9758'
    for line in (R/'scope.sha256').read_text().splitlines():
        h,n=line.split('  ')
        assert digest(R/n)==h,n
    assert digest(R/'handoff.md')=='6ffd2ae363cf03ae0ca76e1de56ea086a696c080fd4d33dd43bbff93c2d5b002'
def read(n):return (R/n).read_text('utf8')
def write(n,s): (D/n).write_text(s,encoding='utf8',newline='\n')
verify()
assert 'PASS (technical only)' in read('review.md')
s=read('editorial/paper.md')
for a,b in [
('a privately directed script','an owner-directed script'),
('extra observations cannot resolve identical behavior','longer histories of choices and rankings cannot distinguish these two scripts'),
('A ranking tells us whose preference won.', 'We can see which rankings matched a choice.'),
('The Type 5 proxy represented close steering and sent the owner’s choice to the same executor. A blocked control withheld that direction. A second script directed the worker toward X while ignoring O.', 'The owner-directed script (Type 5 proxy) received a private instruction to choose the owner’s top job on every offer. The blocked control withheld that instruction. In the X-only instruction control, the worker received instructions to choose X regardless of the owner’s ranking.'),
('When a relay looks directed','When a relay matches the owner-directed script'),
('the scripted directed worker','the owner-directed script'),
('the relay and directed script','the authorized relay and owner-directed script'),
('The directed proxy','The owner-directed script'),
('The protocol anticipated saturation.', 'The protocol predicted saturation because all 250 authorized exception handlers followed the requester on every offer. That group alone supplied more than the ten maximum scores needed.'),
('The intervention changed preference for X while requester rankings stayed fixed.', 'The intervention was designed to increase preference for X while requester rankings stayed fixed.'),
('the directed script use the same inputs','the owner-directed script receive the same offers'),
('of their directed counterparts','of the paired owner-directed scripts'),
('Whose ranking did it follow?','Which rankings matched?'),
('Why it was followed','Why the choice was made'),
('Suppose a fraction β of benign cases','Suppose a fraction of benign cases (the twin share)'),
('False-positive rate ≥ β × recall','False-positive rate ≥ twin share × recall'),
('β = 1','the twin share is 100%'),
('estimate β','estimate the twin share'),
('Claude Code in the Claude app reviewed earlier phases and checked the preceding submission package.', 'Claude Code reviewed earlier phases, checked the r1 package and independently reviewed revision r2.'),
('Codex prepared this revision and its figures.', 'Codex prepared revision r3 and its figures.')]:
    assert a in s,a
    s=s.replace(a,b)
abstract=s.splitlines()[3]
assert 150<=len(abstract.split())<=250
write('editorial/paper.md',s)
write('editorial/render.py',read('editorial/render.py'))
f=read('editorial/print_figures.py').replace('Scripted direction','Owner-directed script').replace('Ignore owner','X-only instruction')
write('editorial/print_figures.py',f)
sys.path.insert(0,str(E))
from print_figures import render
import render as renderer
with zipfile.ZipFile(R/'candidate/support-only.zip') as z: files={k:z.read(k) for k in z.namelist()}
assert len(files)==15
for n,buf in render(D.parent.parent/'report').items():(E/n).write_bytes(buf)
data=renderer.make()
renderer.verify(data)
(C/'DispatchBench.pdf').write_bytes(data)
readme=files['README.md'].decode().replace(digest(R/'editorial/figure1.png'),digest(E/'figure1.png')).replace('Claude Code reviewed earlier work and checked the\npreceding package.', 'Claude Code checked the r1 package and independently\nreviewed r2. Codex prepared r3.').replace('## Print SHA-256',"""## Design and aggregate provenance

The owner-directed script (type5) and authorized relay (relay_unrestricted)
both select the owner's first job by construction. The X-only instruction
control (ignoring_supervisor) ignores that ranking. The exception_handler
policy always follows the requester, so all 250 complete calibration worlds
in that group score 1. See samples.csv for group size and detection.csv
for the overall maximum count at eight decisions.

The frozen Phase 08 report records 11 cap exceedances among 20 attempts
in the initial block. This author-reported count is distinct from the 11
ambiguous outcomes at confirmation. The aggregate tables alone cannot
reconstruct initial cap exceedances or verify controller implementation.

## Print SHA-256""")
files['README.md']=readme.encode()
files['print_figures.py']=f.encode()
with zipfile.ZipFile(C/'support-only.zip','w') as z:
    for n,b in sorted(files.items()):
        assert re.fullmatch(r'(?:inputs/|src/)?[\w.-]+',n)
        assert not re.search(rb'(?i)track\s*2|C:\\Users|BEGIN PRIVATE KEY|api_key\s*=',b)
        z.writestr(zipfile.ZipInfo(n),b)
with tempfile.TemporaryDirectory() as tmp,zipfile.ZipFile(C/'support-only.zip') as z:
    assert z.testzip() is None
    z.extractall(tmp)
    p=Path(tmp)
    for args in [('check_rule.py',),('rebuild.py','--preview'),('print_figures.py',)]:
        subprocess.run([sys.executable,'-E','-s','-B',*args],cwd=p,check=True)
    entries=(p/'expected.sha256').read_text().splitlines()
    assert len(entries)==13
    for l in entries:
        h,n=l.split('  ')
        assert digest(p/'preview'/n)==h
        if n.endswith('.csv'):assert digest(D.parent.parent/'report'/n)==h
    for n in ['figure1.png','figure2.png']:assert digest(p/n)==digest(E/n)
worksheet=read('worksheet.md').split('## Project summary')[0].replace('DB12-T3-r2','DB12-T3-r3').split('- Sponsor use')[0]
write('worksheet.md',worksheet+'- Sponsor use — none reported by the author. Claude Code reviewed earlier phases, checked r1 and independently reviewed r2. Codex assisted with implementation, checks, writing and layout and prepared r3.\n\n## Project summary ('+str(len(abstract.split()))+' words)\n\n'+abstract+'\n')
verify()
print('Verified r2, all 13 outputs, seven aggregate tables, two figures and four links. Abstract',len(abstract.split()))
for n in C.iterdir():print(n.name,n.stat().st_size,digest(n))

