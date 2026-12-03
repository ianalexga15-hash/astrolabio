"""Dibuja la portada y las gráficas SVG del README en assets/readme/.

Solo lee models/, config/ y assets/readme/datos.json: no usa la red, la base del bot ni claves.

    .venv\\Scripts\\python scripts\\graficas_readme.py
"""
import csv
import json
import math
import sys
from datetime import date
from html import escape
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

from bot.features import add_indicators
from bot.maquina_tiempo import HORIZONTE, REPLAYS, SEMILLA, VENTANA, repasar
from bot.risk import Limites

SALIDA = RAIZ / 'assets/readme'
BTC, CARTERA = RAIZ / 'models/t4-2026-11-12', RAIZ / 'models/dev-cartera-2025-09-17-40'
DATOS = json.loads((SALIDA / 'datos.json').read_text(encoding='utf-8'))
UNIVERSO = json.loads((RAIZ / 'config/universo.json').read_text(encoding='utf-8'))['simbolos']

FONDO, BORDE, REJA = '#0a101a', '#22324a', '#1b2839'
LUZ, CENIZA, TENUE = '#eef4f8', '#b4c2d0', '#8395a9'
ORO, CIAN, PIZARRA = '#e5be72', '#5fc9dc', '#7d90a6'
MESES = 'ene feb mar abr may jun jul ago sep oct nov dic'.split()


