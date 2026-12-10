# -*- coding: utf-8 -*-
"""Dataset semilla de La Peste Blanca. Fuentes: ligacubb.com.ar (oficial 2025-2026),
ligacubb.com (extraoficial 2024-2025) e Instagram @lapesteblanca.fc (2022-2026)."""
import json, re, unicodedata

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

logos = json.load(open('logos.json'))
LEAGUE = json.load(open('league2026.json'))
logos.update(LEAGUE['logos'])
logos.update(json.load(open('logos_3d.json')))  # escudos sin fondo + relieve

# ---------- Equipos ----------
TEAM_NAMES = {  # nombre de display -> clave del logo (o None)
}
teams = {}
def team(name, logo_key=None):
    tid = slug(name)
    if tid not in teams:
        teams[tid] = {'id': tid, 'name': name, 'logo': None}
    if logo_key and logo_key in logos:
        teams[tid]['logo'] = logo_key
    return tid

def pretty(n):
    keep = {"F.C.", "FC", "CSKA", "LPO", "P.A", "CA", "M"}
    out = []
    for w in n.split(' '):
        if w in keep or re.fullmatch(r'[0-9A-Z]\.?', w) and len(w) <= 2 and w not in ('Y', 'A', 'DE', 'LA'):
            out.append(w)
        else:
            out.append(w.capitalize() if w not in ('Y', 'DE', 'DEL', 'LA', 'LOS', 'AL', 'EL', 'A', 'DA', 'O') or not out else w.lower())
    s = ' '.join(out)
    s = s.replace("Black's", "Black's").replace('9na', '9na').replace('Atra-k-laos', 'Atra-K-Laos').replace('Fc', 'FC').replace('F.c.', 'F.C.').replace('F.c', 'F.C').replace('Y/o', 'y/o')
    return s

for k in logos:
    team(pretty(k), k)
for k, c in LEAGUE['cats'].items():
    teams[slug(pretty(k))]['cat'] = c

ALIAS = {}
for tid, t in teams.items():
    ALIAS[t['name'].upper()] = tid
    ALIAS[tid] = tid
# alias manuales
for a, real in {
    'LPB': 'la-peste-blanca', 'AVES': 'aves-rapaces-f-c', 'ATRA': 'atra-k-laos', 'BOB': 'bob-es-ponja',
    'FERNET': 'fernetbache', 'AB': 'all-black-s', 'MEDICATE': 'medicate-f-c', 'TOBAS': 'tobas-huainas-club',
    'BIRDS': 'the-birds', 'INTERMIDOR': 'intermidor-fc', 'FALSO': 'falso-madrid', 'RDCA': 'real-deportivo-colombia-y-alem',
    'TRINIDAD': 'trinidad-y-los-vagos', 'MORATORIA': 'moratoria', 'ALTOS': 'altos-canos', 'SUPER': 'supergedientos',
    'CSKA': 'cska-bia', 'MARADONIANOS': 'maradonianos', 'MULAS': 'las-mulas', 'CELTA': 'celta-de-virgo',
    'HUERGINA': 'huergina-f-c', 'MEDIAPINTA': 'media-pinta-f-c', 'WINE': 'winechester', 'COHOLICOS': 'real-coholicos',
    'FONDO': 'fondo-blanco', 'RITMO': 'ritmo-y-sustancia', 'FUERTE': 'fuerte-al-medio', 'VASCO': 'vasco-f-c',
    'QV4': 'quiero-vale-4-f-c', 'BONANZA': 'bonanza-fc', 'CACACIOLI': 'antideportivo-cacacioli', 'CRUZ': 'cruz-del-sur-f-c',
    'ASTON': 'aston-birra-fc', '9NA': 'la-9na-borracha', 'MATEAMARGO': 'mate-amargo', 'METEPELO': 'metepelo',
    'LPO': 'lpo-f-c', 'ENROLANDO': 'enrolando-magic', 'ESQUINA': 'la-esquina-f-c', 'CIMARRONES': 'cimarrones',
    'JUGALE': 'jugale-al-8', 'NOTTINGHAM': 'nottingham-miedo', 'LAM': 'la-m', 'LUZBELITO': 'luzbelito',
    'ANKARA': 'ankara-f-c', 'PERISIC': 'en-la-perisic-f-c', 'DETO': 'deto-f-c', 'TRINCHE': 'trinche-f-c',
    'TROTTENHAM': 'trotenham', 'YINGAS': 'los-yingas', 'WERDER': 'werder-brahma', 'LAMADRID': 'lamadrid-fc',
    'SETENTA': 'setenta-treinta',
}.items():
    ALIAS[a] = real
assert 'trotenham' in teams and 'all-black-s' in teams, [t for t in teams][:5]
teams['trotenham']['name'] = 'Trottenham'
teams['la-m']['name'] = 'La M'
teams['lpo-f-c']['name'] = 'LPO F.C.'
teams['cska-bia']['name'] = 'CSKA Bia'
teams['repo-p-a']['name'] = 'Repo P.A.'
teams['ca-wachipato']['name'] = 'CA Wachipato'
teams['la-9na-borracha']['name'] = 'La 9na Borracha'
teams['al-fuhmar']['name'] = 'Al-Fuhmar'
teams['all-black-s']['name'] = "All Black's"
teams['mandiyu-s-revenge']['name'] = "Mandiyu's Revenge"
teams['quiero-vale-4-f-c']['name'] = 'Quiero Vale 4 F.C.'
teams['real-deportivo-colombia-y-alem']['name'] = 'Real Deportivo Colombia y Alem'
ALIAS['YAYO'] = 'yayo-vallecano-f-c'; ALIAS['SINANESTE'] = 'sin-anestesia-f-c'
for extra, nm in [('SD', 'Rival sin dato'), ('REMIS', 'Remis Boys'), ('CURDA', 'Curda F.C.'), ('PELUSA', 'Pelusa F.C.'), ('TOROS', 'Real Toros F.C.'), ('FLUP', 'Flupringlense F.C.'), ('SINCONTRATO', 'Sin Contrato')]:
    tid = team(nm); ALIAS[extra] = tid

ALIAS['ELPINCHA'] = 'el-pincha-f-c'; ALIAS['NIUPI'] = 'club-atletico-niupi'; ALIAS['AMARILLA'] = 'amarilla-mecanica-f-c'; ALIAS['PONCE'] = 'ponce-de-leon'
teams['club-atletico-niupi']['name'] = 'C.A. Niupi'; teams['amarilla-mecanica-f-c']['name'] = 'Amarilla Mecánica'; teams['el-pincha-f-c']['name'] = 'El Pincha F.C.'

def T(a):
    return ALIAS[a] if a in ALIAS else ALIAS[a.upper()]

# ---------- Jugadores ----------
P = {}
def pl(pid, name, ig='', role=''):
    P[pid] = {'id': pid, 'name': name, 'ig': ig, 'role': role}
