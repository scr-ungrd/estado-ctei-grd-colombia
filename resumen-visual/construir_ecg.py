"""Plantilla del resumen visual de «Estado de la CTeI en GRD» (scr-ungrd/estado-ctei-grd-colombia).

Escribe _resumen-visual.html con el marcador /*__DATOS__*/null. La celda Python que va antes de
«# Introducción» en index.qmd lo reemplaza, en cada render, por las cifras calculadas desde las
hojas (procesos por año, amenazas, ciencia abierta). Las demás cifras son las que el texto da
escritas (convocatorias, demandas, grupos, posgrados, MEGIR, género, patentes).
Reutiliza el CSS y el JavaScript del generador de la serie CRC (construir.py de CRC000).
Uso: python construir_ecg.py <ruta a construir.py de CRC000> <salida _resumen-visual.html>
"""
import importlib.util, sys
from pathlib import Path

spec = importlib.util.spec_from_file_location('crc', sys.argv[1]); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
TOUR = C.TAIL[C.TAIL.index('/* Al abrir el desplegable'):]

CSS_EXTRA = """
#crcd .wr2{background:var(--panel);color:var(--muted);border-radius:8px;padding:6px 10px;font-size:12.5px}
#crcd .dm{font-size:13px;line-height:1.4}
#crcd .dm .ms{border-left:3px solid var(--blue);padding:2px 0 2px 8px;margin:6px 0}
#crcd .dm ul{margin:6px 0 0;padding-left:18px}#crcd .dm li{margin:2px 0}
#crcd .dm b{color:var(--navy)}
#crcd .br{grid-column:1/-1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;border-color:#e4a11b}
#crcd .br .hd2{grid-column:1/-1;font-size:15.5px;font-weight:800;color:var(--navy);line-height:1.3}
#crcd .br .fg{height:120px}
@media(max-width:620px){#crcd .br{grid-template-columns:minmax(0,1fr)}}
/* Desplegable propio (el sitio es Quarto): misma estructura de clases que usa el CSS común */
details.myst-dropdown:has(#crcd){border:1px solid #dde2ec;border-radius:10px;margin:0 0 1.6rem;background:#f4f6fa}
details.myst-dropdown:has(#crcd)>summary{list-style:none;cursor:pointer;padding:10px 14px;font-weight:600;display:flex;align-items:center;justify-content:space-between;gap:8px}
details.myst-dropdown:has(#crcd)>summary::-webkit-details-marker{display:none}
details.myst-dropdown:has(#crcd)>summary .myst-dropdown-header-icon{transition:transform .2s}
details.myst-dropdown[open]:has(#crcd)>summary .myst-dropdown-header-icon{transform:rotate(90deg)}
details.myst-dropdown:has(#crcd)>#crcd{margin:0;padding:0 12px 12px;background:#fff;border-radius:0 0 10px 10px}
#crcd h4{margin-top:10px!important}
"""