def texto(x, y, s, color=LUZ, tam=16, ancla='start', peso=400, extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" font-size="{tam}" text-anchor="{ancla}" font-weight="{peso}"{extra}>{escape(s)}</text>'


def linea(x1, y1, x2, y2, color=REJA, ancho=1, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{ancho}"{extra}/>'


def punto(x, y, r, color, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"{extra}/>'


def caja(x, y, w, h, color, r=4, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w, 0):.1f}" height="{max(h, 0):.1f}" rx="{r}" fill="{color}"{extra}/>'


def svg(nombre, ancho, alto, titulo, descripcion, cuerpo, estilo='', defs='', fondo=True):
    marco = f'<rect x="1" y="1" width="{ancho - 2}" height="{alto - 2}" rx="14" fill="{FONDO}" stroke="{BORDE}" stroke-width="1.5"/>' if fondo else ''
    (SALIDA / f'{nombre}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" width="{ancho}" height="{alto}" role="img" aria-labelledby="t d">\n'
        f'<title id="t">{escape(titulo)}</title><desc id="d">{escape(descripcion)}</desc>\n'
        '<style>text{font-family:"Segoe UI",-apple-system,BlinkMacSystemFont,Roboto,"Helvetica Neue",Arial,sans-serif;font-variant-numeric:tabular-nums}'
        f'{estilo}</style>{defs}\n{marco}\n' + '\n'.join(cuerpo) + '\n</svg>\n', encoding='utf-8', newline='\n')
    print(f'{nombre}.svg')


def encabezado(titulo, subtitulo, x=32):
    return [texto(x, 42, titulo, LUZ, 22, peso=600), texto(x, 68, subtitulo, CENIZA, 15)]


def pct(v, decimales=2):
    return f'{v:+.{decimales}f} %'.replace('-', '−')


def filas(ruta):
    with open(ruta, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


# Portada
def portada():
    rng = np.random.default_rng(40)
    cx, cy, radio, desfase = 928, 240, 150, -45
    defs = (f'<defs><radialGradient id="cielo" cx="78%" cy="45%" r="75%"><stop stop-color="#17263b"/><stop offset=".45" stop-color="#0a121e"/><stop offset="1" stop-color="#03060b"/></radialGradient>'
            '<radialGradient id="disco" cx="38%" cy="28%" r="85%"><stop stop-color="#23354c"/><stop offset=".5" stop-color="#101a29"/><stop offset="1" stop-color="#04080e"/></radialGradient>'
            '<linearGradient id="oro" x1=".15" y1="0" x2=".85" y2="1"><stop stop-color="#fff1ca"/><stop offset=".3" stop-color="#e5be72"/><stop offset=".55" stop-color="#b58336"/><stop offset=".78" stop-color="#f4d795"/><stop offset="1" stop-color="#bc8b42"/></linearGradient>'
            '<linearGradient id="orbita" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#a9e7ef"/><stop offset="1" stop-color="#4b819c"/></linearGradient></defs>')
    estilo = (f'.barrido{{transform-origin:{cx}px {cy}px;animation:giro 16s linear infinite}}@keyframes giro{{to{{transform:rotate(360deg)}}}}'
              '.titila{animation:titila 5s ease-in-out infinite}@keyframes titila{50%{opacity:.15}}'
              '@media (prefers-reduced-motion:reduce){.barrido,.titila{animation:none}}')
    c = [f'<rect width="1200" height="480" rx="18" fill="url(#cielo)"/>']
    for i in range(90):
        x, y = rng.uniform(10, 1190), rng.uniform(10, 470)
        if math.hypot(x - cx, y - cy) > 232:
            c.append(punto(x, y, round(float(rng.uniform(.5, 1.5)), 2), '#dff3ff', f' opacity="{rng.uniform(.18, .6):.2f}"' + (f' class="titila" style="animation-delay:-{rng.uniform(0, 5):.1f}s"' if i % 4 == 0 else '')))
    c += [texto(64, 186, 'Astrolabio', '#f4f7fa', 104, peso=600, extra=' letter-spacing="-3"').replace('</text>', f'<tspan fill="{CIAN}">.</tspan></text>'),
          texto(68, 242, 'Una mirada al mercado. Cada decisión, en su lugar.', '#ffffff', 25),
          texto(68, 294, 'Agente de trading autónomo para MEXC. Vigila 40 activos', CENIZA, 20), texto(68, 323, 'cada segundo, decide una vez al día con sus propios', CENIZA, 20),
          texto(68, 352, 'modelos y opera en dos carteras: Paper y Real.', CENIZA, 20),
          punto(75, 403, 7, ORO), texto(92, 410, 'Ridge pronostica Bitcoin', LUZ, 19), punto(338, 403, 7, CIAN), texto(355, 410, 'LSTM, los otros 39', LUZ, 19)]
    c += [punto(cx, cy, radio + 6, '#05090e'), f'<circle cx="{cx}" cy="{cy}" r="{radio}" fill="url(#disco)" stroke="url(#oro)" stroke-width="6"/>',
          f'<circle cx="{cx}" cy="{cy}" r="{radio - 15}" fill="none" stroke="#dec18a" stroke-opacity=".4" stroke-width="1.5"/>']
    sector = []
    for i in range(14):  # estela del reflejo: un giro continuo que recorre las 40 marcas
        a, b = math.radians(-90 - 3.2 * i), math.radians(-90 - 3.2 * (i + 1))
        r = radio - 15
        sector.append(f'<path d="M{cx} {cy}L{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}A{r} {r} 0 0 0 {cx + r * math.cos(b):.1f} {cy + r * math.sin(b):.1f}Z" fill="{CIAN}" opacity="{.2 * (1 - i / 14):.3f}"/>')
    c.append('<g class="barrido">' + ''.join(sector) + linea(cx, cy, cx, cy - radio + 15, '#a9e7ef', 2) + '</g>')
    c += [f'<circle cx="{cx}" cy="{cy - 13}" r="83" fill="none" stroke="url(#orbita)" stroke-width="3.5"/>',
          f'<ellipse cx="{cx}" cy="{cy + 18}" rx="55" ry="76" transform="rotate(36 {cx} {cy + 18})" fill="none" stroke="#78bac9" stroke-opacity=".5" stroke-width="2.5"/>']
    for i, s in enumerate(UNIVERSO):  # el limbo del astrolabio está graduado con los 40 activos reales
        grados = desfase + i * 360 / len(UNIVERSO)
        a = math.radians(grados)
        btc = s == 'BTCUSDT'
        color = ORO if btc else CIAN
        c.append(linea(cx + (radio + 8) * math.cos(a), cy + (radio + 8) * math.sin(a), cx + (radio + (20 if btc else 15)) * math.cos(a), cy + (radio + (20 if btc else 15)) * math.sin(a), color, 3 if btc else 2))
        nombre = {'GOLD(XAUT)USDT': 'ORO', 'SPYONUSDT': 'SPY', 'QQQONUSDT': 'QQQ', 'AAPLXUSDT': 'AAPL', 'METAXUSDT': 'META', 'MSFTONUSDT': 'MSFT'}.get(s, s.removesuffix('USDT'))
        izquierda = math.cos(a) < 0
        x, y = cx + (radio + 24) * math.cos(a), cy + (radio + 24) * math.sin(a)
        c.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({grados + (180 if izquierda else 0):.1f})">' + texto(0, 4.5, nombre, ORO if btc else '#c3d3e0', 15 if btc else 12.5, 'end' if izquierda else 'start', 700 if btc else 500) + '</g>')
    aguja = math.radians(desfase)
    ux, uy, nx, ny = math.cos(aguja), math.sin(aguja), -math.sin(aguja), math.cos(aguja)
    p = lambda largo, lado: f'{cx + ux * largo + nx * lado:.1f} {cy + uy * largo + ny * lado:.1f}'
    c += [f'<path d="M{p(98, 0)}L{p(0, 15)}L{p(-66, 0)}L{p(0, -15)}Z" fill="#03070d" stroke="#04070d" stroke-width="9" stroke-linejoin="round"/>',
          f'<path d="M{p(98, 0)}L{p(0, -15)}L{p(0, 15)}Z" fill="url(#oro)"/><path d="M{p(-66, 0)}L{p(0, -15)}L{p(0, 15)}Z" fill="#8c692f"/><path d="M{p(98, 0)}L{p(0, 0)}L{p(0, 15)}Z" fill="#ffe9b3"/>',
          f'<circle cx="{cx}" cy="{cy}" r="15" fill="url(#oro)" stroke="#0b1420" stroke-width="4"/>', punto(cx, cy, 5, '#101b29')]
    ex, ey = cx + 113 * ux, cy + 113 * uy
    c.append(f'<path d="M{ex:.1f} {ey - 17:.1f}l4.5 12.5 12.5 4.5-12.5 4.5-4.5 12.5-4.5-12.5-12.5-4.5 12.5-4.5Z" fill="#e9faff" class="titila"/>')
    svg('portada', 1200, 480, 'Astrolabio, agente de trading autónomo para MEXC', 'Un astrolabio dorado con su limbo graduado con los 40 activos: Bitcoin en dorado, que pronostica Ridge, y los otros 39 en cian, que pronostica la LSTM.',
        c, estilo, defs, fondo=False)


# Patrimonio de Paper frente a la canasta
def patrimonio():
    d, x0, x1, y0, y1, arriba, abajo = DATOS['patrimonio'], 70, 800, 100, 360, 102, 80
    fx = lambda i: x0 + (x1 - x0) * i / (len(d) - 1)
    fy = lambda v: y0 + (y1 - y0) * (arriba - v) / (arriba - abajo)
    trazo = lambda k: 'M' + 'L'.join(f'{fx(i):.1f} {fy(p[k]):.1f}' for i, p in enumerate(d))
    c = encabezado('El mercado cayó; el capital, casi nada', 'Patrimonio de Paper frente a comprar y mantener sus mismos 40 activos, base 100 (observado)')
    for v in (80, 85, 90, 95, 100):
        c += [linea(x0, fy(v), x1, fy(v)), texto(x0 - 12, fy(v) + 5, str(v), TENUE, 14, 'end')]
    for i, p in enumerate(d):
        f = date.fromisoformat(p['fecha'])
        if i % 7 == 0:
            c.append(texto(fx(i), y1 + 28, f'{f.day} {MESES[f.month - 1]}', TENUE, 14, 'middle'))
    area = trazo('astrolabio') + 'L' + 'L'.join(f'{fx(i):.1f} {fy(p["canasta"]):.1f}' for i, p in reversed(list(enumerate(d)))) + 'Z'
    c += [f'<path d="{area}" fill="{ORO}" opacity=".07"/>', f'<path d="{trazo("canasta")}" fill="none" stroke="{PIZARRA}" stroke-width="2.5" stroke-linejoin="round"/>',
          f'<path d="{trazo("astrolabio")}" fill="none" stroke="{ORO}" stroke-width="3" stroke-linejoin="round"/>']
    i26 = next(i for i, p in enumerate(d) if p['fecha'] == '2026-11-26')
    for k, color in (('astrolabio', ORO), ('canasta', PIZARRA)):
        c += [punto(fx(len(d) - 1), fy(d[-1][k]), 5, color, f' stroke="{FONDO}" stroke-width="2"'), punto(fx(i26), fy(d[i26][k]), 4, color, f' stroke="{FONDO}" stroke-width="2"')]
    c += [linea(fx(i26), y0, fx(i26), y1, BORDE, 1.5, ' stroke-dasharray="4 5"'), texto(fx(i26) - 8, y1 - 10, '26 nov', CENIZA, 14, 'end'),
          texto(fx(i26) - 8, fy(d[i26]['canasta']) - 12, f"{d[i26]['canasta']:.1f}", CENIZA, 14, 'end'),
          texto(x1 + 16, fy(d[-1]['astrolabio']) + 1, 'Astrolabio', LUZ, 17, peso=600), texto(x1 + 16, fy(d[-1]['astrolabio']) + 22, f"{d[-1]['astrolabio']:.1f}", LUZ, 17),
          texto(x1 + 16, fy(d[-1]['canasta']) - 2, 'Canasta', LUZ, 17, peso=600), texto(x1 + 16, fy(d[-1]['canasta']) + 19, f"{d[-1]['canasta']:.1f}", LUZ, 17)]
    svg('patrimonio', 960, 410, 'Patrimonio de Paper frente a la canasta de sus 40 activos', f"Del 4 de noviembre al 2 de diciembre de 2026 Astrolabio pasa de 100 a {d[-1]['astrolabio']:.1f} y la canasta de 100 a {d[-1]['canasta']:.1f}.", c)


# Error de cada candidato frente al pronóstico cero
def candidatos(ruta, etiquetas):
    vistos, grupos, cero = set(), {}, None
    for f in filas(ruta):
        r = float(f['RMSE_VA'])
        if f['modelo'] == 'cero':
            cero = r
            continue
        familia = 'Lineal y Ridge' if f['modelo'] in ('lineal', 'ridge') else 'MLP' if f['modelo'].startswith('mlp') else 'LSTM'
        clave = (familia, f['variables'], round(r, 10))
        if clave not in vistos:  # la corrida «mejor» repite la de su misma semilla
            vistos.add(clave)
            grupos.setdefault((familia, f['variables']), []).append((r, f))
    return cero, {etiquetas[k]: v for k, v in grupos.items()}


def errores():
    x0, x1, lo, hi = 250, 800, -1.2, 2.4
    fx = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    c = encabezado('Por qué Ridge en Bitcoin y LSTM en los otros 39', 'RMSE de validación de cada candidato frente al pronóstico cero: a la izquierda de la línea, menos error (simulado)')
    y = 112
    ensamble = json.loads((CARTERA / 'contrato.json').read_text(encoding='utf-8'))['seleccion']
    paneles = [('Bitcoin: 413 días de validación', BTC, {('Lineal y Ridge', 'rezagos'): 'Lineal y Ridge, rezagos', ('Lineal y Ridge', 'rezagos_indicadores'): 'Lineal y Ridge, indicadores', ('MLP', 'rezagos'): 'MLP, rezagos',
                ('MLP', 'rezagos_indicadores'): 'MLP, indicadores', ('LSTM', 'rezagos'): 'LSTM, rezagos', ('LSTM', 'rezagos_indicadores'): 'LSTM, indicadores'}, 'Ridge'),
               ('Cartera: 16,440 ejemplos de validación', CARTERA, {('Lineal y Ridge', 'rezagos_indicadores'): 'Lineal y Ridge', ('MLP', 'rezagos_indicadores'): 'MLP', ('LSTM', 'rezagos_indicadores'): 'LSTM'}, 'LSTM')]
    for titulo, ruta, etiquetas, gana in paneles:
        cero, grupos = candidatos(ruta / 'experimentos.csv', etiquetas)
        grupos = {e: grupos[e] for e in etiquetas.values()}
        alto = 38 * len(grupos)
        c += [texto(32, y, titulo, LUZ, 17, peso=600), texto(928, y, 'mejor de la fila', TENUE, 14, 'end')]
        arriba = y + 14
        for v in (-1, 1, 2):
            c.append(linea(fx(v), arriba, fx(v), arriba + alto))
        c.append(linea(fx(0), arriba - 4, fx(0), arriba + alto + 4, CENIZA, 1.5))
        ganador = None
        for n, (etiqueta, lista) in enumerate(grupos.items()):
            yy = arriba + 19 + 38 * n
            valores = [((r / cero - 1) * 100, f) for r, f in lista]
            if gana == 'LSTM' and etiqueta == 'LSTM':
                valores.append(((ensamble['metricas_va']['RMSE'] / cero - 1) * 100, None))
            c.append(texto(32, yy + 5, etiqueta, CENIZA, 15))
            for v, f in valores:
                es = f is None or (gana == 'Ridge' and f['modelo'] == 'ridge' and '1000' in f['configuracion'] and f['variables'] == 'rezagos')
                if es:
                    ganador = (v, yy)
                else:
                    c.append(punto(fx(v), yy, 6, CIAN if v < 0 else PIZARRA, f' stroke="{FONDO}" stroke-width="1.5" opacity=".92"'))
            c.append(texto(928, yy + 5, pct(min(v for v, _ in valores)), LUZ if min(v for v, _ in valores) < 0 else TENUE, 15, 'end'))
        c.append(punto(fx(ganador[0]), ganador[1], 9, ORO, f' stroke="{FONDO}" stroke-width="2"'))
        rotulo = f'Ridge α = 1000: {pct(ganador[0])}' if gana == 'Ridge' else f'Ensamble de 3 LSTM: {pct(ganador[0])}'
        c.append(texto(fx(.12) if gana == 'Ridge' else fx(.2), ganador[1] + 5, rotulo, ORO, 15, 'start', 600))
        y = arriba + alto + 44
    c += [texto(fx(v), y - 18, t, TENUE, 14, 'middle') for v, t in ((-1, '−1 %'), (0, 'pronóstico cero'), (1, '+1 %'), (2, '+2 %'))]
    c += [punto(38, y + 22, 9, ORO), texto(54, y + 27, 'elegido y en operación', CENIZA, 15), punto(254, y + 22, 6, CIAN), texto(268, y + 27, 'menos error que el pronóstico cero', CENIZA, 15),
          punto(556, y + 22, 6, PIZARRA), texto(570, y + 27, 'más error', CENIZA, 15)]
    svg('errores', 960, y + 54, 'Error de validación de cada candidato frente al pronóstico cero', 'En Bitcoin el menor error es el de Ridge con alfa 1000, 0.88 por ciento menos que el pronóstico cero; en la cartera solo la LSTM queda por debajo, 0.12 por ciento menos.', c)


# Los dos modelos por dentro
def dos_modelos():
    w = np.load(BTC / 'modelo.npz')['m0_c0_w'].ravel()
    c = encabezado('Los dos modelos por dentro', 'Izquierda, los 20 pesos reales de Ridge; derecha, las tres LSTM que se promedian')
    c += [linea(478, 96, 478, 528, BORDE, 1.5), texto(32, 112, 'Bitcoin: Ridge', ORO, 19, peso=600), texto(32, 136, '20 entradas, una neurona lineal, 21 parámetros', CENIZA, 15)]
    nx, ny = 300, 330
    for i, v in enumerate(w):
        yy = 166 + i * 17.2
        c.append(f'<path d="M104 {yy:.1f}C190 {yy:.1f} 210 {ny} {nx - 34} {ny}" fill="none" stroke="{CIAN if v > 0 else ORO}" stroke-width="{.7 + 125 * abs(v):.2f}" opacity="{.35 + 12 * abs(v):.2f}"/>')
        c.append(punto(100, yy, 5, LUZ))
        if i in (0, 9, 18, 19):
            c.append(texto(88, yy + 5, {0: 'hace 19 d', 9: 'hace 10 d', 18: 'ayer', 19: 'hoy'}[i], TENUE, 13, 'end'))
    c += [f'<circle cx="{nx}" cy="{ny}" r="34" fill="{FONDO}" stroke="{LUZ}" stroke-width="2.5"/>', texto(nx, ny + 10, 'Σ', LUZ, 30, 'middle'),
          linea(nx + 34, ny, 392, ny, LUZ, 2), texto(420, ny + 9, 'ŷ', LUZ, 28, 'middle', 600), texto(420, ny + 40, '> 0.05 %', CENIZA, 15, 'middle'), texto(420, ny + 60, 'da señal', TENUE, 14, 'middle'),
          texto(300, 462, 'cian suma, dorado resta;', TENUE, 14, 'middle'), texto(300, 481, 'el grosor es el tamaño del peso', TENUE, 14, 'middle')]
    c += [texto(506, 112, 'Los otros 39: LSTM con 3 semillas', CIAN, 19, peso=600), texto(506, 136, '20 días × 3 variables, 8 celdas, 3 × 393 = 1,179 parámetros', CENIZA, 15)]
    for f, nombre in enumerate(('rendimiento', 'distancia a SMA 20', 'volatilidad 20 d')):
        yy = 176 + f * 34
        c.append(texto(506, yy - 5, nombre, TENUE, 13))
        c += [caja(506 + k * 11.6, yy, 9.2, 13, CIAN, 2, f' opacity="{.25 + .03 * k:.2f}"') for k in range(20)]
    c += [texto(506, 290, 'hace 19 d', TENUE, 13), texto(736, 290, 'hoy', TENUE, 13, 'end'), f'<path d="M500 250H494V469" fill="none" stroke="{CIAN}" stroke-opacity=".7" stroke-width="1.8"/>']
    for k, semilla in enumerate((11, 22, 33)):
        yy = 322 + k * 62
        c += [linea(494, yy + 23, 506, yy + 23, CIAN, 1.8, ' stroke-opacity=".7"'),
              f'<rect x="506" y="{yy}" width="236" height="46" rx="8" fill="#101b29" stroke="{CIAN}" stroke-opacity=".55" stroke-width="1.5"/>', texto(520, yy + 20, f'LSTM, semilla {semilla}', LUZ, 14)]
        c += [punto(524 + 17 * j, yy + 33, 5, CIAN) for j in range(8)]
        c += [texto(664, yy + 37, '8 celdas', TENUE, 13), f'<path d="M742 {yy + 23}C790 {yy + 23} 790 407 832 407" fill="none" stroke="{LUZ}" stroke-width="1.8"/>', punto(770, yy + 23, 6, LUZ)]
    c += [f'<circle cx="858" cy="407" r="27" fill="{FONDO}" stroke="{LUZ}" stroke-width="2.5"/>', texto(858, 412, 'media', LUZ, 14, 'middle'), texto(858, 462, 'ŷ > 0.4 %', CENIZA, 15, 'middle'), texto(858, 482, 'da señal', TENUE, 14, 'middle')]
    svg('dos_modelos', 960, 545, 'Ridge de Bitcoin y LSTM de la cartera por dentro', 'Ridge: 20 rendimientos entran a una sola neurona lineal. LSTM: 20 días de tres variables entran a tres redes de 8 celdas y se promedian.', c)


def pesos_ridge():
    w = np.load(BTC / 'modelo.npz')['m0_c0_w'].ravel()
    x0, x1, y0, y1, tope = 70, 930, 100, 356, .057
    fy = lambda v: y0 + (y1 - y0) * (tope - v) / (2 * tope)
    ancho = (x1 - x0) / 20
    c = encabezado('Los 20 pesos de Ridge', 'Cuánto mueve cada día al pronóstico de mañana, sobre rendimientos ya escalados (modelo t4-2026-11-12)')
    for v in (-.04, -.02, 0, .02, .04):
        c += [linea(x0, fy(v), x1, fy(v), CENIZA if v == 0 else REJA, 1.2 if v == 0 else 1), texto(x0 - 10, fy(v) + 5, f'{v:+.2f}'.replace('-', '−') if v else '0', TENUE, 13, 'end')]
    for i, v in enumerate(w):
        x = x0 + ancho * i + 6
        c.append(caja(x, min(fy(v), fy(0)), ancho - 12, abs(fy(v) - fy(0)), CIAN if v > 0 else ORO, 3))
        if abs(v) > .024:
            c.append(texto(x + (ancho - 12) / 2, fy(v) + (-8 if v > 0 else 19), f'{v:+.4f}'.replace('-', '−'), LUZ, 13, 'middle'))
        c.append(texto(x + (ancho - 12) / 2, y1 + 24, {0: '−19', 19: 'hoy', 18: 'ayer'}.get(i, f'−{19 - i}'), TENUE, 13, 'middle'))
    c += [texto((x0 + x1) / 2, y1 + 48, 'días antes de hoy', TENUE, 14, 'middle'), punto(800, 37, 6, CIAN), texto(812, 42, 'suma', CENIZA, 14), punto(868, 37, 6, ORO), texto(880, 42, 'resta', CENIZA, 14)]
    svg('pesos_ridge', 960, 424, 'Los 20 pesos del modelo Ridge de Bitcoin', 'El peso mayor es el de hoy, −0.0454: después de un día de alza, el pronóstico baja. Le siguen +0.0321 de hace 3 días y −0.0288 de hace 7 días.', c)


def particion():
    inicio, fin, x0, x1 = date(2018, 7, 1), date(2026, 12, 31), 150, 930
    fx = lambda f: x0 + (x1 - x0) * (date.fromisoformat(f) - inicio).days / (fin - inicio).days
    c = encabezado('Partición por fecha, nunca al azar', 'TR aprende, VA elige y TE se abre una sola vez; después, Paper en vivo')
    for a in range(2019, 2027):
        x = fx(f'{a}-01-01')
        c += [linea(x, 96, x, 306), texto(x, 328, str(a), TENUE, 14, 'middle')]
    filas_ = [('Bitcoin', 108, [('TR', '2019-04-30', '2024-08-07', '1,927 días'), ('VA', '2024-08-08', '2025-09-24', '413'), ('TE', '2025-09-25', '2026-11-12', '414')], 'TE abierta una vez'),
              ('Cartera', 186, [('TR', '2018-08-22', '2024-08-02', '50,076 ejemplos'), ('VA', '2024-08-03', '2025-09-17', '16,440'), ('TE', '2025-09-18', '2026-11-04', '16,520')], 'TE sin abrir')]
    for nombre, y, tramos, nota in filas_:
        c += [texto(32, y + 27, nombre, LUZ, 17, peso=600), texto(32, y + 49, nota, TENUE, 13)]
        for conjunto, a, b, n in tramos:
            color = {'TR': PIZARRA, 'VA': CIAN, 'TE': ORO}[conjunto]
            c += [caja(fx(a), y, fx(b) - fx(a) - 2, 46, color, 4), texto((fx(a) + fx(b)) / 2 - 1, y + 20, conjunto, '#06101a', 15, 'middle', 700), texto((fx(a) + fx(b)) / 2 - 1, y + 38, n, '#06101a', 14, 'middle', 500)]
    c += [texto(32, 287, 'Paper', LUZ, 17, peso=600), caja(fx('2026-11-04'), 268, max(6, fx('2026-12-02') - fx('2026-11-04')), 28, '#39d098', 3), texto(fx('2026-11-04') - 8, 287, 'observado desde el 2026-11-04', CENIZA, 14, 'end')]
    svg('particion', 960, 350, 'Partición de los datos en TR, VA y TE', 'Bitcoin: 1,927 días de entrenamiento, 413 de validación y 414 de prueba. Cartera: 50,076, 16,440 y 16,520 ejemplos.', c)


# Máquina del tiempo: la compra de BTC que se rechazó el 2 de diciembre
def maquina():
    velas = pd.DataFrame(DATOS['btc_velas'])
    velas['volume'] = 1.0
    riesgo = json.loads((RAIZ / 'config/riesgo.json').read_text(encoding='utf-8'))
    comisiones = json.loads((RAIZ / 'config/comisiones.json').read_text(encoding='utf-8'))
    lim = Limites(**{**riesgo, 'simbolo': 'BTCUSDT', 'comision_por_par': tuple(comisiones.items())}).validar()
    atr = float(add_indicators(velas).atr14.iloc[-1]) * float(velas.close.iloc[-1])
    ohlc = velas[['open', 'high', 'low', 'close']].to_numpy(dtype=float)
    r = repasar(ohlc, atr, lim)
    motivo = DATOS['btc_rechazos'][-1]['motivo']
    assert f'{r["r_medio"]:+.2f} R' in motivo, (r, motivo)  # la gráfica repite el rechazo que quedó en la bitácora
    razones, entrada = ohlc[-VENTANA:] / ohlc[-VENTANA - 1:-1, 3:4], ohlc[-1, 3]
    objetivo, stop0 = lim.precio_objetivo(entrada, atr), entrada - lim.stop_atr * atr
    rng, precio, stop = np.random.default_rng(SEMILLA), np.full(REPLAYS, entrada), np.full(REPLAYS, stop0)
    vivas, caminos = np.ones(REPLAYS, dtype=bool), [[entrada] for _ in range(REPLAYS)]
    final = np.zeros(REPLAYS, dtype=int)
    for _ in range(HORIZONTE):
        if not vivas.any():
            break
        o, h, l, cierre = (precio[:, None] * razones[rng.integers(0, VENTANA, REPLAYS)]).T
        al_stop = vivas & (l <= stop)
        al_objetivo = vivas & ~al_stop & (h >= objetivo)
        for i in np.flatnonzero(al_stop):
            caminos[i].append(min(o[i], stop[i]))
        for i in np.flatnonzero(al_objetivo):
            caminos[i].append(max(o[i], objetivo))
        final[al_stop], final[al_objetivo] = 2, 1
        sigue = vivas & ~al_stop & ~al_objetivo
        for i in np.flatnonzero(sigue):
            caminos[i].append(cierre[i])
        stop[sigue] = np.maximum(stop[sigue], cierre[sigue] - lim.trailing_atr * atr)
        precio, vivas = np.where(sigue, cierre, precio), sigue
    assert abs((final == 1).mean() - r['objetivo']) < 1e-9 and abs((final == 2).mean() - r['stop']) < 1e-9
    dias = max(len(k) for k in caminos) - 1
    x0, x1, y0, y1, hi, lo = 96, 700, 100, 400, objetivo * 1.012, entrada * .875
    horizonte = 30
    fx = lambda k: x0 + (x1 - x0) * k / horizonte
    fy = lambda v: y0 + (y1 - y0) * (hi - v) / (hi - lo)
    c = encabezado('Máquina del tiempo: la compra de Bitcoin que no se hizo', '2 de diciembre de 2026: el modelo dio señal, el LLM propuso comprar y 10,000 futuros dijeron que no (simulado)')
    c.append(f'<clipPath id="recorte"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/></clipPath>')
    for k in (0, 10, 20, 30):
        c += [linea(fx(k), y0, fx(k), y1), texto(fx(k), y1 + 24, 'hoy' if not k else f'día {k}', TENUE, 14, 'middle')]
    muestra = [i for i in range(400) if final[i] == 2][:110]
    ganan = [i for i in np.flatnonzero(final == 1)[:2]]
    c.append('<g clip-path="url(#recorte)">')
    for i in muestra:
        k = caminos[i][:horizonte + 1]
        c.append('<path d="M' + 'L'.join(f'{fx(j):.1f} {fy(v):.1f}' for j, v in enumerate(k)) + f'" fill="none" stroke="{PIZARRA}" stroke-width="1.1" opacity=".38"/>')
        if len(caminos[i]) <= horizonte + 1:
            c.append(punto(fx(len(caminos[i]) - 1), fy(caminos[i][-1]), 2.4, CIAN, ' opacity=".8"'))
    for i in ganan:
        c.append('<path d="M' + 'L'.join(f'{fx(j):.1f} {fy(v):.1f}' for j, v in enumerate(caminos[i][:horizonte + 1])) + f'" fill="none" stroke="{ORO}" stroke-width="2.2"/>')
        c.append(punto(fx(len(caminos[i]) - 1), fy(caminos[i][-1]), 5, ORO))
    c.append('</g>')
    for v, nombre, color in ((objetivo, 'objetivo', ORO), (entrada, 'entrada', CENIZA), (stop0, 'stop', CIAN)):
        c += [linea(x0, fy(v), x1, fy(v), color, 1.6, ' stroke-dasharray="6 5"'), texto(x0 - 10, fy(v) - 2, f'{v:,.0f}', LUZ, 14, 'end'), texto(x0 - 10, fy(v) + 14, nombre, TENUE, 13, 'end')]
    c += [texto(732, 150, f'{r["stop"] * 100:.1f} %', LUZ, 34, peso=600), texto(732, 174, 'llega primero al stop', CENIZA, 15), texto(732, 232, f'{r["objetivo"] * 100:.1f} %', ORO, 34, peso=600), texto(732, 256, 'llega al objetivo de +13 %', CENIZA, 15),
          texto(732, 314, f'{r["r_medio"]:+.2f} R'.replace('-', '−'), LUZ, 34, peso=600), texto(732, 338, 'resultado medio con costos', CENIZA, 15), texto(732, 376, 'En promedio pierde,', LUZ, 16, peso=600), texto(732, 397, 'así que no se autoriza.', LUZ, 16, peso=600)]
    svg('maquina_tiempo', 960, 446, 'Máquina del tiempo aplicada a Bitcoin el 2 de diciembre de 2026', f'De 10,000 futuros simulados, {r["stop"] * 100:.1f} por ciento toca primero el stop y {r["objetivo"] * 100:.1f} por ciento el objetivo; en promedio deja {r["r_medio"]:+.2f} R, así que la compra se rechaza.', c)
    return r, dias, atr, entrada, stop0, objetivo


def embudo():
    e = DATOS['embudo']
    pasos = [('Decisiones en vivo', e['decisiones'], 'una por activo y vela diaria'), ('Señales del modelo', e['senales'], 'el pronóstico superó su umbral'), ('Propuestas de compra del LLM', e['propuestas'], f"en {e['senales'] - e['propuestas']} señales propuso mantener"),
             ('Autorizadas por el riesgo', e['autorizadas'], f"{e['rechazadas']} vetadas: {e['rechazadas_maquina']} por la máquina del tiempo"), ('Compras ejecutadas', e['ejecutadas'], f"{e['expiradas']} expiraron sin cumplir las condiciones"),
             ('Cerradas con ganancia', e['ganadoras'], f"de {e['cerradas']} cerradas; las demás, en su stop")]
    x0, ancho = 270, 360
    c = encabezado('De cada mil decisiones, muy pocas llegan a operar', 'Paper en vivo, 4 de noviembre a 2 de diciembre de 2026 (observado)')
    for i, (nombre, n, nota) in enumerate(pasos):
        y = 106 + i * 50
        w = max(4, ancho * n / pasos[0][1])
        c += [texto(x0 - 16, y + 21, nombre, LUZ, 16, 'end'), caja(x0, y, w, 32, ORO if i == len(pasos) - 1 else CIAN, 4), texto(x0 + w + 12, y + 22, f'{n:,}', LUZ, 17, peso=600)]
        c.append(texto(x0 + w + 12 + 11 * len(f'{n:,}') + 12, y + 22, nota, TENUE, 14))
    svg('embudo', 960, 420, 'Embudo de decisiones de Paper en vivo', f"De {e['decisiones']} decisiones, {e['senales']} tuvieron señal, {e['propuestas']} fueron propuestas de compra, {e['autorizadas']} se autorizaron, {e['ejecutadas']} se ejecutaron y {e['ganadoras']} cerró con ganancia.", c)


def por_activo():
    d = sorted(((f['simbolo'].removesuffix('USDT'), (float(f['RMSE']) / float(f['RMSE_cero']) - 1) * 100) for f in filas(CARTERA / 'por_activo_va.csv')), key=lambda p: p[1])
    mejores = sum(v < 0 for _, v in d)
    x0, x1, y0, y1, hi, lo = 66, 934, 106, 330, 1.0, -2.0
    fy = lambda v: y0 + (y1 - y0) * (hi - v) / (hi - lo)
    ancho = (x1 - x0) / len(d)
    c = encabezado('La LSTM, activo por activo', f'RMSE de validación frente al pronóstico cero: {mejores} de {len(d)} activos con menos error (simulado)')
    for v in (-2, -1, 0, 1):
        c += [linea(x0, fy(v), x1, fy(v), CENIZA if v == 0 else REJA, 1.2 if v == 0 else 1), texto(x0 - 8, fy(v) + 5, f'{v:+d} %'.replace('-', '−') if v else '0', TENUE, 13, 'end')]
    for i, (s, v) in enumerate(d):
        x = x0 + ancho * i + 3
        c.append(caja(x, min(fy(v), fy(0)), ancho - 6, abs(fy(v) - fy(0)), CIAN if v < 0 else PIZARRA, 2))
        c.append(f'<g transform="translate({x + (ancho - 6) / 2 + 4:.1f} {y1 + 12}) rotate(-90)">' + texto(0, 0, s, CENIZA, 12, 'end') + '</g>')
    c += [punto(700, 63, 6, CIAN), texto(712, 68, 'menos error', CENIZA, 14), punto(818, 63, 6, PIZARRA), texto(830, 68, 'más error', CENIZA, 14)]
    svg('por_activo', 960, 412, 'Error de la LSTM por activo frente al pronóstico cero', f'{mejores} de {len(d)} activos del entrenamiento tienen menos error que el pronóstico cero.', c)


def sesgo_varianza():
    d = json.loads((BTC / 'diagnostico.json').read_text(encoding='utf-8'))
    nombres = {'Base: regresión lineal': 'Lineal', 'Agregar más datos (referencia con solo 50% de TR)': 'Lineal con 50 % de los datos', 'Ridge L2 alpha=100': 'Ridge 100', 'Ridge L2 alpha=1000': 'Ridge 1000, el de BTC', 'Lasso L1': 'Lasso',
               'PCA 5 componentes + lineal': 'PCA 5', 'Bagging: Random Forest': 'Random Forest', 'Boosting: gradiente': 'Boosting', 'MLP pequeña': 'MLP pequeña', 'MLP grande (más capas y neuronas)': 'MLP grande',
               'MLP grande + Dropout 0.3': 'MLP con Dropout', 'MLP grande + L2': 'MLP con L2', 'LSTM': 'LSTM'}
    x0, x1, y0, y1 = 90, 920, 100, 420
    fx = lambda v: x0 + (x1 - x0) * v / 9.4
    fy = lambda m: y0 + (y1 - y0) * (5.66 - m) / (5.66 - 5.52)
    c = encabezado('Sesgo contra varianza en Bitcoin', 'Cada punto es un modelo reentrenado varias veces: abajo, menos error; a la izquierda, más estable (simulado)')
    for m in (5.52, 5.54, 5.56, 5.58, 5.6, 5.62, 5.64, 5.66):
        c += [linea(x0, fy(m), x1, fy(m)), texto(x0 - 10, fy(m) + 5, f'{m:.2f}', TENUE, 14, 'end')]
    for v in range(0, 10):
        c += [linea(fx(v), y0, fx(v), y1), texto(fx(v), y1 + 24, str(v), TENUE, 14, 'middle')]
    lado = {'Lasso': ('end', -12, 0), 'PCA 5': ('start', 12, -8), 'Ridge 1000, el de BTC': ('start', 14, 14)}
    fuera = next(f for f in d if '50%' in f['modelo'])
    for f in sorted((f for f in d if f is not fuera), key=lambda f: f['modelo'] == 'Ridge L2 alpha=1000'):  # el elegido, al final y encima
        n = nombres[f['modelo']]
        x, y = fx(f['varianza'] * 1e6), fy(f['mse'] * 1e4)
        elegido = n.startswith('Ridge 1000')
        ancla, dx, dy = lado.get(n, ('start', 12, 5))
        c += [punto(x, y, 8 if elegido else 6, ORO if elegido else CIAN, f' stroke="{FONDO}" stroke-width="2"'), texto(x + dx, y + dy, n, ORO if elegido else CENIZA, 14, ancla, 600 if elegido else 400)]
    c.append(texto(x1, y0 + 24, f"fuera de la gráfica: lineal con 50 % de los datos, error {fuera['mse'] * 1e4:.2f} y varianza {fuera['varianza'] * 1e6:.1f}", TENUE, 13, 'end'))
    c += [texto((x0 + x1) / 2, y1 + 50, 'varianza entre reentrenamientos (× 10⁻⁶)', TENUE, 14, 'middle'), f'<g transform="translate(34 {(y0 + y1) / 2}) rotate(-90)">' + texto(0, 0, 'error cuadrático en VA (× 10⁻⁴)', TENUE, 14, 'middle') + '</g>']
    svg('sesgo_varianza', 960, 490, 'Sesgo y varianza de los modelos de Bitcoin', 'Ridge con alfa 1000 tiene error cuadrático 5.550e-4 y varianza 4.40e-6, menos que la regresión lineal sin regularizar (5.608e-4 y 8.22e-6).', c)


def insignia(nombre, izquierda, derecha, color=CIAN):
    wi, wd = 7.4 * len(izquierda) + 22, 7.4 * len(derecha) + 22
    (SALIDA / f'insignia_{nombre}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{wi + wd:.0f}" height="28" viewBox="0 0 {wi + wd:.0f} 28" role="img" aria-label="{escape(izquierda)}: {escape(derecha)}">'
        '<style>text{font-family:"Segoe UI",-apple-system,BlinkMacSystemFont,Roboto,"Helvetica Neue",Arial,sans-serif;font-size:13px}</style>'
        f'<clipPath id="r"><rect width="{wi + wd:.0f}" height="28" rx="6"/></clipPath><g clip-path="url(#r)"><rect width="{wi:.0f}" height="28" fill="#1c2a3c"/><rect x="{wi:.0f}" width="{wd:.0f}" height="28" fill="{color}"/></g>'
        f'<text x="{wi / 2:.1f}" y="18.5" fill="#eef4f8" text-anchor="middle">{escape(izquierda)}</text><text x="{wi + wd / 2:.1f}" y="18.5" fill="#06101a" font-weight="600" text-anchor="middle">{escape(derecha)}</text></svg>\n', encoding='utf-8', newline='\n')


def insignias():
    for nombre, a, b, color in (('activos', 'activos', '40', ORO), ('btc', 'Bitcoin', 'Ridge', ORO), ('cartera', 'otros 39', 'LSTM', CIAN), ('pruebas', 'pruebas', '715', '#39d098'), ('t4', 'GPU', 'Tesla T4', '#39d098'), ('python', 'Python', '3.13', CIAN), ('fastapi', 'FastAPI', '0.162', CIAN),
                               ('react', 'React', '19 + TypeScript', CIAN), ('ollama', 'LLM local', 'Ollama', CIAN), ('mexc', 'MEXC Spot', 'Paper y Real', ORO)):
        insignia(nombre, a, b, color)
    print('insignias')


if __name__ == '__main__':
    portada(); patrimonio(); errores(); dos_modelos(); pesos_ridge(); particion(); embudo(); por_activo(); sesgo_varianza(); insignias()
    r, dias, atr, entrada, stop, objetivo = maquina()
    print(f'máquina del tiempo BTC {DATOS["corte"]}: entrada {entrada:,.2f}, ATR {atr:,.2f}, stop {stop:,.2f}, objetivo {objetivo:,.2f}, {r}, {dias} días')