pl('baraglia', 'Giovanni Baraglia', '@giobaraglia', 'Capitán')
pl('bruni', 'Laureano Bruni', '@laureanobruni')
pl('calvo', 'Francisco Calvo', '@francalvo_65')
pl('coria', 'Joaquín Coria', '@joaquincoria8', 'Delegado')
pl('delpapa', 'Lucio Del Papa')
pl('diez', 'Franco Daniel Diez', '@francoo.diez')
pl('eggs', 'Santiago Leonel Eggs', '@santiagoeggs')
pl('enriquez', 'Diego Armando Enriquez', '@diegoenriquezp')
pl('evangelista', 'Julián Evangelista', '@juli_evangelista', 'Subdelegado')
pl('iriarte', 'Nahuel Iriarte')
pl('moore', 'Andy Moore', '@andymoore01_')
pl('olea', 'Pablo Sebastián Olea', '@sebaolea01')
pl('pitcovsky', 'Tadeo Pitcovsky')
pl('prioletta', 'Giovanni Prioletta', '@gioprioletta')
pl('queheille', 'Tomás Queheille', '@tomy_matamoros')
pl('restivo', 'Ignacio Restivo', '@nacho_restivo')
pl('rurquiola', 'Matías Rodríguez Urquiola', '@matiasrodriguezurquiola', 'Presidente')
pl('rossi', 'Paolo Fabián Rossi', '@paorossi_')
pl('sahagun', 'Mariano Emanuel Sahagún', '@mari.sahagun03')
pl('serrat', 'Felipe Serrat', '@feliserrat')
pl('skrodiuk', 'Matías Agustín Skrodiuk', '@mati_skrodiuk')
pl('straguzzi', 'Franco Straguzzi', '@frann_straguzzi')
pl('urban', 'Jeremías Gael Urban', '@jereurban')
pl('parra', 'Santiago Parra', '@santiiparra_')
pl('anaya', 'Francisco Anaya', '@anaya.fran')
pl('bartolucci', 'Bruno Bartolucci', '@brunobarto')
pl('renzi', 'Joaquín Renzi', '@joacorenzi_')
pl('ali', 'Mateo Ali', '@_mateoali_')
pl('ayala', 'Ramiro Ayala', '@_ramiayala')
pl('agunin', 'Sebastián Agunin', '@sebaagunin')
pl('ayunes', 'Juan Segundo Ayunes')
pl('juarezf', 'Francisco Juárez Dutari')
pl('lopez', 'Nacho López', '', 'Refuerzo · Copa Intercategorías 2026')
pl('juarezjc', 'Juan Cruz Juárez Dutari')
pl('suay', 'Alejo Suay Bustamante')

# ---------- Partidos ----------
matches = []
COMP = {'liga': 'Liga', 'prep': 'Copa Preparación', 'inter': 'Copa Intercategorías', 'promo': 'Promoción', 'final': 'Final del Año'}

def M(year, comp, stage, date, rival, home, gf, ga, ev='', time='', venue='', pen=None, rnote='', note='', src='', approx=False, cat=None, wo=False, group=None, nores=False, og=0):
    approx = False  # sin fechas aproximadas: se muestra la fecha más probable
    events = []
    for tok in [x.strip() for x in ev.split(',') if x.strip()]:
        k, rest = tok.split(':', 1)
        if k == 'G':
            if '>' in rest:
                p, a = rest.split('>')
                events.append({'t': 'G', 'p': p, 'a': a})
            else:
                events.append({'t': 'G', 'p': rest})
        elif k == 'GP':  # gol de penal
            events.append({'t': 'G', 'p': rest, 'pen': True})
        else:
            events.append({'t': k, 'p': rest})
        assert events[-1]['p'] in P, ('jugador?', tok)
        if events[-1].get('a'): assert events[-1]['a'] in P, tok
    m = {'id': f'{year}-{comp}-{slug(stage)}-{T(rival)}' + (('-' + date.replace('-', '')) if date else ''), 'year': year, 'comp': comp, 'cat': cat, 'stage': stage,
         'date': date, 'approx': approx, 'time': time, 'venue': venue, 'rival': T(rival), 'home': home,
         'gf': gf, 'ga': ga, 'pen': pen, 'wo': wo, 'nores': nores, 'og': og, 'ev': events, 'rnote': rnote, 'note': note, 'src': src, 'group': group}
    ng = sum(1 for e in events if e['t'] == 'G')
    assert gf is None or ng <= gf, (m['id'], ng, gf)
    matches.append(m)

IG = 'Instagram @lapesteblanca.fc'
OF = 'ligacubb.com.ar (oficial)'
EX = 'ligacubb.com (extraoficial)'

# ===== 2022 — Categoría E =====
y = 2022
M(y, 'liga', 'Fecha 1', '2022-04-23', 'ANKARA', True, 0, 3, 'Y:bruni', time='15:45', venue='Cancha 5', src=IG, cat='E', note='Debut en la liga.')
M(y, 'liga', 'Fecha 2', '2022-05-01', 'MEDICATE', None, 1, 2, 'G:serrat>ayala', time='15:15', venue='Cancha 5', src=IG, cat='E')
M(y, 'liga', 'Fecha 3', '2022-05-06', 'PONCE', None, 2, 0, src=IG, cat='E', wo=True, note='Ponce de León no se presentó: nos dieron el partido ganado 2-0.')
M(y, 'liga', 'Fecha 4', '2022-05-15', 'PERISIC', None, 2, 2, 'G:sahagun,G:baraglia,R:restivo', time='15:15', venue='Cancha 5', src=IG, cat='E')
M(y, 'liga', 'Fecha 5', '2022-05-22', 'DETO', None, 4, 0, 'G:anaya,G:anaya,G:baraglia,G:baraglia', src=IG, cat='E')
M(y, 'liga', 'Fecha 6', '2022-05-29', 'TRINCHE', None, 2, 1, 'G:anaya,G:eggs', src=IG, cat='E', note='Le cortamos una racha de 5 triunfos al puntero.')
M(y, 'liga', 'Fecha 7', '2022-06-05', 'YAYO', None, 0, 1, src=IG, cat='E', note='Derrota contra el puntero.')
M(y, 'liga', 'Fecha 8', '2022-06-12', 'PELUSA', None, 1, 0, 'G:baraglia>eggs', src=IG, cat='E', note='Joaquín Coria atajó (los dos arqueros ausentes).')
M(y, 'liga', 'Fecha 9', '2022-06-19', 'QV4', None, 0, 1, src=IG, cat='E', approx=True)
M(y, 'liga', 'Fecha 10', '2022-06-26', 'AMARILLA', None, 1, 3, 'G:baraglia', src=IG, cat='E', approx=True)
M(y, 'liga', 'Fecha 11', '2022-07-10', 'TROTTENHAM', None, 1, 0, 'G:bruni,R:bruni', time='15:30', venue='Cancha 5', src=IG, cat='E')
M(y, 'liga', 'Fecha 12', '2022-08-07', 'YINGAS', None, 3, 1, 'G:baraglia>evangelista,G:baraglia>evangelista,G:baraglia>evangelista', venue='Cancha 6', src=IG, cat='E')
M(y, 'liga', 'Fecha 13', '2022-08-21', 'TOROS', None, 2, 4, 'G:eggs,G:eggs,R:evangelista,Y:ali', src=IG, cat='E', approx=True)
M(y, 'liga', 'Fecha 14', '2022-08-28', 'FLUP', None, 2, 3, 'G:eggs>rossi', src=IG, cat='E', approx=True)
M(y, 'liga', 'Fecha 15', '2022-09-04', 'NIUPI', None, 3, 2, 'G:baraglia,G:evangelista,G:baraglia,R:baraglia', src=IG, cat='E')
M(y, 'liga', 'Octavos (ida)', '2022-09-10', 'QV4', None, 1, 0, 'G:sahagun,R:sahagun', src=IG, cat='E')
M(y, 'liga', 'Octavos (vuelta)', '2022-09-15', 'QV4', None, 3, 1, 'G:baraglia,GP:baraglia,G:bartolucci>serrat', src=IG, cat='E', note='Global 4-1.')
M(y, 'liga', 'Cuartos (ida)', '2022-10-01', 'YAYO', None, 1, 1, 'G:baraglia>eggs', src=IG, cat='E', approx=True)
M(y, 'liga', 'Cuartos (vuelta)', '2022-10-10', 'YAYO', None, 5, 2, 'G:serrat,G:baraglia,G:eggs,G:evangelista,G:baraglia', src=IG, cat='E', note='Global 6-3 al campeón de la regular. Gol olímpico de Serrat.')
M(y, 'liga', 'Semifinal (ida)', '2022-10-22', 'AMARILLA', None, 2, 2, 'G:baraglia', src=IG, cat='E', approx=True, og=1, note='Uno de los goles fue en contra del rival.')
M(y, 'liga', 'Semifinal (vuelta)', '2022-10-29', 'AMARILLA', None, 0, 3, src=IG, cat='E', approx=True, note='Global 2-5. Eliminados en semifinales.')
M(y, 'promo', 'Promoción', '2022-11-05', 'WERDER', None, 1, 2, 'G:baraglia', src=IG, cat='E', approx=True, note='Bartolucci (arquero) jugó de 9 por falta de cambios.')

