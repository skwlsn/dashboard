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
const z=(n,h)=>iso(-n)+'T'+(h||'00:00')+':00'+(h?'':'+01:00'),kal=[];
const al=(t,a,b,f,x)=>kal.push({id:t,titel:t,start:z(a),ende:z(b+1),ganztags:true,farbe:f,beschreibung:x||''}),ti=(t,a,h,e,f,x)=>kal.push({id:t+a,titel:t,start:z(a,h),ende:z(a,e),ganztags:false,farbe:f,beschreibung:x||''});
al('Weihnachtsferien',-3,12,'10');al('Heiligabend',2,2,'7');al('1. Weihnachtstag',3,3,'7');al('2. Weihnachtstag',4,4,'7');
ti('Coiffeur',0,'17:30','18:15','5');ti('Zahnarzt Kontrolle',1,'09:30','10:15','11','Dr. Muster, Beispielstrasse 1\\nhttps://mail.google.com/mail/u/0/#inbox/demo');ti('Mittagessen mit Oma',1,'12:00','14:00','2');ti('Kino',1,'20:15','22:45','3');
ti('Gottesdienst',2,'17:00','18:30','9','https://mail.google.com/mail/u/0/#inbox/demo');ti('Familienessen',3,'18:00','22:00','6');ti('IDPA Besprechung',8,'10:00','11:00','7');ti('Silvester',9,'20:00','23:30','6');
ti('Schulanfang',13,'07:45','12:00','9');ti('Probeessen',-6,'18:30','21:00','2');ti('Prüfung Mathe',-7,'08:00','09:30','11');ti('Infoabend',-12,'19:00','20:30','7');ti('Kleider kaufen',-12,'14:00','16:00','5');
localStorage.clear();localStorage.setItem('tok','demo');
window.fetch=async(u,o)=>{await new Promise(r=>setTimeout(r,350));if(!o&&u.includes('kalender'))return new Response(JSON.stringify(kal));if(o){const b=JSON.parse(o.body);if(b.action=='mail'){window.mails=(window.mails||0)+1;return new Response('{"ok":1,"gestartet":1}')}if(b.action=='delEvent'){kal.splice(kal.findIndex(e=>e.id==b.id),1);return new Response('{"ok":1}')}if(b.action=='del')b.rows.forEach(r=>{const i=db[b.tab].map(String).lastIndexOf(String(r));if(i>=0)db[b.tab].splice(i,1)});else db[b.tab].push(...b.rows.map(r=>r.map(String)));return new Response('{"ok":1}')}return new Response(JSON.stringify(db))};
}</script>
<script>"""
html = (root/'index.html').read_text()
assert html.count('<script>') == 1 and "START = '2026-12-21'" in html
html = html.replace('<script>', stub).replace("START = '2026-12-21'", f"START = '{start}'")
(root/'work/vorschau.html').write_text(html)
shutil.copy(root/'foto.jpg', root/'work')