BODY = r"""
const P=D.proc,A=D.am,OA=D.oa,CA=D.ca;
const KP=[[41,'convocatorias de Minciencias con GRD, de 92 (2022–2026)'],[59,'grupos de investigación con alta relación con GRD'],[P.con_f,'% de la producción 2020–2026 es conocimiento del riesgo',1],[OA.si_f,'% de los productos con dato declarado comparte datos abiertos',1]];
""" + C.KP_JS + r"""
/* ---- Fila 1, izquierda: las cuatro dimensiones ---- */
const DM={
 fin:['Financiación','Minciencias abrió la puerta a la GRD, pero los territorios la piden menos.',['41 de 92 convocatorias (2022–2026) admitieron proyectos o capital humano en GRD; 6 con líneas explícitas.',`El ${D.fin.si_pct} de los productos revisados declara financiación; Minciencias aparece en el ${D.fin.min_pct} de los financiados.`,'Demandas territoriales en GRD: 71 en 2023–2024 y 20 en 2025–2026.']],
 cap:['Capacidades','Hay grupos consolidados y oferta de posgrado, pero no un doctorado en GRD.',['59 grupos de investigación con alta relación con GRD, sobre todo en ingeniería y ciencias naturales.','13 institutos de investigación (8 reconocidos por Minciencias) y 4 centros de ciencia.','10 especializaciones y 13 maestrías; ningún doctorado acreditado específico.']],
 pro:['Producción','Sólida y creciente, liderada por universidades, pero concentrada en el diagnóstico.',[`El ${P.pct[0]} de la producción 2020–2026 es conocimiento del riesgo (${fmt(P.con)} de ${fmt(P.n)}).`,`Sismo (${A.pct[0]}), movimientos en masa (${A.pct[1]}) e inundación (${A.pct[2]}) concentran la atención.`,`Solo el ${OA.si_pct} comparte datos abiertos y el ${CA.si_pct}, código; cerca del 69 % de los investigadores son hombres.`]],
 tra:['Transferencia','El conocimiento llega poco a los territorios.',['En el MEGIR 2025, 6 departamentos participaron en CTeI y ninguno invirtió presupuesto propio.','De 1.103 respuestas municipales, 12 municipios formulan y 12 ejecutan proyectos de CTeI.','Hace falta promover la CTeI desde los CDGRD y CMGRD hacia los CODECTI.']]};
const dmEl=$('crcd-dm');
function setDm(k){const d=DM[k];dmEl.innerHTML=`<div class="ms"><b>${d[1]}</b></div><ul>${d[2].map(t=>`<li>${t}</li>`).join('')}</ul>`;R.querySelectorAll('#crcd-dmb button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.k===k));}
$('crcd-dmb').innerHTML=Object.entries(DM).map(([k,d],i)=>`<button data-k="${k}" aria-pressed="${i===0}">${i+1}. ${d[0]}</button>`).join('');
R.querySelectorAll('#crcd-dmb button').forEach(b=>b.addEventListener('click',()=>setDm(b.dataset.k)));setDm('fin');

/* ---- Fila 1, derecha: de dónde salen las cifras ---- */
const SRC=['Vigilancia','Financiación','Capacidades','Minciencias, SIPI','MEGIR'],PH=['F1 Financiación','F2 Capacidades','F3 Producción','F4 C. abierta','F5 Transferencia'],RES='Síntesis';
const E1=[[3,0],[1,0],[2,1],[0,2],[3,2],[1,3],[4,4]],E2=[0,1,2,3,4],E3=[];
""" + C.FLOW_JS + r"""
/* ---- Tarjetas ---- */
const T=[
 {l:'1 · Convocatorias',b:'41 de 92',t:'convocatorias de Minciencias (2022–2026) admitieron proyectos o capital humano en GRD; 6 con líneas explícitas.',n:'Falta un sistema que siga los proyectos financiados y sus productos.'},
 {l:'2 · Demandas territoriales',b:'71 → 20',t:'declaraciones de los CODECTI con alta relación con la GRD, de 2023–2024 a 2025–2026.',n:'Se recomienda promoverlas para el bienio 2027–2028.'},
 {l:'3 · Capacidades',b:'59',t:'grupos de investigación con alta relación con GRD; hay 10 especializaciones y 13 maestrías, pero ningún doctorado.',n:'Grupos: ingeniería (18), ciencias naturales (15), salud (7) y sociales (7).'},
 {l:'4 · Procesos de la GRD',b:P.pct[0],t:`de la producción 2020–2026 es conocimiento del riesgo; reducción ${P.pct[1]} y manejo ${P.pct[2]}.`,n:`${fmt(P.n)} productos clasificados; ${P.years[P.years.length-1]} es un año en curso.`},
 {l:'5 · Amenazas',b:A.pct[0],t:`de la producción con amenaza identificada es riesgo sísmico; siguen movimientos en masa (${A.pct[1]}) e inundación (${A.pct[2]}).`,n:`Las demás amenazas, cada una con ${A.resto} o menos.`},
 {l:'6 · Ciencia abierta',b:OA.si_pct,t:`de los productos con dato declarado comparte datos abiertos; el ${CA.si_pct} comparte código.`,n:'Limita la reproducibilidad y el aprovechamiento de los resultados.'}];
const gr=R.querySelector('.gr');
gr.insertAdjacentHTML('beforeend',T.map((c,k)=>`<div class="tl" data-i="${k}"><div class="lb">${c.l}</div><div class="row"><div class="bg">${c.b}</div><div class="tx">${c.t}</div></div><div class="fg"><svg></svg></div><div class="nt">${c.n}</div></div>`).join(''));
gr.insertAdjacentHTML('beforeend',`<div class="tl br" data-i="b"><div class="hd2">La brecha principal no son las capacidades para generar conocimiento, sino su transferencia, aplicación, apertura y territorialización.</div>
<div><div class="lb">Territorio (MEGIR 2025)</div><div class="fg" id="crcd-b1"><svg></svg></div><div class="nt">Ningún departamento invirtió presupuesto propio en CTeI.</div></div>
<div><div class="lb">Género</div><div class="fg" id="crcd-b2"><svg></svg></div><div class="nt">252 investigadores del registro de capacidades; 6 sin clasificar.</div></div>
<div><div class="lb">Patentes 2020–2025</div><div class="fg" id="crcd-b3"><svg></svg></div><div class="nt">Lideradas por universidades, con industria nacional.</div></div></div>`);
const tiles=[...gr.querySelectorAll('.tl[data-i]')].filter(t=>/\d/.test(t.dataset.i)),figs=tiles.map(t=>t.querySelector('.fg'));
""" + C.BARS + r"""
const PC={Conocimiento:'#0279b0',Reduccion:'#f39a4c',Manejo:'#9e1f1a'},PN={Conocimiento:'Conocimiento',Reduccion:'Reducción',Manejo:'Manejo'};
const AN={'Riesgo sismico':'Sismo','Movimientos en masa':'Mov. masa','Inundación':'Inundación','Variabilidad climatica':'Var. climática','Volcanes':'Volcanes','Sequia':'Sequía','Incendios forestales':'Incendios','Tsunami':'Tsunami','El Niño':'El Niño','Avenidas torrenciales':'Avenidas','Erosion costera':'Erosión cost.','Inundación urbana':'Inund. urbana','Olas de calor':'Calor'};
const hb=(svg,it,max,p,o={})=>{const W=svg.clientWidth,H=svg.clientHeight,lw=o.lw||92,top=o.top||16,rh=(H-top)/it.length;let s='';
  it.forEach(([lab,v,c,tt,vl],k)=>{const q=ease(p*1.6-k*.08),w=(W-lw-38)*v/max*q,y=top+k*rh;s+=`<g data-t="${esc(tt)}"><rect x="0" y="${y}" width="${W}" height="${rh}" fill="transparent"/><text x="0" y="${y+rh/2+4}" style="font-size:10.5px">${lab}</text><rect x="${lw}" y="${y+rh*.18}" width="${Math.max(0,w)}" height="${rh*.64}" rx="2" fill="${c}"/>${q>.9?`<text x="${lw+w+4}" y="${y+rh/2+4}" style="font-size:10.5px;font-weight:700">${vl}</text>`:''}</g>`;});return s;};
const DR=[
 p=>{const f=figs[0],W=f.clientWidth,H=f.clientHeight,cols=23,rows=4,cw=W/cols,ch=Math.min((H-18)/rows,cw),n=Math.round(ease(p)*92);let s=`<text x="0" y="10" style="font-size:10.5px;font-weight:700"><tspan style="fill:#0279b0">■ admiten GRD (41)</tspan>  <tspan style="fill:#8a93a6">■ sin GRD (51)</tspan></text>`;
   for(let k=0;k<92;k++){const i=k%cols,j=Math.floor(k/cols),c=k>=n?css('--line'):(k<41?'#0279b0':'#c9cfdb'),t=k<41?'Convocatoria que admite proyectos o capital humano en GRD':'Convocatoria sin GRD';
     s+=`<g data-t="${t}"><rect x="${i*cw+1}" y="${18+j*ch+1}" width="${cw-2}" height="${ch-2}" rx="2" fill="${c}"/></g>`;}return s;},
 p=>{const f=figs[1],W=f.clientWidth,H=f.clientHeight,B=[['2023–2024',71,397,'; 27 departamentos'],['2025–2026',20,430,'']],top=16,bot=H-14,bw=W/2-30,mx=450;
   let s=`<text x="0" y="10" style="font-size:10.5px;font-weight:700"><tspan style="fill:#d8572a">■ con alta relación con GRD</tspan>  <tspan style="fill:#c9cfdb">■ total de declaraciones</tspan></text>`;
   B.forEach(([b,g,t,d],k)=>{const q=ease(p*1.6-k*.2),x=k*(W/2)+15,ht=(bot-top)*t/mx*q,hg=(bot-top)*g/mx*q;
     s+=`<g data-t="${b}: ${g} de ${t} declaraciones con alta relación con GRD${d}"><rect x="${x}" y="${bot-ht}" width="${bw}" height="${ht}" rx="3" fill="#c9cfdb"/><rect x="${x}" y="${bot-hg}" width="${bw}" height="${hg}" rx="3" fill="#d8572a"/>${q>.9?`<text x="${x+bw/2}" y="${bot-hg-4}" text-anchor="middle" style="font-weight:700">${g}</text><text x="${x+bw/2}" y="${bot-ht+12}" text-anchor="middle" class="ax" style="font-size:10px">${t}</text>`:''}<text x="${x+bw/2}" y="${H-2}" text-anchor="middle" class="ax">${b}</text></g>`;});return s;},
 p=>ttl('Posgrados en GRD')+bars(figs[2].querySelector('svg'),[['Especialización',10,'#0279b0','10 especializaciones en GRD','10'],['Maestría',13,'#0279b0','13 maestrías en GRD','13'],['Doctorado',.15,'#9e1f1a','Ningún doctorado acreditado específico en GRD','0']],15,p,{top:24}),
 p=>{const f=figs[3],W=f.clientWidth,H=f.clientHeight,top=18,bot=H-14,Y=P.years,n=Y.length,gw=W/n,K=['Conocimiento','Reduccion','Manejo'],mx=Math.max(...Y.map((y,i)=>K.reduce((a,k)=>a+P.by[k][i],0)));
   let s=`<text x="0" y="10" style="font-size:10.5px;font-weight:700">${K.map(k=>`<tspan style="fill:${PC[k]}">■ ${PN[k]}</tspan>`).join('  ')}</text>`;
   Y.forEach((y,i)=>{const q=ease(p*1.6-i*.08);let yy=bot;const tot=K.reduce((a,k)=>a+P.by[k][i],0);
     s+=`<g data-t="${y}${i===n-1?' (en curso)':''}: ${K.map(k=>`${PN[k]} ${P.by[k][i]}`).join(', ')}"><rect x="${i*gw}" y="${top}" width="${gw}" height="${bot-top}" fill="transparent"/>`;
     K.forEach(k=>{const h=(bot-top)*P.by[k][i]/mx*q;yy-=h;s+=`<rect x="${i*gw+3}" y="${yy}" width="${gw-6}" height="${h}" fill="${PC[k]}" opacity="${i===n-1?.55:1}"/>`;});
     s+=`<text x="${i*gw+gw/2}" y="${H-2}" text-anchor="middle" class="ax" style="font-size:10px">${y}</text>${q>.9?`<text x="${i*gw+gw/2}" y="${yy-3}" text-anchor="middle" style="font-size:10px;font-weight:700">${tot}</text>`:''}</g>`;});return s;},
 p=>{const it=A.top.slice(0,6).map(([k,v],i)=>[AN[k]||k,v,i===0?'#9e1f1a':(i<3?'#d8572a':'#f39a4c'),`${k}: ${v} productos`,fmt(v)]);return hb(figs[4].querySelector('svg'),it,A.top[0][1],p,{lw:84,top:4});},
 p=>{const f=figs[5],W=f.clientWidth,H=f.clientHeight,R2=[['Datos abiertos',OA.si,OA.n],['Código abierto',CA.si,CA.n]],top=22,rh=(H-top-6)/2;
   let s=`<text x="0" y="10" style="font-size:10.5px;font-weight:700"><tspan style="fill:#0279b0">■ sí comparte</tspan>  <tspan style="fill:#c9cfdb">■ no</tspan></text>`;
   R2.forEach(([l,si,n],k)=>{const y=top+k*rh,w=W-100,q=ease(p*1.6-k*.2),ws=w*si/n*q;s+=`<g data-t="${l}: ${fmt(si)} de ${fmt(n)} productos"><text x="0" y="${y+rh/2+4}" style="font-size:10.5px">${l}</text><rect x="96" y="${y+rh*.2}" width="${w*q}" height="${rh*.6}" rx="3" fill="#c9cfdb"/><rect x="96" y="${y+rh*.2}" width="${ws}" height="${rh*.6}" rx="3" fill="#0279b0"/>${q>.9?`<text x="${96+ws+4}" y="${y+rh/2+4}" style="font-size:10.5px;font-weight:700;fill:#fff">${Math.round(si/n*100)} %</text>`:''}</g>`;});return s;}];
""" + C.PLAY + r"""
/* ---- Última fila: brechas ---- */
const B1=$('crcd-b1'),B2=$('crcd-b2'),B3=$('crcd-b3');
anim(B1,p=>{if(!B1.clientWidth)return;B1.querySelector('svg').innerHTML=hb(B1.querySelector('svg'),[['Participan',71,'#8a93a6','71 municipios participan en actividades de CTeI','71'],['Gestión o inversión',92,'#f39a4c','92 municipios reportan gestión o inversión de recursos para CTeI','92'],['Formulan',12,'#d8572a','12 municipios formulan proyectos','12'],['Ejecutan',12,'#9e1f1a','12 municipios ejecutan proyectos','12']],100,p,{lw:110,top:16})+ttl('Municipios, de 1.103 respuestas');},1200);
anim(B2,p=>{if(!B2.clientWidth)return;const W=B2.clientWidth,H=B2.clientHeight,G=[['Hombres',173,'#0279b0'],['Mujeres',73,'#d8572a'],['Sin clasificar',6,'#c9cfdb']],y=34,h=26,q=ease(p);let x=0,s=ttl('Investigadores por género');
  G.forEach(([l,v,c])=>{const w=W*v/252*q;s+=`<g data-t="${l}: ${v} de 252 (${Math.round(v/252*100)} %)"><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${c}"/>${q>.9&&v>20?`<text x="${x+6}" y="${y+17}" style="fill:#fff;font-weight:700">${Math.round(v/252*100)} %</text>`:''}</g>`;x+=w;});
  B2.querySelector('svg').innerHTML=s+`<text x="0" y="${y+h+18}" style="font-size:10.5px"><tspan style="fill:#0279b0;font-weight:700">■ hombres 173</tspan>  <tspan style="fill:#d8572a;font-weight:700">■ mujeres 73</tspan></text>`;},1200);
anim(B3,p=>{if(!B3.clientWidth)return;const W=B3.clientWidth,y=34,h=26,q=ease(p),w=W*q,wc=W*126/212*q;
  B3.querySelector('svg').innerHTML=ttl('Solicitudes de patente en SIPI')+`<g data-t="126 de 212 solicitudes con titular colombiano"><rect x="0" y="${y}" width="${w}" height="${h}" fill="#c9cfdb"/><rect x="0" y="${y}" width="${wc}" height="${h}" fill="#0279b0"/>${q>.9?`<text x="6" y="${y+17}" style="fill:#fff;font-weight:700">126 colombianas</text><text x="${W-6}" y="${y+17}" text-anchor="end" style="font-weight:700">212</text>`:''}</g>`;},1200);
""" + TOUR