# ===== 2023 — Categoría D =====
y = 2023
M(y, 'prep', 'Fase de grupos', '2023-03-04', 'QV4', None, 1, 1, 'G:bartolucci', src=IG, group='Grupo 3')
M(y, 'prep', 'Fase de grupos', '2023-03-18', 'AMARILLA', None, 2, 2, 'G:bartolucci,G:bartolucci', src=IG, approx=True, group='Grupo 3')
M(y, 'prep', '16avos de final', '2023-03-25', 'PERISIC', None, 2, 3, 'G:calvo,G:evangelista', src=IG, note='Eliminados en 16avos.')
M(y, 'prep', 'Fase de grupos', '2023-03-11', 'MULAS', None, 2, 1, 'G:straguzzi,G:eggs', src=IG, approx=True, group='Grupo 3', note='Clasificó a playoffs del Preparación.')
def legacy(oid):
    matches[-1]['id'] = oid
M(y, 'liga', 'Fecha 1', '2023-04-09', 'WINE', None, 1, 5, 'G:eggs', src=IG, cat='D', approx=True, note='')
M(y, 'liga', 'Fecha 2', '2023-04-16', 'CURDA', None, 1, 1, 'G:evangelista', src=IG, cat='D', approx=True)
M(y, 'liga', 'Fecha 3', '2023-04-23', 'ELPINCHA', None, 3, 1, 'G:baraglia,G:baraglia,G:baraglia', time='12:45', venue='Cancha 2', src=IG, cat='D', approx=True)
M(y, 'liga', 'Fecha 4', '2023-04-30', 'COHOLICOS', None, 1, 0, 'G:enriquez>evangelista', time='12:45', venue='Cancha 5', src=IG, cat='D', approx=True)
M(y, 'liga', 'Fecha 5', '2023-05-07', 'REMIS', None, 0, 1, time='15:15', venue='Sintético 2', src=IG, cat='D', approx=True)
M(y, 'liga', 'Fecha 6', '2023-05-14', 'AMARILLA', None, 1, 2, 'G:baraglia', time='14:00', venue='Sintético 2', src=IG, cat='D', approx=True, note='Debut de camiseta nueva.')
M(y, 'liga', 'Fecha 9', '2023-06-11', 'ASTON', None, 1, 2, 'G:baraglia', time='15:30', venue='Cancha 6', src=IG, cat='D', approx=True)
M(y, 'liga', 'Fecha 7', '2023-05-28', 'YAYO', None, 4, 2, 'G:skrodiuk,G:evangelista>bruni,G:evangelista,G:enriquez', venue='Sintético 1', src=IG, cat='D')
legacy('2023-liga-fase-regular-yayo-20230528')
M(y, 'liga', 'Fecha 8', '2023-06-04', 'LAMADRID', None, 5, 1, 'G:enriquez,G:evangelista,G:baraglia,G:calvo,G:calvo', time='14:00', venue='Cancha 2', src=IG, cat='D')
legacy('2023-liga-fase-regular-lamadrid-20230604')
M(y, 'liga', 'Fecha 10', '2023-06-25', 'SETENTA', None, 2, 1, 'G:sahagun,G:bartolucci', time='11:30', venue='Cancha 4', src=IG, cat='D', approx=True, note='Faltan los goleadores.')
legacy('2023-liga-fase-regular-setenta-20230625')
M(y, 'liga', 'Fecha 11', '2023-07-02', 'SINANESTE', None, 3, 0, 'G:skrodiuk,G:skrodiuk,G:enriquez,R:ali', src=IG, cat='D')
legacy('2023-liga-fase-regular-sinaneste-20230702')
M(y, 'liga', 'Fecha 12', '2023-07-08', 'TRINCHE', None, 1, 0, 'G:baraglia', src=IG, cat='D', approx=True, note='Gol de Baraglia a los 60+1.')
legacy('2023-liga-fase-regular-sd-20230708')
M(y, 'liga', 'Fecha 13', '2023-07-16', 'MEDICATE', None, 3, 1, 'G:baraglia,G:baraglia,G:skrodiuk>baraglia', src=IG, cat='D', approx=True, note='Baraglia erró un penal. Debut de Joaquín Renzi.')
legacy('2023-liga-fase-regular-sd-20230716')
M(y, 'liga', 'Fecha 14', '2023-08-06', 'PERISIC', None, 3, 2, 'G:evangelista,G:skrodiuk,G:straguzzi', src=IG, cat='D', approx=True)
legacy('2023-liga-fase-regular-perisic-20230806')
M(y, 'liga', 'Fecha 15', '2023-08-21', 'WERDER', None, 3, 1, 'G:calvo>eggs,G:evangelista,G:enriquez', src=IG, cat='D', note='Terminamos 2° en la regular, a 2 puntos del campeón.')
legacy('2023-liga-ultima-fecha-werder-20230821')
M(y, 'liga', 'Semifinal (ida)', '2023-09-24', 'MEDICATE', None, 2, 3, 'G:baraglia,G:skrodiuk,R:sahagun', src=IG, cat='D', approx=True)
M(y, 'liga', 'Semifinal (vuelta)', '2023-10-01', 'MEDICATE', None, 1, 0, 'G:evangelista,PS:baraglia,PS:evangelista,PS:skrodiuk,PS:moore,PS:serrat', pen=[5, 4], src=IG, cat='D', approx=True, note='Moore atajó un penal y Serrat metió el quinto. Ascenso asegurado a la C.')
M(y, 'liga', 'Final (ida)', '2023-10-21', 'WINE', None, 1, 2, 'G:straguzzi,Y:eggs', src=IG, cat='D', approx=True)
M(y, 'liga', 'Final (vuelta)', '2023-10-28', 'WINE', None, 2, 3, 'G:baraglia,G:straguzzi', src=IG, cat='D', note='Subcampeones de playoffs. Dos expulsados.')

