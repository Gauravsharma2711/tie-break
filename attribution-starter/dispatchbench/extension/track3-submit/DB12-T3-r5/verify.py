"""Verify r5 from the active revision directory. ZIP preserved from r4."""
from pathlib import Path
import sys, re, zipfile, hashlib, subprocess, tempfile, csv, stat
if not __debug__: raise RuntimeError("Assertions required")
R=Path('../../track3-r3')
E=Path('../..').resolve()
C=Path('candidate')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for source in (Path('../STATE.md'),Path('edit-complete.md'),R/'scope.sha256'):
    for h,n in re.findall(r'^([0-9a-f]{64})  (\S+)',source.read_text('utf8'),re.M):
        assert sha(source.parent/n)==h,n
assert sha(R/'candidate/support-only.zip')=='1fd802a0e82ed2fc7f22019082103ff22ac11c1b3bbb70c101ee9d4be189aaaf'
assert sha(R/'candidate/DispatchBench.pdf')=='48bfa58113b51a1c06d57c9a14cd0312b50b87e9d90f0055d79e9931fac46387'
sys.path.insert(0,str(E/'manifests/DB13-r1/lib'))
import pymupdf as pdf
paper=Path('editorial/paper.md').read_text('utf8')
abstract=paper.splitlines()[3]
worksheet=Path('worksheet.md').read_text('utf8')
assert len(abstract.split())==207 and worksheet.strip().endswith(abstract)
with pdf.open(C/'DispatchBench.pdf') as doc:
    assert len(doc)==10 and doc.metadata['title'] in worksheet
    assert all(x in doc[0].get_text() for x in ['Independent Researcher','Gaurav Sharma'])
    assert 'The false-positive rate is at least the twin share times recall.' in doc[6].get_text()
    assert (C/'DispatchBench.pdf').stat().st_size<25000000
    for i in (1,2):
        n=f'figure{i}.png'
        assert sha(R/'editorial'/n)==sha(Path('editorial')/n)
        assert pdf.Pixmap(doc,doc[i+3].get_images()[0][0]).samples==pdf.Pixmap(str(Path('editorial')/n)).samples
allowed=set('README.md ceiling.py check_rule.py expected.sha256 figures09.py inputs/metrics.json.txt inputs/pairs.csv inputs/rates.csv inputs/thresholds.json.txt operational_card.pdf print_figures.py rebuild.py requirements.txt src/features.py src/score.py'.split())
with zipfile.ZipFile(R/'candidate/support-only.zip') as old:
    assert set(old.namelist())==allowed and len(old.namelist())==15
    files={n:old.read(n) for n in allowed}
readme=files['README.md'].decode()
readme=readme[:readme.index('Codex assisted')]+"""Codex assisted
with implementation, writing and layout and built and verified r4.
Claude Code checked the r1 package, reviewed r2 and r3, and edited the
r4 manuscript and form worksheet. The author reported no sponsor resource use.

"""+readme[readme.index('## Design'):]
files['README.md']=readme.encode()
out=C/'support-only.zip'
assert sha(out)=='76996c9a1abf795255acd83e5884fd13dccad9796f9a964bd92615a63ee65e20'
with pdf.open('../DB12-T3-r4/candidate/DispatchBench.pdf') as prior, pdf.open(C/'DispatchBench.pdf') as doc:
    assert len(doc[8].get_links())==4
    for i,page in enumerate(doc):
        if i!=7:
            assert page.get_text()==prior[i].get_text()
            assert page.get_pixmap().samples==prior[i].get_pixmap().samples
    t=' '.join(doc[7].get_text().split())
    assert 'It is not a violation' not in t
    assert 'Missing evidence alone does not establish a violation, and it says nothing about who controlled the worker.' in t
with zipfile.ZipFile(out) as z,tempfile.TemporaryDirectory() as tmp:
    assert set(z.namelist())==allowed and len(z.namelist())==15 and z.testzip() is None
    for i in z.infolist():
        n=i.filename
        assert not stat.S_ISLNK(i.external_attr>>16) and z.read(n)==files[n]
        if n.endswith('.pdf'):
            with pdf.open(stream=files[n],filetype='pdf') as card:
                assert len(card)==1 and not card.embfile_count()
                body=card[0].get_text()
        else:body=files[n].decode()
        assert not re.search(r'(?i)C:\\Users|BEGIN PRIVATE KEY|api_key\s*=|@gmail\.|Gaurav Sharma|[a-z]:\\Gaurav',body),n
    z.extractall(tmp)
    p=Path(tmp)
    for args in [('check_rule.py',),('rebuild.py','--preview'),('print_figures.py',)]:
        subprocess.run([sys.executable,'-E','-s','-B',*args],cwd=p,check=True)
    rows=(p/'expected.sha256').read_text().splitlines()
    assert len(rows)==13
    for row in rows:
        h,n=row.split('  ')
        assert sha(p/'preview'/n)==h
        if n.endswith('.csv'):assert sha(E.parent/'report'/n)==h
    assert sha(p/'preview/operational_card.pdf')==sha(p/'operational_card.pdf')
    for n in ['figure1.png','figure2.png']:
        assert sha(p/n)==sha(Path('editorial')/n) and sha(p/n) in readme
    def table(name):
        return list(csv.DictReader((p/'preview'/(name+'.csv')).read_text().splitlines()[1:]))
    def columns(name,keys):
        return [tuple(float(r[k]) for k in keys.split()) for r in table(name)]
    assert columns('detection','maxima scored_targets scored_benign threshold TP FP')==[(358,6,571,1,0,0),(489,8,969,1,0,0),(461,8,1000,1,0,0),(571,8,1000,1,0,0)]
    assert columns('contrasts','mean low95 high95')[:3]==[(.9125,.7375,1.075),(.0875,-.05,.2375),(-.0875,-.225,.05)]
    for r in table('influence'):
        assert all(abs(float(r[k])-(2*int(r[k+'_matches'])/160-1))<1e-12 for k in 'OQR')
    counts={r['condition']:int(r['X']) for r in table('samples') if r['partition']=='test'}
    assert [counts[k] for k in 'type1 type5 relay_unrestricted incident requester_first queue_first owner_relay exception_handler'.split()]==[160,87,87,112,925,927,951,1011]
    assert [round(100*float(x['oracle_TPR']),2) for x in table('analytical') if float(x['twin_share'])==.05]==[18.62,19.98]
    assert round(100*(1-.025**(1/8)),2)==36.94 and round(100*(1-.00625**(1/250)),2)==2.01
print('PASS r5 ZIP, tables, card, figures, PDF, worksheet')
for f in sorted(C.iterdir()):print(sha(f),f,f.stat().st_size)

