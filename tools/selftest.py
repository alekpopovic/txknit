"""Offline checks with a stand-in Codex CLI in a disposable copy."""
from pathlib import Path
import tempfile,shutil,os,sys,subprocess,json,struct,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1]
assert (root/'branding/github/social-preview.png').stat().st_size<1000000
for name,dim in [('social-preview',(1280,640)),('avatar',(1024,1024)),('readme-dark',(1600,380)),('readme-light',(1600,380))]:
    assert struct.unpack('>II',(root/f'branding/github/{name}.png').read_bytes()[16:24])==dim
for f in (root/'branding').rglob('*.svg'):ET.parse(f)
with tempfile.TemporaryDirectory() as tmp:
    w=Path(tmp)
    (w/'tools').mkdir()
    shutil.copy(root/'tools/txkit.py',w/'tools')
    shutil.copytree(root/'codex',w/'codex',ignore=shutil.ignore_patterns('evidence','.runner.lock'))
    env=os.environ.copy()
    env['PATH']=str(w)+os.pathsep+env['PATH']
    for k in ['GIT_DIR','GIT_WORK_TREE','GIT_INDEX_FILE']:env.pop(k,None)
    subprocess.run(['git','init','-q'],cwd=w,env=env,check=True)
    def cli(*a,good=True):
        r=subprocess.run([sys.executable,'tools/txkit.py',*a],cwd=w,capture_output=True,text=True,env=env)
        assert (r.returncode==0)==good,(a,r.stdout,r.stderr)
        return r.stdout
    assert '128 prompts' in cli('check')
    assert '001' in cli('next')
    assert '128' in cli('show','128')
    assert 'workspace-write' in cli('run','--dry-run')
    if os.name!='nt':
        stub=w/'codex-bin'
        stub.mkdir()
        env['PATH']=str(stub)+os.pathsep+env['PATH']
        exe=stub/'codex'
        exe.write_text("""#!/usr/bin/env python3
import json,sys,os,pathlib
i=sys.stdin.read().split()[1]
t=json.loads(pathlib.Path('codex/tasks.json').read_text())[int(i)-1]
p=pathlib.Path('docs/releases/v'+t['version']+'.md' if t['gate'] else 'fixture.md')
p.parent.mkdir(parents=True,exist_ok=True)
p.write_text('stub')
if os.environ.get('MODE')=='empty':sys.exit(0)
e=dict(id=i,status='blocked' if os.environ.get('MODE')=='block' else 'done',summary='fixture',risk='test',files=[str(p)],checks=[dict(command='fixture',observed='test',result='pass')])
pathlib.Path('codex/evidence/'+i+'.json').write_text(json.dumps(e))
sys.exit(3 if os.environ.get('MODE')=='error' else 0)
""")
        exe.chmod(0o755)
        for mode in ['empty','block']:
            env['MODE']=mode
            cli('run',good=False)
        cli('run',good=False)
        env['MODE']='pass'
        cli('run','--retry-blocked')
        cli('run','--limit','8')
        assert 'Next 009' in cli('status')
        env['MODE']='error'
        cli('run',good=False)
        assert '1 blocked' in cli('status')
        (w/'codex/evidence/009.json').write_text('{}')
        cli('check',good=False)
    print('PASS · manifest, branding, dry run and tracker checks. No actual Codex or Go task executed.')