# ===== 2024 — Categoría C =====
y = 2024
M(y, 'liga', 'Fecha 1', '2024-04-21', 'CRUZ', False, 3, 1, 'G:parra,G:parra,G:straguzzi>urban', time='10:00', venue='Sintético 1', rnote='Lavie Saldivia', src=EX + ' / ' + IG, cat='C', note='Primera victoria en una fecha 1 en 3 años.')
M(y, 'liga', 'Fecha 2', '2024-04-28', 'CELTA', True, 1, 2, 'G:bruni', time='12:45', venue='Cancha 9', rnote='Sepúlveda', src=EX, cat='C')
M(y, 'liga', 'Fecha 3', '2024-05-04', 'ASTON', False, 3, 2, 'G:enriquez,G:bruni,G:queheille>skrodiuk', time='14:00', venue='Cancha 6', rnote='Gómez, Rasquete', src=EX, cat='C')
M(y, 'liga', 'Fecha 4', '2024-05-11', '9NA', True, 1, 0, 'G:baraglia>parra', time='14:00', venue='Cancha 1', src=EX, cat='C')
M(y, 'liga', 'Fecha 5', '2024-05-19', 'MATEAMARGO', False, 3, 1, 'G:parra,GP:skrodiuk,G:straguzzi>enriquez', time='14:00', venue='Sintético 2', rnote='Natale', src=EX + ' / ' + IG, cat='C')
M(y, 'liga', 'Fecha 6', '2024-05-26', 'TRINIDAD', False, 1, 1, 'G:parra', time='15:15', venue='Cancha 8', src=EX, cat='C')
M(y, 'liga', 'Fecha 7', '2024-06-02', 'METEPELO', True, 3, 1, 'G:straguzzi,G:straguzzi,G:restivo', time='15:15', venue='Sintético 2', rnote='Cardile', src=EX, cat='C')
M(y, 'liga', 'Fecha 9', '2024-06-30', 'ENROLANDO', True, 1, 2, 'G:baraglia', time='14:00', venue='Cancha 2', src=EX, cat='C')
M(y, 'liga', 'Fecha 10', '2024-07-07', 'ESQUINA', False, 3, 1, 'G:straguzzi,G:skrodiuk,G:bruni', time='14:00', venue='Cancha 4', src=EX, cat='C')
M(y, 'liga', 'Fecha 8', '2024-06-16', 'LPO', False, 2, 0, 'G:skrodiuk,G:baraglia>sahagun', time='14:00', venue='Cancha 11', src=EX + ' / ' + IG, cat='C', approx=True, note='Fecha reprogramada.')
M(y, 'liga', 'Fecha 11', '2024-07-14', 'CIMARRONES', True, 3, 0, 'G:diez,G:baraglia,G:bruni', time='15:15', venue='Sintético 1', src=EX, cat='C')
M(y, 'liga', 'Fecha 12', '2024-08-04', 'MEDICATE', False, 0, 1, time='14:00', venue='Cancha 4', rnote='Juli Díaz', src=EX, cat='C')
M(y, 'liga', 'Fecha 13', '2024-08-11', 'BOB', False, 1, 4, 'GP:enriquez', time='16:30', venue='Sintético 4', rnote='Kevin Jones (3), Mateo Bonnaterre', src=EX, cat='C')
M(y, 'liga', 'Fecha 14', '2024-08-17', 'JUGALE', False, 1, 1, 'G:diez>evangelista', time='12:45', venue='Cancha 9', rnote='Matías Astradas', src=EX, cat='C')
M(y, 'liga', 'Fecha 15', '2024-08-25', 'NOTTINGHAM', True, 1, 1, 'G:skrodiuk', time='15:15', venue='Cancha 10', rnote='Santiago Castro', src=EX, cat='C', approx=True)
M(y, 'liga', 'Cuartos (ida)', '2024-09-14', 'LPO', True, 3, 1, 'G:baraglia,G:olea,G:olea>enriquez', time='12:45', venue='Sintético 1', src=EX + ' / ' + IG, cat='C', note='Debut goleador de Seba Olea.')
M(y, 'liga', 'Cuartos (vuelta)', '2024-09-22', 'LPO', False, 2, 3, 'G:baraglia,G:olea', time='14:00', venue='Sintético 2', rnote='Erretegui (2), Pérez', src=EX, cat='C', approx=True, note='Global 5-4.')
M(y, 'liga', 'Semifinal (ida)', '2024-09-29', 'NOTTINGHAM', False, 2, 0, 'G:parra>olea,G:olea', time='15:15', venue='Sintético 1', src=EX + ' / ' + IG, cat='C')
M(y, 'liga', 'Semifinal (vuelta)', '2024-10-06', 'NOTTINGHAM', None, 0, 0, time='15:15', venue='Sintético 1', src=EX, cat='C', note='Global 2-0. Moore atajó un penal.')
M(y, 'liga', 'Final (ida)', '2024-10-11', 'CELTA', False, 0, 0, time='12:45', venue='Cancha 9', src=EX, cat='C')
M(y, 'liga', 'Final (vuelta)', '2024-10-27', 'CELTA', True, 1, 1, 'G:skrodiuk>olea,PS:skrodiuk,PM:baraglia,PS:parra,PM:moore,PS:straguzzi', pen=[3, 2], time='15:15', venue='Cancha 9', src=EX + ' / ' + IG, cat='C', approx=True, note='¡CAMPEONES DE PLAYOFFS y ascenso a la B! Moore atajó el 5° penal.')
M(y, 'final', 'Final del Año', '2024-11-03', 'MEDICATE', False, 0, 0, 'PS:skrodiuk,PS:diez,PS:baraglia,PM:parra', pen=[3, 5], time='16:30', venue='Cancha 9', src=EX, cat='C', approx=True, note='Medicate (campeón de la regular) ganó por penales.')
M(y, 'inter', 'Fase de grupos · F1', '2024-10-05', 'LAM', False, 0, 1, time='12:45', venue='Sintético 3', src=EX, group='Grupo (La M, Ritmo y Sustancia, Winechester)', approx=True)
M(y, 'inter', 'Fase de grupos · F2', '2024-10-19', 'WINE', True, 1, 4, 'G:renzi', time='16:30', venue='Cancha 11', src=EX, approx=True)
M(y, 'inter', 'Fase de grupos · F3', '2024-10-26', 'RITMO', False, 0, 5, time='14:00', venue='Sintético 4', src=EX, approx=True)
M(y, 'prep', 'Fase de grupos · F1', '2024-03-09', 'ALTOS', None, 0, 2, src=IG, approx=True, note='')
M(y, 'prep', 'Fase de grupos · F2', '2024-03-16', 'TRINIDAD', None, 2, 0, 'G:parra,G:calvo', src=IG, approx=True, note='')
M(y, 'prep', 'Fase de grupos · F3', '2024-03-23', 'MEDIAPINTA', None, 2, 1, 'G:straguzzi,G:baraglia', src=IG, approx=True, note='Pasó 2° de grupo.')
M(y, 'prep', '16avos de final', '2024-03-30', 'AB', None, 4, 0, 'G:parra,G:parra,G:straguzzi,G:baraglia', src=IG, approx=True)
M(y, 'prep', 'Octavos de final', '2024-04-06', 'AVES', None, 2, 1, 'G:baraglia,G:skrodiuk', src=IG, approx=True, note='Avanzó a cuartos.')
M(y, 'prep', 'Cuartos de final', '2024-04-13', 'SINCONTRATO', None, 1, 4, 'G:baraglia', src=IG, approx=True, note='Eliminados en cuartos.')

