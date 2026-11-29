import html, re, sys, unicodedata, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from datos import CLAVES, REGLAS, SECCIONES
e = html.escape
def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')
def base(s): return re.sub(r'[^a-z ]', '', norm(s).replace('…', '')).strip()

TOTAL = sum(len(s[4]) for s in SECCIONES)
CSS = r"""
:root{
 /* Mismos tokens que pabloagusto.vercel.app: un solo tema claro, celeste y azul marino */
 --blue-700:#0369A1;--blue-900:#0C4A6E;--sky-200:#BAE6FD;--sky-100:#E0F2FE;--sky-50:#F0F9FF;--slate-600:#475569;--white:#FFFFFF;--green-700:#15803D;--green-50:#F0FDF4;
 --sp-1:4px;--sp-2:8px;--sp-3:12px;--sp-4:16px;--sp-6:24px;--sp-8:40px;--sp-12:72px;--r:10px;
 --color-primary:var(--blue-700);--color-fg:var(--blue-900);--color-bg:var(--sky-50);--color-soft:var(--slate-600);
 --color-border:var(--sky-200);--color-surface:var(--white);--color-tint:var(--sky-100);--color-ok:var(--green-700);--color-ok-bg:var(--green-50);
 --font:system-ui,"Segoe UI",Roboto,sans-serif;--mono:ui-monospace,Consolas,monospace;
 color-scheme:light
}
*{box-sizing:border-box}
[hidden]{display:none!important}
body{margin:0;font:17px/1.6 var(--font);color:var(--color-fg);background:var(--color-bg)}
a{color:var(--color-primary)}
:focus-visible{outline:2px solid var(--color-primary);outline-offset:2px;border-radius:4px}
main{max-width:860px;margin:auto;padding-block:var(--sp-8) var(--sp-12);padding-left:max(var(--sp-6),env(safe-area-inset-left,0px));padding-right:max(var(--sp-6),env(safe-area-inset-right,0px))}
.volver{display:inline-block;font-size:14px;color:var(--color-soft);text-decoration:none;margin-bottom:var(--sp-8)}
.volver:hover{color:var(--color-primary)}
.ceja{font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--color-primary);margin:0 0 var(--sp-2)}
h1{font-size:clamp(38px,7.5vw,60px);line-height:1.05;margin:0 0 var(--sp-3);letter-spacing:-.02em;text-wrap:balance}
.lead{font-size:clamp(19px,3vw,23px);max-width:34em;margin:0 0 var(--sp-4)}
.cifras{display:flex;flex-wrap:wrap;gap:var(--sp-2) var(--sp-6);font:14px/1.4 var(--mono);color:var(--color-soft);margin:0 0 var(--sp-8);padding:0;list-style:none}
.cifras b{color:var(--color-fg);font-variant-numeric:tabular-nums}
/* barra de estudio */
.barra{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--color-bg);border-bottom:1px solid var(--color-border);padding-block:var(--sp-3);margin-bottom:var(--sp-8);display:grid;gap:var(--sp-3)}
.fila{display:flex;flex-wrap:wrap;gap:var(--sp-2);align-items:center}
.buscar{flex:1 1 240px;min-width:0;font:inherit;font-size:16px;color:var(--color-fg);background:var(--color-surface);border:1px solid var(--color-border);border-radius:var(--r);padding:10px 14px}
.buscar::placeholder{color:var(--color-soft)}
.btn{font:600 15px/1 var(--font);color:var(--color-primary);background:var(--color-surface);border:1px solid var(--color-border);border-radius:var(--r);padding:12px 16px;cursor:pointer}
.btn[aria-pressed="true"]{background:var(--color-primary);border-color:var(--color-primary);color:var(--white)}
.indice{display:flex;gap:var(--sp-2);overflow-x:auto;scrollbar-width:none;margin:0;padding:0;list-style:none}
.indice a{display:block;white-space:nowrap;font-size:14px;text-decoration:none;color:var(--color-fg);padding:6px 12px;border-radius:999px;background:var(--color-tint)}
.indice a:hover{background:var(--color-border)}
.estado{font-size:14px;color:var(--color-soft);margin:0}
/* secciones */
section{margin-bottom:var(--sp-12);scroll-margin-top:150px}
h2{font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--color-primary);margin:0 0 var(--sp-2)}
h3{font-size:clamp(26px,4.5vw,34px);line-height:1.15;letter-spacing:-.01em;margin:0 0 var(--sp-2);text-wrap:balance}
.intro{color:var(--color-soft);max-width:40em;margin:0 0 var(--sp-6)}
.claves{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:var(--sp-3);margin:0 0 var(--sp-6);padding:0;list-style:none}
.clave{background:var(--color-surface);border:1px solid var(--color-border);border-radius:var(--r);padding:var(--sp-4);display:grid;gap:var(--sp-1);align-content:start}
.clave b{font-size:19px;color:var(--color-primary)}
.clave span{font-size:15px}
.clave code{font:13px/1.5 var(--mono);color:var(--color-soft)}
.reglas{margin:0;padding:0;list-style:none;display:grid;gap:var(--sp-3)}
.reglas li{padding-left:var(--sp-4);border-left:2px solid var(--color-border)}
.reglas b{display:block}
/* frases */
.frases{list-style:none;margin:0;padding:0;background:var(--color-surface);border:1px solid var(--color-border);border-radius:var(--r);overflow:hidden}
.frase{display:grid;grid-template-columns:3.2em minmax(0,1fr);gap:var(--sp-3);padding:var(--sp-4) var(--sp-6) var(--sp-4) var(--sp-4);border-top:1px solid var(--color-border)}
.frase:first-child{border-top:0}
.n{font:600 14px/1.9 var(--mono);color:var(--color-primary);font-variant-numeric:tabular-nums;text-align:right}
.cuerpo{display:grid;gap:2px;min-width:0}
.au{font-size:19px;font-weight:600;line-height:1.4;margin:0}
.es{margin:0}
.orig{margin:var(--sp-1) 0 0;font-size:14px;color:var(--color-soft)}
.orig s{text-decoration-color:var(--color-border)}
.igual{display:inline-block;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--color-ok);background:var(--color-ok-bg);border-radius:999px;padding:2px 10px}
.nota{margin:var(--sp-1) 0 0;font-size:14px}
.nota b{color:var(--color-primary)}
/* modo estudio: se ve solo la frase australiana; tocar la fila revela el resto */
.estudio .frase{cursor:pointer}
.estudio .frase:not(.vista) :is(.es,.orig,.nota){filter:blur(7px);user-select:none}
.estudio .frase:hover{background:var(--color-bg)}
.vacio{background:var(--color-surface);border:1px dashed var(--color-border);border-radius:var(--r);padding:var(--sp-6);color:var(--color-soft)}
footer{border-top:1px solid var(--color-border);padding-top:var(--sp-6);font-size:14px;color:var(--color-soft)}
footer p{margin:0 0 var(--sp-2);max-width:44em}
@media (max-width:560px){
 body{font-size:16px}
 .frase{grid-template-columns:2.2em minmax(0,1fr);padding:var(--sp-4) var(--sp-4) var(--sp-4) var(--sp-2)}
 .au{font-size:18px}
 section{scroll-margin-top:190px}
}
@media (prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}.estudio .frase :is(.es,.orig,.nota){transition:filter .2s}}
"""
JS = r"""
(function(){
  function norm(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')}
  var cuerpo=document.querySelector('.guia'),buscar=document.getElementById('buscar'),btn=document.getElementById('estudio'),estado=document.getElementById('estado'),vacio=document.getElementById('vacio');
  var filas=[].slice.call(document.querySelectorAll('.frase')),secciones=[].slice.call(document.querySelectorAll('section[data-frases]'));
  var total=filas.length;filas.forEach(function(f){f.dataset.q=norm(f.textContent)});
  function filtrar(){
    var q=norm(buscar.value.trim()),n=0;
    filas.forEach(function(f){var ok=!q||f.dataset.q.indexOf(q)>-1;f.hidden=!ok;if(ok)n++});
    secciones.forEach(function(s){s.hidden=!s.querySelector('.frase:not([hidden])')});
    var claves=document.getElementById('claves');if(claves)claves.hidden=!!q;
    vacio.hidden=n>0;
    estado.textContent=q?(n+' de '+total+' frases'):(total+' frases');
  }
  buscar.addEventListener('input',filtrar);
  btn.addEventListener('click',function(){
    var on=btn.getAttribute('aria-pressed')!=='true';
    btn.setAttribute('aria-pressed',on);
    cuerpo.classList.toggle('estudio',on);
    filas.forEach(function(f){f.classList.remove('vista');if(on)f.tabIndex=0;else f.removeAttribute('tabindex')});
  });
  function revelar(f){if(cuerpo.classList.contains('estudio'))f.classList.toggle('vista')}
  filas.forEach(function(f){
    f.addEventListener('click',function(){revelar(f)});
    f.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();revelar(f)}});
  });
  filtrar();
})();
"""
def cuerpo_html(volver_href):
    o = []
    o.append(f'<main class="guia">')
    o.append(f'<a class="volver" href="{volver_href}">← Pablo Agusto</a>')
    o.append('<p class="ceja">Guía de estudio · en-AU</p>')
    o.append('<h1>Inglés australiano para el trabajo</h1>')
    o.append(f'<p class="lead">Las {TOTAL} frases de oficina del carrusel de @dcfluency, dichas como las diría un australiano, con su significado en español.</p>')
    o.append(f'<ul class="cifras"><li><b>{TOTAL}</b> frases</li><li><b>{len(SECCIONES)}</b> contextos</li><li><b>{len(CLAVES)}</b> palabras clave</li></ul>')
    o.append('<div class="barra"><div class="fila">'
                          '<input id="buscar" class="buscar" type="search" placeholder="Buscar en inglés o en español" autocomplete="off" aria-label="Buscar frases">'
             '<button id="estudio" class="btn" type="button" aria-pressed="false">Modo estudio</button></div>'
             '<ul class="indice"><li><a href="#claves">Claves</a></li>' +
             ''.join(f'<li><a href="#{s[0]}">{e(s[1].split(" y ")[0])}</a></li>' for s in SECCIONES) +
             '</ul><p id="estado" class="estado" aria-live="polite"></p></div>')
    # claves
    o.append('<section id="claves"><h2>Antes de empezar</h2><h3>Claves del inglés australiano</h3>'
             '<p class="intro">Estas palabras aparecen en toda la guía. Si las entendés, entendés la mitad de una reunión en Canberra.</p><ul class="claves">')
    for t, m, ej in CLAVES:
        o.append(f'<li class="clave"><b lang="en-AU">{e(t)}</b><span>{e(m)}</span><code lang="en-AU">{e(ej)}</code></li>')
    o.append('</ul><ul class="reglas">')
    for t, d in REGLAS:
        o.append(f'<li><b>{e(t)}</b>{e(d)}</li>')
    o.append('</ul></section>')
    for i, (sid, titulo, en, intro, frases) in enumerate(SECCIONES, 1):
        rango = f'1–{len(frases)}'
        o.append(f'<section id="{sid}" data-frases><h2>Contexto {i:02d} · {e(en)}</h2><h3>{e(titulo)}</h3><p class="intro">{e(intro)}</p><ol class="frases">')
        for n, (orig, au, es, nota) in enumerate(frases, 1):
            q = norm(' '.join([orig, au, es, nota or '']))
            igual = base(orig) == base(au)
            o.append(f'<li class="frase"><span class="n">{n:02d}</span><div class="cuerpo">'
                     f'<p class="au" lang="en-AU">{e(au)}</p><p class="es">{e(es)}</p>')
            if igual:
                o.append('<p class="orig"><span class="igual">Igual en Australia</span></p>')
            else:
                o.append(f'<p class="orig">En el post: <span lang="en">{e(orig)}</span></p>')
            if nota:
                o.append(f'<p class="nota"><b>Ojo:</b> {e(nota)}</p>')
            o.append('</div></li>')
        o.append('</ol></section>')
    o.append('<p id="vacio" class="vacio" hidden>No hay frases con esa búsqueda. Probá con una palabra en inglés o en español.</p>')
    o.append('<footer><p>Fuente: el carrusel «250 frases profesionales» de @dcfluency en Instagram. Esta guía adapta las 225 frases de las capturas; faltan Liderazgo 26–50.</p>'
             '<p>Modo estudio: se ve solo la frase australiana. Tocá una fila para ver el significado.</p></footer>')
    o.append('</main>')
    return '\n'.join(o)

TITLE = 'Inglés australiano para el trabajo'
DESC = f'{TOTAL} frases de oficina en inglés australiano, con el original y su significado en español.'
out = sys.argv[1]
os.makedirs(os.path.join(out, 'ingles'), exist_ok=True)
SOLO_WEB = len(sys.argv) > 2 and sys.argv[2] == '--solo-web'
web = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex">
<title>{TITLE} · Pablo Agusto</title>
<meta name="description" content="{e(DESC)}">
<style>{CSS}</style>
</head>
<body>
{cuerpo_html('https://pabloagusto.vercel.app/')}
<script>{JS}</script>
</body>
</html>
'''
open(os.path.join(out, 'ingles', 'index.html'), 'w').write(web)
art = f'''<title>Inglés australiano en el trabajo</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>{CSS}</style>
{cuerpo_html('https://pabloagusto.vercel.app/')}
<script>{JS}</script>
'''
if not SOLO_WEB:
    open(os.path.join(out, 'guia-ingles-australiano.html'), 'w').write(art)
print('ok', TOTAL)