def main(out):
    html = f"""<details class="myst-dropdown"><summary><span class="myst-dropdown-header-title">Resumen visual interactivo</span><span class="myst-dropdown-header-icon" aria-hidden="true">›</span></summary>
<div id="crcd">
{C.CSS.replace('Dashboard CRC001: fragmento autocontenido para incrustar en el cuaderno MyST.', 'Resumen visual del estado de la CTeI en GRD. Plantilla: index.qmd reemplaza /*__DATOS__*/null en cada render.')}{CSS_EXTRA}</style>
<div class="tip" role="status"></div>
<div class="hd">
  <span class="bd">Estado de la CTeI en GRD · Resumen visual</span>
  <h4>Colombia tiene capacidades consolidadas en GRD, pero su conocimiento se concentra en el diagnóstico del riesgo y llega poco a los territorios</h4>
  <div class="kp"></div>
</div>
<div class="gr">
  <svg class="ov" aria-hidden="true"></svg>
  <div class="tl" data-i="m"><div class="lb">Las cuatro dimensiones de la evaluación</div><div class="sg" role="group" aria-label="Dimensión" id="crcd-dmb"></div><div class="dm" id="crcd-dm"></div></div>
  <div class="tl fl" data-i="f"><div class="lb">De dónde salen las cifras</div><div class="tx">Cinco fuentes; las cifras de producción y ciencia abierta se recalculan en cada render.</div><div class="fg" id="crcd-flow"><svg></svg></div></div>
</div>
<div class="ft"><span class="wr2">Ideas centrales del documento. Pasa el cursor por los gráficos para ver los detalles.</span>
  <span><button class="ctl" id="crcd-tour" aria-pressed="true">Pausar recorrido</button></span></div>
<script>
(()=>{{
const R=[...document.querySelectorAll('[id=crcd]')].find(d=>!d.dataset.ok);if(!R)return;R.dataset.ok=1;const $=id=>R.querySelector('#'+id);
const D=/*__DATOS__*/null;if(!D)return;
{C.HEAD}{C.UTIL_JS}{BODY}
</script>
</div>
</details>
"""
    Path(out).write_text(html, encoding='utf-8'); print(out, round(len(html.encode()) / 1024, 1), 'KB')

if __name__ == '__main__':
    main(sys.argv[2])