# ===== 2025 — Categoría B =====
y = 2025
M(y, 'prep', 'Grupo 16 · F1', '2025-02-16', 'CELTA', True, 2, 4, 'G:skrodiuk,G:skrodiuk', time='15:30', venue='Cancha 9', rnote='Rodríguez (3), Herrera', src=EX + ' / ' + IG, group='Grupo 16')
M(y, 'prep', 'Grupo 16 · F2', '2025-02-22', 'INTERMIDOR', False, 0, 1, time='15:30', venue='Sintético 4', src=EX, approx=True, group='Grupo 16')
M(y, 'prep', 'Grupo 16 · F3', '2025-03-01', 'LUZBELITO', None, 2, 2, 'G:moore>sahagun,G:restivo', src=IG, approx=True, group='Grupo 16', note='Se jugó con 8 jugadores.')
L25 = [
 (1, '2025-04-27', '12:45', 'Sintético 2', 'AVES', False, 2, 2, 'G:baraglia,G:diez,A:straguzzi', 'Binsou, Decoud'),
 (2, '2025-05-04', '12:45', 'Cancha 2', 'CSKA', True, 1, 2, 'G:straguzzi,A:sahagun', 'Arellano, Díaz'),
 (3, '2025-05-11', '12:45', 'Cancha 4', 'FERNET', False, 3, 0, 'G:baraglia,G:rossi,G:skrodiuk,A:skrodiuk', ''),
 (4, '2025-05-18', '12:45', 'Sintético 3', 'RDCA', False, 2, 1, 'G:baraglia,A:enriquez', 'Graffigna'),
 (5, '2025-05-24', '15:15', 'Sintético 2', 'ALTOS', True, 1, 1, 'G:baraglia,A:enriquez', 'Acosta'),
 (6, '2025-05-31', '12:45', 'Cancha 2', 'FALSO', False, 3, 1, 'G:baraglia,G:rurquiola,G:skrodiuk,A:bartolucci', 'Conte'),
 (7, '2025-06-08', '14:00', 'Cancha 1', 'MORATORIA', True, 0, 2, 'A:bruni,A:moore,A:skrodiuk,A:straguzzi', 'Detzel, Maier'),
 (8, '2025-06-20', '15:15', 'Sintético 4', 'MARADONIANOS', False, 0, 2, 'A:baraglia,A:diez,A:enriquez,A:skrodiuk', ''),
 (9, '2025-06-29', '16:30', 'Sintético 1', 'MULAS', True, 3, 1, 'G:baraglia,G:eggs,G:skrodiuk', 'Carrascosa'),
 (10, '2025-07-05', '12:45', 'Cancha 3', 'CELTA', False, 1, 0, 'G:baraglia,A:moore,A:queheille,A:rossi,A:urban', ''),
 (11, '2025-07-13', '15:15', 'Cancha 9', 'MEDICATE', True, 0, 2, 'A:diez,A:moore', 'Santamaría (2)'),
 (12, '2025-07-19', '15:15', 'Cancha 3', 'HUERGINA', False, 2, 0, '', ''),
 (13, '2025-08-10', '14:00', 'Cancha 9', 'MEDIAPINTA', True, 0, 4, '', 'Costanza, Malerba, Melchior, Torresi'),
 (14, '2025-08-16', '14:00', 'Sintético 3', 'AB', False, 0, 1, '', 'López'),
 (15, '2025-08-30', '15:15', 'Cancha 9', 'WINE', True, 0, 2, '', 'Giretti Ampuero, Casella'),
]
for f, d, t, v, r, h, gf, ga, ev, rn in L25:
    note = ''
    if f == 8: note = 'Según el Instagram, derrota por mala inclusión.'
    if f == 12: note = 'Huergina no se presentó: partido ganado 2-0.'
    if f == 4: note = 'Uno de los goles fue en contra del rival.'
    M(y, 'liga', f'Fecha {f}', d, r, h, gf, ga, ev.replace('A:', 'Y:'), time=t, venue=v, rnote=rn, src=OF, cat='B', note=note, wo=(f == 12), og=(1 if f == 4 else 0))
M(y, 'liga', 'Octavos (ida)', '2025-09-13', 'RDCA', False, 2, 0, 'G:baraglia,G:olea,Y:delpapa,Y:eggs,Y:enriquez', time='14:00', venue='Sintético 2', src=OF + ' / ' + IG, cat='B', note='Gol de tiro libre de Olea.')
M(y, 'liga', 'Octavos (vuelta)', '2025-09-14', 'RDCA', True, 1, 0, 'G:urban,Y:baraglia,R:olea', time='17:45', venue='Cancha 9', src=OF + ' / ' + IG, cat='B', note='Global 3-0. El Instagram atribuye el gol a Urban (la planilla oficial dice Moore).')
M(y, 'liga', 'Cuartos (ida)', '2025-09-20', 'WINE', None, 1, 2, 'G:baraglia>straguzzi', src=OF, cat='B', approx=True, note='Gol de Baraglia (historia de Instagram).')
M(y, 'liga', 'Cuartos (vuelta)', '2025-09-27', 'WINE', None, 3, 6, 'G:urban,G:delpapa,G:skrodiuk', src=OF, cat='B', approx=True, note='Global 4-8. Eliminados en cuartos.')
M(y, 'inter', 'Fase de grupos · F1', '2025-10-03', 'COHOLICOS', False, 0, 1, 'Y:enriquez,Y:sahagun', rnote='Martínez', src=OF, approx=True)
M(y, 'inter', 'Fase de grupos · F2', '2025-10-10', 'FONDO', False, 1, 5, 'G:iriarte,Y:enriquez', time='16:30', venue='Sintético 1', rnote='Cittadini (2), Pierrestegui, Pluis, Ramos', src=OF)
M(y, 'inter', 'Fase de grupos · F3', '2025-10-17', 'HUERGINA', True, 1, 5, 'G:skrodiuk', rnote='Belatti (3), Contreras, Cueto', src=OF, approx=True)

