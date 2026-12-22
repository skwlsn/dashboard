"""Baut work/vorschau.html: die echte App mit Beispieldaten, ohne Token und ohne Google."""
import datetime as d, pathlib, shutil
root = pathlib.Path(__file__).parent.parent
start = d.date.today() - d.timedelta(days=d.date.today().weekday() + 42)
stub = """<script>{
const T=new Date(),iso=n=>{const x=new Date(T);x.setDate(x.getDate()-n);return x.getFullYear()+'-'+String(x.getMonth()+1).padStart(2,'0')+'-'+String(x.getDate()).padStart(2,'0')};
const db={saetze:[],einheiten:[],koerpergewicht:[[iso(150),'71.5'],[iso(120),'72.4'],[iso(90),'72.9'],[iso(60),'74.1'],[iso(30),'74.6'],[iso(2),'75.8']]};
const wd=(T.getDay()+6)%7,up=[[0,1.1,2,2.2,3.1,3.8,4.6],[0,.6,1.8,2.4,2.3,3.4,4]];
const ex=[['Incline bench press',60,2.5],['Cable rows',55,2.5],['Shoulder press',40,1.1],['JM press',30,1.4],['Preacher curls',25,.8]];
for(let w=6;w>=0;w--)[[0,'gym'],[1,'box'],[3,'gym'],[3,'box'],[4,'gym'],[4,'box']].forEach(([t,y])=>{const n=w*7+wd-t;if(n<(t==1?0:1))return;db.einheiten.push([iso(n),y]);
 if(y=='gym'&&t)(t==3?ex.slice(0,2):ex.slice(2)).forEach(([e,k,s],i)=>db.saetze.push([iso(n),'',e,'1',String(k+Math.round(up[i%2][6-w]*s*2)/2),i%2?'6':'8']))});
localStorage.clear();localStorage.setItem('tok','demo');
window.fetch=async(u,o)=>{await new Promise(r=>setTimeout(r,350));if(o){const b=JSON.parse(o.body);if(b.action=='del')b.rows.forEach(r=>{const i=db[b.tab].map(String).lastIndexOf(String(r));if(i>=0)db[b.tab].splice(i,1)});else db[b.tab].push(...b.rows.map(r=>r.map(String)));return new Response('{"ok":1}')}return new Response(JSON.stringify(db))};
}</script>
<script>"""
html = (root/'index.html').read_text()
assert html.count('<script>') == 1 and "START = '2026-12-21'" in html
html = html.replace('<script>', stub).replace("START = '2026-12-21'", f"START = '{start}'")
(root/'work/vorschau.html').write_text(html)
shutil.copy(root/'foto.jpg', root/'work')
