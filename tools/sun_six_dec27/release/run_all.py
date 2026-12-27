"""Run one paper or all papers on a CPU and compare the supplied records."""
import argparse, hashlib, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def check(entry):
    folder=ROOT/entry['directory']
    run=subprocess.run([sys.executable,'-B',entry['script'],*entry['arguments']],
        env=dict(os.environ,PYTHONUTF8='1',PYTHONIOENCODING='utf-8',PYTHONHASHSEED='0',PYTHONOPTIMIZE=''),
        cwd=folder,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    expected=(folder/entry['record']).read_text(encoding='utf-8').rstrip('\n')
    actual=run.stdout.decode('utf-8').replace('\r\n','\n').rstrip('\n')
    which=f"{folder.name}/{entry['script']}"
    if run.returncode!=0:
        return False, f"FAIL {which} (exit {run.returncode})\n"+run.stderr.decode('utf-8','replace')
    if actual!=expected:
        pairs=zip(actual.splitlines(),expected.splitlines())
        pos=next((i for i,(a,b) in enumerate(pairs,1) if a!=b),'end')
        return False,f"DIFF {which} near line {pos}. Compare the local output with {entry['record']}."
    return True,'PASS '+which

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--paper',type=int,choices=range(1,7))
    parser.add_argument('--jobs',type=int,default=1)
    parser.add_argument('--integrity-only',action='store_true')
    args=parser.parse_args()
    if args.jobs<1:parser.error('jobs must be positive')
    for row in (ROOT/'SHA256SUMS').read_text(encoding='utf8').splitlines():
        h,name=row.split('  ',1)
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=h:
            raise SystemExit('Contents changed: '+name)
    print('File integrity OK.',flush=True)
    if args.integrity_only:return
    entries=[e for e in json.loads((ROOT/'checks.json').read_text(encoding='utf8'))
             if args.paper is None or e['paper']==args.paper]
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results=list(pool.map(check,entries))
    for ok,msg in results:print(msg,flush=True)
    k=sum(ok for ok,msg in results)
    print(f"{k}/{len(entries)} records reproduced.")
    if k!=len(entries):raise SystemExit(1)

if __name__=='__main__':
    main()