# ===== 2026 — Categoría B =====
y = 2026
M(y, 'prep', 'Grupo 6 · F1', '2026-02-21', 'AVES', True, 0, 0, 'Y:ayunes,Y:diez,Y:juarezf', time='19:45', venue='Cancha 9', src=OF, group='Grupo 6')
M(y, 'prep', 'Grupo 6 · F2', '2026-03-01', 'BOB', True, 3, 2, 'G:diez,G:eggs>ayunes,G:straguzzi,Y:sahagun,Y:moore,R:diez', time='19:45', venue='Sintético 2', rnote='Kevin Jones (2). Rojas: Ferreyra, Jones', src=OF, group='Grupo 6')
M(y, 'prep', 'Grupo 6 · F3', '2026-03-07', 'BONANZA', True, 1, 3, 'G:juarezjc,Y:eggs', time='16:00', venue='Sintético 4', rnote='Agunin (2), Aguilera', src=OF, group='Grupo 6')
M(y, 'prep', '16avos de final', '2026-03-15', 'CACACIOLI', False, 1, 2, 'G:skrodiuk,Y:iriarte', time='14:15', venue='Sintético 1', rnote='Llanos, Martini', src=OF)
L26 = [
 (1, '2026-04-18', '12:45', 'Sintético 2', 'ATRA', True, 0, 1, 'Y:enriquez,R:parra', 'Lavie'),
 (2, '2026-04-25', '14:00', 'Cancha 2', 'BOB', False, 0, 0, 'Y:straguzzi,Y:ayunes,Y:diez', ''),
 (3, '2026-05-01', '12:45', 'Cancha 1', 'FERNET', True, 1, 2, 'G:juarezjc>ayunes,Y:renzi,R:straguzzi', 'Bucchi (2)'),
 (4, '2026-05-09', '14:00', 'Cancha 9', 'AB', False, 2, 0, 'G:parra,G:parra>evangelista,Y:diez', ''),
 (5, '2026-05-17', '15:15', 'Cancha 9', 'MEDICATE', True, 0, 2, 'Y:enriquez', 'M. Santamaría, J. C. Santamaría'),
 (6, '2026-05-23', '15:15', 'Cancha 1', 'AVES', False, 0, 0, 'Y:ayunes,Y:bruni,Y:enriquez,Y:parra', ''),
 (7, '2026-05-30', '14:00', 'Sintético 3', 'TOBAS', True, 3, 1, 'G:urban>evangelista,G:evangelista>bartolucci,G:juarezf,Y:ayunes,Y:ali,Y:evangelista,Y:enriquez', 'Motiel'),
 (8, '2026-06-06', '15:15', 'Sintético 3', 'BIRDS', False, 2, 2, 'G:iriarte>juarezf,G:moore,Y:juarezf,Y:rossi,Y:ayunes,Y:bruni', 'Luciano Evangelista (2)'),
 (9, '2026-06-13', '14:00', 'Cancha 2', 'INTERMIDOR', True, 1, 1, 'G:juarezf>evangelista', 'Florentín Tubaro'),
 (10, '2026-06-27', '15:15', 'Cancha 2', 'FALSO', False, 1, 2, 'G:evangelista,Y:evangelista', 'Jannots Álvarez, Luis'),
 (11, '2026-07-04', '12:45', 'Sintético 3', 'RDCA', True, 3, 1, 'G:evangelista,G:juarezf>evangelista,G:skrodiuk>iriarte,Y:rossi,Y:sahagun', 'Sica'),
 (12, '2026-08-01', '12:45', 'Cancha 1', 'TRINIDAD', True, 1, 0, 'G:evangelista,Y:urban', ''),
 (13, '2026-08-08', '', '', 'MORATORIA', False, 0, 0, '', ''),
 (14, '2026-08-15', '12:45', 'Sintético 1', 'ALTOS', True, 2, 0, 'G:evangelista>urban,G:evangelista>juarezf,Y:juarezjc', ''),
 (15, '2026-08-22', '15:15', 'Sintético 3', 'SUPER', False, 0, 0, 'Y:diez,Y:juarezf,Y:juarezjc', ''),
]
for f, d, t, v, r, h, gf, ga, ev, rn in L26:
    M(y, 'liga', f'Fecha {f}', d, r, h, gf, ga, ev, time=t, venue=v, rnote=rn, src=OF, cat='B', approx=(f == 13), note='')
M(y, 'liga', 'Octavos (ida)', '2026-08-29', 'BOB', True, 2, 2, 'G:diez>juarezf,G:urban>iriarte,Y:enriquez,Y:sahagun', rnote='Biscaro, Herrero', src=OF, cat='B', approx=True)
M(y, 'liga', 'Octavos (vuelta)', '2026-09-05', 'BOB', False, 1, 1, 'G:calvo>juarezf,Y:enriquez,Y:evangelista,R:sahagun,PS:evangelista,PS:diez,PM:juarezf,PS:enriquez', pen=[3, 5], time='15:15', venue='Cancha 9', rnote='Kevin Jones', src=OF, cat='B', note='Global 3-3. Eliminados por penales.')
M(y, 'inter', 'Grupo 6 · F1', '2026-10-03', 'RITMO', False, 0, 1, time='12:45', venue='Cancha 9', rnote='Villafañe', src=OF, group='Grupo 6')
M(y, 'inter', 'Grupo 6 · F2', '2026-10-10', 'RDCA', True, 2, 2, 'G:diez,G:juarezf>evangelista,Y:enriquez,Y:suay', time='15:15', venue='Cancha 2', rnote='Oryejousky (2)', src=OF, group='Grupo 6')
M(y, 'inter', 'Grupo 6 · F3', '2026-10-17', 'FUERTE', False, 2, 4, 'G:queheille>iriarte,G:lopez,Y:moore', rnote='Courtot (2), Almirón (2)', approx=True, src=OF, group='Grupo 6')
M(y, 'inter', 'Grupo 6 · F4', '2026-11-01', 'MEDIAPINTA', True, 2, 1, 'G:moore,G:evangelista>suay,Y:moore', time='12:30', venue='Cancha 5', rnote='Frizza Salinas', src=OF, group='Grupo 6')
M(y, 'inter', 'Grupo 6 · F5', '2026-11-09', 'VASCO', False, 3, 0, 'G:juarezjc>iriarte,G:calvo>lopez,G:juarezf>evangelista,Y:evangelista,Y:straguzzi,Y:suay', time='12:45', venue='Sintético 1', src=OF, group='Grupo 6')
M(y, 'inter', 'Copa Plata · 16avos', '2026-11-15', 'QV4', True, 1, 0, 'G:juarezjc', time='14:00', venue='Cancha 8', src=OF)
M(y, 'inter', 'Copa Plata · Octavos', '2026-11-21', 'VASCO', False, 2, 0, 'G:evangelista>juarezjc,G:evangelista>juarezf,Y:enriquez', time='16:30', venue='Cancha 1', src=OF)
M(y, 'inter', 'Copa Plata · Cuartos', '2026-11-23', 'EQVIPO POTA', False, 3, 0, 'G:evangelista,G:skrodiuk>ayunes,G:skrodiuk>diez,Y:bartolucci', time='15:15', venue='Sintético 3', src=OF)
M(y, 'inter', 'Copa Plata · Semifinal', '2026-11-28', 'FIASCO DA GAMA', True, 2, 2, 'G:ayunes>iriarte,G:juarezf>iriarte,Y:ayunes,R:enriquez,PS:juarezf,PS:diez,PS:skrodiuk,PS:moore', pen=[4, 2], time='17:45', venue='Sintético 1', rnote='Facundo Schneider Despres (2)', src=OF, note='Ganamos 4-2 por penales.')
M(y, 'inter', 'Copa Plata · Final', '2026-11-29', 'BONANZA', False, 1, 0, 'G:evangelista>lopez,Y:skrodiuk', time='17:45', venue='Sintético 2', src=OF, note='Campeones de la Copa Plata Intercategorías 2026.')

# ids únicos
ids = [m['id'] for m in matches]
dup = {i for i in ids if ids.count(i) > 1}
assert not dup, dup
for m in matches:
    m['stage'] = m['stage'].strip()

# ---------- Temporadas ----------
def tbl(rows):
    out = []
    for r in rows:
        name, pj, pg, pe, pp, gf, gc = r[:7]
        pts = r[7] if len(r) > 7 else pg * 3 + pe
        out.append({'team': T(name), 'pj': pj, 'pg': pg, 'pe': pe, 'pp': pp, 'gf': gf, 'gc': gc, 'pts': pts})
    return out

