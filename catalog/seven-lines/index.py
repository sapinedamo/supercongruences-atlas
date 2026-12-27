"""Create a lightweight GitHub table and a self-contained, offline HTML reader."""
from pathlib import Path
import json,csv,math
from collections import defaultdict
from fractions import Fraction
r=list(csv.DictReader(open('CM.csv')))
b=list(csv.DictReader(open('bounds.csv')))
assert len(r)==len(b) and all((x['line'],x['N'],x['sign'])==(y['line'],y['N'],'+' if y['sign']=='1' else '-') for x,y in zip(r,b))
assert len({x['a1'] for x in r})==len(r)
groups=defaultdict(list)
for x,y in zip(r,b):
    x['terms']=y['terms']
    y0=Fraction(x['N'])/int(x['line'].split('-')[1].rstrip('ab'))
    x['D']=-4*y0.numerator*y0.denominator
    groups[x['line']].append(x)
p=Path('data')
p.mkdir(exist_ok=True)
for k,v in groups.items():
    with (p/(k+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,list(v[0]))
        w.writeheader()
        w.writerows(v)
with open('summary.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow('line N sign D x W C signed_rate terms'.split())
    for x in r:w.writerow([x[k] for k in ('line','N','sign','D')]+[format(float(x[k]),'.12g') for k in ('x','W','C','signed_rate')]+[x['terms']])
html="""<!DOCTYPE html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Seven Lines | CM browser</title>
<style>
*{box-sizing:border-box}body{background:#f6f6f1;color:#123047;margin:auto;max-width:1120px;font:16px system-ui,sans-serif;padding:2vw}
h1{font:42px Georgia;margin:.4em 0}h2{font:25px Georgia}small{color:#265d5b;font-weight:bold;letter-spacing:.05em}
button,input,select{border:1px solid #b6c8cb;background:white;color:#123047;padding:10px;border-radius:4px;font-size:15px}
label{display:inline-block;padding:.3em}section{padding:16px;background:white;border-top:3px solid #136e68;margin:18px 0;overflow-wrap:anywhere}
#table{overflow:auto;max-height:48vh}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums;text-align:right}
th{position:sticky;top:0;background:#123047;color:white}td,th{padding:.45em .8em;white-space:nowrap;border-bottom:1px solid #d4dddb}
tr:hover,tr.on{background:#d6ece8}button,tr{cursor:pointer}td button{padding:4px 10px}p{line-height:1.5}code{font-size:14px}a{color:#00685d}
</style><small>SUPERCONGRUENCES ATLAS / REAL CM DATA</small><h1>Seven Lines</h1>
<p>Explore the cusp branches of the seven trinomial series. For each row, the weighted sum with terms (n + W) zⁿ ∏ Tₙ(bᵢ,cᵢ) is compared with C/π. Displayed values are approximations. The parameter N specifies τ = i√(N/ℓ).</p>
<label>Line <select id=line><option value="">All seven</option></select></label>
<label>Branch <select id=side><option value="">Both</option><option>+</option><option>−</option></select></label>
<label>N <input id=n placeholder="e.g. 9 or 19/2" size=12></label>
<label>Order <select id=order><option>Line</option><option>Fastest first</option><option>Smallest |D|</option></select></label>
<button id=reset>Reset</button><p id=count></p><div id=table><table><thead><tr><th>Line</th><th>N</th><th>Sign</th><th>D</th><th>x</th><th>W</th><th>C</th><th>|rate|</th></tr></thead><tbody id=body></tbody></table></div><section id=detail></section>
<p>Each row passed direct interval tests on the unweighted and weighted sums with absolute discrepancies below 10⁻³² at working precision. This is a numerical dataset. See the <a href="https://hexagonmath.org/2612.09664v1">source preprint</a> and README for definitions and scope.</p>
<script>
const rows=DATASET,$=id=>document.getElementById(id),f=x=>Number(x).toPrecision(7);
for(let l of new Set(rows.map(x=>x.line))) $('line').add(new Option(l,l));
const display=(x,tr)=>{
 document.querySelectorAll('.on').forEach(t=>t.classList.remove('on'));tr.classList.add('on');
 $('detail').innerHTML='<small>SELECTED EVALUATION</small><h2>'+x.line+' &nbsp; N = '+x.N+' &nbsp; '+x.sign+'</h2><p>Discriminant '+x.D+' · '+x.terms+' direct terms · |rate| '+f(Math.abs(x.signed_rate))+'</p>'+['x','W','C','z','b1','c1','b2','c2','b3','c3','X','lambda','F'].map(k=>'<b>'+k+'</b> &nbsp;<code>'+x[k]+'</code>').join('<br>');
};
function draw(){
let v=rows.filter(x=>(!$('line').value||x.line==$('line').value)&&(!$('n').value||x.N==$('n').value.trim())&&(!$('side').value||x.sign==$('side').value.replace('−','-')));
const by=$('order').selectedIndex;if(by)v.sort((a,b)=>by===1?Math.abs(a.signed_rate)-Math.abs(b.signed_rate):b.D-a.D);
$('body').replaceChildren(); $('detail').textContent='No matching row.';$('count').textContent=v.length+' entries. Select a line in the table for the coefficients below.';
for(let x of v){let tr=document.createElement('tr');tr.innerHTML='<td><button>'+x.line+'</button></td><td>'+x.N+'</td><td>'+x.sign+'</td><td>'+x.D+'</td>'+[x.x,x.W,x.C,Math.abs(x.signed_rate)].map(a=>'<td>'+f(a)+'</td>').join('');tr.onclick=()=>display(x,tr);$('body').append(tr);}
if(v.length)display(v[0],$('body').firstChild);$('table').scrollTop=0}
for(let k of ['line','side','n','order'])$(k).oninput=draw;
$('reset').onclick=()=>{for(let k of ['line','side','order'])$(k).selectedIndex=0;$('n').value='';draw()};draw();
</script></html>"""
Path('Seven_Lines.html').write_text(html.replace('DATASET',json.dumps(r,separators=(',',':'))))
print(len(r),'rows,',len({x['D'] for x in r}),'order discriminants')

