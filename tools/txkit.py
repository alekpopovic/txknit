#!/usr/bin/env python3
"""Local TxKnit workflow. Python 3.10+, standard library only."""
import argparse, json, os, subprocess, sys, shutil
from pathlib import Path
from contextlib import contextmanager
ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
C=Path('codex')
tasks=json.loads((C/'tasks.json').read_text())
def stop(s):
    raise SystemExit(s)
def record(t):
    return C/'evidence'/(t['id']+'.json')
def status(t):
    p=record(t)
    if not p.exists(): return 'pending'
    try:
        e=json.loads(p.read_text())
        if not isinstance(e,dict) or e['id']!=t['id'] or e['status'] not in ('done','blocked'): raise ValueError
        for k in ('summary','risk'):
            if not isinstance(e[k],str) or not e[k].strip():raise ValueError
        if not isinstance(e['checks'],list) or not isinstance(e['files'],list):raise ValueError
        if e['status']=='done':
            if not e['checks'] or not e['files']:raise ValueError
            for c in e['checks']:
                if c['result']!='pass' or not c['command'].strip() or not c['observed'].strip():raise ValueError
            for f in e['files']:
                if not f or Path(f).is_absolute() or '..' in Path(f).parts:raise ValueError
            if t['gate'] and 'docs/releases/v'+t['version']+'.md' not in e['files']:raise ValueError
        return e['status']
    except (KeyError,ValueError,TypeError,AttributeError) as exc:
        stop(f'Invalid evidence {p}. Review schema in AGENTS.md. {exc}')
def inspect():
    if len(tasks)!=128:stop('Unexpected task count')
    ids={t['id'] for t in tasks}
    for p in (C/'evidence').glob('*.json'):
        if p.stem not in ids:stop('Unexpected evidence '+str(p))
    states=[]
    for n,t in enumerate(tasks,1):
        p=Path(t['path'])
        if t['id']!=f'{n:03d}' or t['requires']!=('none' if n==1 else f'{n-1:03d}') or not p.is_file() or t['gate']!=(n%8==0) or not p.read_text().startswith('# '+t['id']+' · '+t['title']):stop('Broken manifest '+str(n))
        s=status(t)
        if s!='pending' and any(v!='done' for v in states):stop('Out-of-order evidence '+t['id'])
        states.append(s)
    return states
def refresh():
    states=inspect()
    data=[dict(t,state=s,prompt=Path(t['path']).read_text()) for t,s in zip(tasks,states)]
    html=(C/'board.template.html').read_text().replace('__TASKS__',json.dumps(data,ensure_ascii=False).replace('<','\\u003c'))
    Path('TxKnit-Board.html').write_text(html)
    lines=['# TxKnit progress','',f"{states.count('done')} of {len(tasks)} verified records complete.",'','| ID | Milestone | Task | State |','|---|---|---|---|']
    for t,s in zip(tasks,states):
        lines.append(f"| {t['id']} | v{t['version']} | [{t['title']}]({t['path']}) | {s} |")
    Path('PROGRESS.md').write_text('\n'.join(lines)+'\n')
    return states
@contextmanager
def lock():
    p=C/'.runner.lock'
    try:p.mkdir()
    except FileExistsError:stop('Another runner may be active. See START-HERE.md.')
    try:yield
    finally:p.rmdir()
def invoke(t,args):
    effort=args.effort or t['effort']
    cmd=['codex','exec','--sandbox','workspace-write','-c',f'model_reasoning_effort="{effort}"','-']
    print(t['id'],t['title'],'·',effort,flush=True)
    if args.dry_run:
        print(cmd,'<',t['path'])
        return False
    if not shutil.which('codex'):stop('Install Codex CLI first')
    if subprocess.run(['git','rev-parse','--is-inside-work-tree'],stdout=subprocess.DEVNULL).returncode:stop('Initialize a local Git repository first.')
    p=record(t)
    if p.exists() and status(t)=='blocked' and not args.retry_blocked:stop('Review the blocker, then use --retry-blocked')
    p.parent.mkdir(exist_ok=True)
    cp=subprocess.run(cmd,input=Path(t['path']).read_text(),text=True)
    if cp.returncode:
        if p.exists() and status(t)=='done':
            e=json.loads(p.read_text())
            e.update(status='blocked',risk='Codex exited with code '+str(cp.returncode)+'. Recheck before retry.')
            p.write_text(json.dumps(e,indent=2)+'\n')
        refresh()
        stop('Codex command failed. Inspect changes.')
    if status(t)=='done':
        e=json.loads(p.read_text())
        if any(not Path(f).is_file() or ROOT not in Path(f).resolve().parents for f in e['files']):
            e.update(status='blocked',risk='At least one reported output is missing or outside this workspace.')
            p.write_text(json.dumps(e,indent=2)+'\n')
    states=refresh()
    if states[int(t['id'])-1]!='done':stop('Task incomplete. Review its evidence and diff.')
    return True
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['check','status','next','show','sync','run'])
    p.add_argument('number',nargs='?',type=int)
    p.add_argument('--limit',type=int,default=1)
    p.add_argument('--effort',choices=['medium','high'])
    p.add_argument('--dry-run',action='store_true')
    p.add_argument('--retry-blocked',action='store_true')
    args=p.parse_args()
    if args.number is not None and args.command!='show':p.error('Only show accepts a number')
    if not 1<=args.limit<=8:p.error('Use --limit 1..8')
    states=inspect()
    n=states.count('done')
    if args.command=='sync':
        with lock():refresh()
    if args.command in ('check','sync','status'):
        print(f'{len(tasks)} prompts · {n} done · {states.count("blocked")} blocked')
    if args.command=='show':
        if not args.number or not 1<=args.number<=len(tasks):p.error('show requires a task number 1..128')
        print(Path(tasks[args.number-1]['path']).read_text())
        return
    if n==len(tasks):print('All records complete. Publication remains manual.');return
    t=tasks[n]
    if args.command=='next':print(Path(t['path']).read_text())
    elif args.command=='run':
        with lock():
            if inspect()!=states:stop('Progress changed. Run again.')
            for item in tasks[n:n+args.limit]:
                if not invoke(item,args) or item['gate']:break
    else:print('Next',t['id'],t['title'],states[n],t['path'])
if __name__=='__main__':main()