seasons = [
 {'year': 2022, 'cat': 'E', 'badge': 'Ascenso a la D', 'up': True,
  'summary': 'Año fundacional. La Peste debutó en la Liga Universitaria en la categoría E. En playoffs eliminó a Quiero Vale 4 (4-1 global) y al campeón de la regular, Yayo Vallecano (6-3 global). Perdió las semifinales con Amarilla Mecánica (2-2 y 0-3). Perdió la promoción con Werder Brahma (1-2), pero el año cerró con el ascenso a la D.',
  'staff': 'DT: Joaquín Robledo y Nicanor Poletti (luego Tomás Kreczmer)', 'standings': None, 'tableNote': ''},
 {'year': 2023, 'cat': 'D', 'badge': 'Ascenso a la C', 'up': True,
  'summary': 'Segundos en la fase regular, a dos puntos del campeón. Pase directo a semis por eliminación de Yayo Vallecano, eliminamos a Medicate por penales (con atajada de Moore) y eso aseguró el ascenso a la C. Perdimos la final de playoffs con Winechester (1-2 y 2-3).',
  'staff': 'DT: Tomás Kreczmer y Andy Moore', 'standings': None, 'tableNote': ''},
 {'year': 2024, 'cat': 'C', 'badge': 'Campeón de Playoffs · Ascenso a la B', 'up': True, 'champion': True,
  'summary': 'El año del primer título. Pelea arriba en la regular, y en playoffs: LPO (5-4 global), Nottingham Miedo (2-0) y la final contra Celta de Virgo, ganada por penales 3-2. Tercer ascenso seguido. La Final del Año se perdió por penales con Medicate.',
  'staff': '', 'standings': tbl([
     ('MEDICATE', 15, 10, 3, 2, 30, 13), ('BOB', 15, 10, 2, 3, 25, 12), ('CELTA', 15, 8, 3, 4, 27, 17),
     ('LPB', 15, 8, 3, 4, 27, 18), ('CRUZ', 15, 8, 3, 4, 25, 17, 24), ('LPO', 15, 8, 1, 6, 20, 21),
     ('9NA', 15, 6, 3, 6, 26, 17), ('ENROLANDO', 15, 6, 3, 6, 16, 17), ('NOTTINGHAM', 15, 5, 6, 4, 20, 23),
     ('METEPELO', 14, 5, 4, 5, 17, 18), ('TRINIDAD', 15, 5, 5, 5, 18, 18), ('ESQUINA', 15, 7, 0, 8, 14, 18),
     ('JUGALE', 15, 3, 6, 6, 15, 20), ('CIMARRONES', 15, 4, 2, 9, 16, 31), ('ASTON', 15, 1, 3, 11, 14, 32),
     ('MATEAMARGO', 15, 1, 3, 11, 9, 25)]),
  'tableNote': 'Tabla reconstruida de la web extraoficial (puntos calculados; Cruz del Sur con -3 de sanción). Puede tener errores.'},
 {'year': 2025, 'cat': 'B', 'badge': '9° · Cuartos de final', 'up': False,
  'summary': 'Debut en la B. Buen arranque (invictos en 5 de las primeras 6) y una mala racha al final de la regular: 9° con 20 puntos. En octavos pasamos a Real Deportivo Colombia y Alem (3-0 global) y en cuartos nos eliminó Winechester, el campeón de la regular.',
  'staff': '', 'standings': tbl([
     ('WINE', 15, 11, 2, 2, 44, 13, 35), ('MEDIAPINTA', 15, 10, 2, 3, 27, 7, 32), ('CSKA', 15, 9, 2, 4, 44, 20, 29),
     ('AVES', 15, 8, 4, 3, 27, 17, 28), ('AB', 15, 8, 2, 5, 27, 24, 26), ('MORATORIA', 15, 7, 4, 4, 20, 14, 25),
     ('MEDICATE', 15, 7, 2, 6, 22, 20, 23), ('RDCA', 15, 7, 2, 6, 21, 29, 23), ('LPB', 15, 6, 2, 7, 18, 21, 20),
     ('FERNET', 15, 5, 3, 7, 22, 29, 18), ('FALSO', 15, 4, 4, 7, 17, 31, 16), ('ALTOS', 15, 4, 3, 8, 16, 23, 15),
     ('CELTA', 15, 3, 5, 7, 20, 24, 14), ('MARADONIANOS', 15, 3, 3, 9, 16, 32, 12), ('MULAS', 15, 2, 4, 9, 10, 22, 10),
     ('HUERGINA', 15, 3, 2, 10, 14, 39, 10)]), 'tableNote': 'Fuente: ligacubb.com.ar'},
 {'year': 2026, 'cat': 'B', 'badge': 'Campeón Copa Plata · 8° en la B', 'up': False, 'champion': True,
  'summary': 'Segundo año en la B. 8° en la regular con 21 puntos y la defensa como fuerte (12 goles en contra). En octavos empatamos la serie 3-3 con Bob Es Ponja y quedamos afuera por penales (4-5). En la Copa Intercategorías quedamos 3° del grupo, pasamos a la Copa Plata y la ganamos: 1-0 a Quiero Vale 4, 2-0 a Vasco, 3-0 a Eqvipo Pota, 2-2 con Fiasco da Gama (4-2 en los penales) y 1-0 en la final a Bonanza.',
  'staff': '', 'standings': tbl([
     ('ATRA', 15, 11, 3, 1, 30, 11, 36), ('AVES', 15, 9, 4, 2, 27, 7, 31), ('BIRDS', 15, 8, 5, 2, 25, 14, 29),
     ('SUPER', 15, 8, 4, 3, 28, 11, 28), ('TOBAS', 15, 9, 1, 5, 31, 19, 28), ('MEDICATE', 15, 8, 3, 4, 22, 17, 27),
     ('AB', 15, 7, 5, 3, 22, 14, 26), ('LPB', 15, 5, 6, 4, 16, 12, 21), ('BOB', 15, 5, 4, 6, 14, 16, 19),
     ('FALSO', 15, 5, 3, 7, 22, 23, 18), ('FERNET', 15, 5, 2, 8, 18, 21, 17), ('MORATORIA', 15, 4, 4, 7, 17, 31, 16),
     ('INTERMIDOR', 15, 3, 6, 6, 12, 18, 15), ('RDCA', 15, 3, 1, 11, 15, 44, 10), ('TRINIDAD', 15, 1, 3, 11, 7, 25, 6),
     ('ALTOS', 15, 2, 0, 13, 12, 35, 6)]), 'tableNote': 'Fuente: ligacubb.com.ar'},
]

# Sanity: totales de liga regular vs tabla
for s in seasons:
    if not s['standings']: continue
    row = [r for r in s['standings'] if r['team'] == 'la-peste-blanca'][0]
    reg = [m for m in matches if m['year'] == s['year'] and m['comp'] == 'liga' and m['stage'].startswith('Fecha')]
    gf = sum(m['gf'] for m in reg); ga = sum(m['ga'] for m in reg)
    print(s['year'], 'PJ', len(reg), row['pj'], 'GF', gf, row['gf'], 'GC', ga, row['gc'])

used = {m['rival'] for m in matches} | {r['team'] for s in seasons if s['standings'] for r in s['standings']}
teams_out = {k: v for k, v in teams.items() if k in used or k == 'la-peste-blanca' or v.get('cat')}
logos_out = {v['logo']: logos[v['logo']] for v in teams_out.values() if v['logo']}

SHORT = {'rurquiola':'Rodríguez Urquiola','juarezf':'F. Juárez Dutari','juarezjc':'J. C. Juárez Dutari','suay':'Suay Bustamante','delpapa':'Del Papa'}
for pid, p in P.items():
    p['short'] = SHORT.get(pid, p['name'].split(' ')[-1])
# Planillas del equipo (asistencias y tarjetas por temporada). Se toma el mayor valor entre la planilla
# y lo enlazado a partidos: enlazar un dato nuevo de 2024/2025 no suma, solo lo asigna a un partido.
STAT_TOTALS = {
 '2024': {'moore': (0, 3, 0), 'eggs': (0, 0, 1), 'queheille': (0, 3, 0), 'bruni': (0, 2, 1), 'diez': (0, 2, 1),
          'straguzzi': (2, 0, 0), 'baraglia': (4, 5, 0), 'evangelista': (1, 0, 0), 'calvo': (0, 2, 0), 'urban': (1, 1, 0),
          'skrodiuk': (4, 6, 0), 'rossi': (0, 2, 0), 'sahagun': (1, 2, 0), 'olea': (2, 1, 0), 'restivo': (0, 1, 0),
          'parra': (4, 1, 0), 'enriquez': (6, 6, 1), 'renzi': (0, 1, 0), 'bartolucci': (2, 0, 0), 'rurquiola': (1, 1, 0)},
 '2025': {'moore': (0, 3, 0), 'diez': (1, 3, 0), 'urban': (1, 2, 0), 'queheille': (0, 1, 0), 'bruni': (1, 2, 0),
          'eggs': (2, 2, 1), 'straguzzi': (2, 1, 0), 'pitcovsky': (0, 1, 0), 'baraglia': (1, 3, 0), 'skrodiuk': (5, 4, 0),
          'enriquez': (2, 5, 0), 'iriarte': (5, 0, 0), 'rossi': (1, 2, 0), 'sahagun': (1, 0, 0), 'olea': (1, 0, 1),
          'delpapa': (1, 0, 0), 'bartolucci': (0, 1, 0)},
}
for _y, _d in STAT_TOTALS.items():
    for _p in _d: assert _p in P, ('planilla: jugador?', _p)
seed = {'version': 1, 'updated': '2026-12-04', 'teams': teams_out, 'players': P, 'matches': matches, 'seasons': seasons,
        'comps': COMP,
        'statTotals': {y: {p: {'a': v[0], 'y': v[1], 'r': v[2]} for p, v in d.items()} for y, d in STAT_TOTALS.items()},
        'squads': {
          '2023': {'src': 'Instagram, 14/04/2023', 'p': [[2,'Tomás Queheille'],[3,'Ramiro Ayala'],[4,'Bautista Gortari'],[5,'Laureano Bruni'],[6,'Baltasar Boado'],[7,'Santiago Eggs'],[8,'Felipe Serrat'],[9,'Giovanni Baraglia'],[10,'Julián Evangelista'],[11,'Francisco Calvo'],[14,'Joaquín Coria'],[15,'Diego Enriquez'],[16,'Jeremías Urban'],[20,'Mateo Ali'],[21,'Franco Straguzzi'],[22,'Matías Skrodiuk'],[23,'Paolo Rossi'],[24,'Mariano Sahagún'],[30,'Ignacio Restivo'],[32,'Joaquín Renzi'],[45,'Agustín Karas'],[84,'Bruno Bartolucci'],[99,'Matías Rodríguez Urquiola']], 'staff': [['DT','Moore / Kreczmer']],
                   'spons': ['Bahía Electrónica','Regionales San Juan','Marini & Cía.','Merlino','Metalúrgica Ricciardi','Irredim Centro Reumatológico']},
          '2024': {'src': 'Instagram, 10/04/2024', 'p': [[1,'Andy Moore'],[2,'Santiago Eggs'],[3,'Ramiro Ayala'],[4,'Tomás Queheille'],[5,'Laureano Bruni'],[6,'Franco Diez'],[7,'Franco Straguzzi'],[9,'Giovanni Baraglia'],[11,'Francisco Calvo'],[16,'Jeremías Urban'],[20,'Mateo Ali'],[22,'Matías Skrodiuk'],[23,'Paolo Rossi'],[24,'Mariano Sahagún'],[27,'Santiago Parra'],[30,'Ignacio Restivo'],[33,'Diego Armando Enriquez'],[55,'Joaquín Renzi'],[84,'Bruno Bartolucci'],[99,'Matías Rodríguez Urquiola']], 'staff': [['DT','Tomás Kreczmer'],['DT','Julián Evangelista'],['DT','Joaquín Coria'],['DT y PF','Felipe Serrat']],
                   'spons': ['Regionales San Juan','Irredim Centro Reumatológico','Bahía Electrónica','Merlino','Walsh','Marini & Cía.','Gomerías Monza','ED Ingeniería','Papino','Autostar Automotores']},
          '2025': {'src': 'Instagram, 24/04/2025', 'p': [[1,'Andy Moore'],[2,'Franco Diez'],[3,'Jeremías Urban'],[4,'Tomás Queheille'],[5,'Laureano Bruni'],[6,'Santiago Eggs'],[7,'Franco Straguzzi'],[8,'Tadeo Pitcovsky'],[9,'Giovanni Baraglia'],[10,'Matías Skrodiuk'],[11,'Francisco Calvo'],[15,'Diego Armando Enriquez'],[16,'Nahuel Iriarte'],[21,'Ignacio Restivo'],[23,'Paolo Rossi'],[24,'Mariano Sahagún'],[25,'Sebastián Olea'],[26,'Lucio Del Papa'],[84,'Bruno Bartolucci'],[99,'Matías Rodríguez Urquiola']], 'staff': [['DT','Tomás Kreczmer'],['DT','Julián Evangelista'],['DT','Joaquín Coria'],['PF','Felipe Serrat']],
                   'spons': ['Regionales San Juan','Gomerías Monza','Ri Cars','ED Ingeniería','Irredim Centro Reumatológico','Merlino','Marini & Cía.','Walsh','Bahía Electrónica','E&F Ascensores']},
          '2026': {'src': 'Instagram, 17/04/2026', 'p': [[None,'Andy Moore'],[None,'Franco Diez'],[None,'Jeremías Urban'],[None,'Tomás Queheille'],[None,'Laureano Bruni'],[None,'Santiago Eggs'],[None,'Franco Straguzzi'],[None,'Juanse Ayunes'],[None,'Francisco Dutari'],[None,'Julián Evangelista'],[None,'Francisco Calvo'],[None,'Diego Armando Enriquez'],[None,'Nahuel Iriarte'],[None,'Mateo Ali'],[None,'Ignacio Restivo'],[None,'Paolo Rossi'],[None,'Mariano Sahagún'],[None,'Sebastián Olea'],[None,'Santiago Parra'],[None,'Joaquín Renzi'],[None,'Bruno Bartolucci'],[None,'Matías Rodríguez Urquiola']], 'staff': [['CT','Tomás Kreczmer'],['CT','Joaquín Coria'],['CT','Matías Skrodiuk']]},
          '2022': {'src': 'Lista de buena fe (Instagram, 21/03/2022)', 'p': [[1,'Bruno Bartolucci'],[2,'Tomás Queheille'],[3,'Ramiro Ayala'],[5,'Joaquín Coria'],[6,'Laureano Bruni'],[7,'Santiago Eggs'],[8,'Felipe Serrat'],[9,'Giovanni Prioletta'],[10,'Julián Evangelista'],[11,'Francisco Calvo'],[16,'Jeremías Urban'],[17,'Francisco Anaya'],[21,'Franco Straguzzi'],[23,'Paolo Rossi'],[24,'Mariano Sahagun'],[30,'Ignacio Restivo'],[32,'Andy Moore'],[69,'Luca Soresi'],[74,'Joaquín Renzi'],[99,'Matías Rodríguez Urquiola']]}},
        'groups': {'2023 · Preparación · Grupo 3': ['Peste Blanca','Quiero Vale 4','Las Mulas','Amarilla Mecánica']}}
json.dump(seed, open('seed.json', 'w'), ensure_ascii=False)
json.dump(logos_out, open('seed_logos.json', 'w'), ensure_ascii=False)
print('partidos', len(matches), 'equipos', len(teams_out), 'logos', len(logos_out), 'jugadores', len(P))
print('sin logo:', [v['name'] for v in teams_out.values() if not v['logo']])
