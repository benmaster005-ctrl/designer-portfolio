"""Mises en scène des supports imprimés : feuilles, brochures ouvertes, piles, téléphone."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
S = os.path.join(SRC, '..', 'supports'); I = lambda n: os.path.abspath(os.path.join(S, n + '.jpg'))
papier = lambda img, r=.38: mat('p', img=img, rough=r, coat=.12)
tranche = lambda: mat('tr', '#f4f2ee', .8)
def feuille(img, pos=(0, 0), rot=0, z=.01, w=2.1, h=2.97, galbe=.03, n=30):
    """Feuille posée à plat (x, y), légèrement galbée."""
    v = []; uv = []
    for j in range(n+1):
        for i in range(n+1):
            a, b = i/n-.5, j/n-.5; v.append((a*w, b*h, z + galbe*(abs(a*2)**3*.6 + max(0, a+b)**2*.9))); uv.append((i/n, j/n))
    f = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(n) for i in range(n)]
    o = objet('f', v, f, papier(I(img)), uv); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = .006; s.offset = -1
    o.location = (*pos, 0); o.rotation_euler = (0, 0, math.radians(rot)); return o
def fermee(img, pos=(0, 0), rot=0, z=0, w=2.1, h=2.97, ep=.05):
    """Brochure fermée : bloc de pages + couverture."""
    b = boite('bloc', (w-.012, h-.012, ep), tranche(), (0, 0, z+ep/2), .004, seg=2); c = feuille(img, z=z+ep+.008, w=w, h=h, galbe=.022)
    return groupe([b, c], (*pos, 0), (0, 0, math.radians(rot)))
def ouverte(g, d, pos=(0, 0), rot=0, z=0, w=2.1, h=2.97, ep=.05, n=48):
    """Brochure ouverte : deux pages bombées vers le pli."""
    objs = []
    prof = lambda t: ep + .16*math.exp(-((t-.2)/.2)**2)*(1-math.exp(-t*22)) + .012*t - .03*math.exp(-t*30)
    for s, img in ((-1, g), (1, d)):
        for dz, m in ((0, papier(I(img))), (-.018, tranche()), (-.034, tranche())):
            v = []; uv = []
            for i in range(n+1):
                t = i/n; x = s*(t*w*.985 - dz*.7*t)
                for k in (0, 1): v.append((x, (k-.5)*(h+dz*.4), max(.004, prof(t)+dz))); uv.append((t if s > 0 else 1-t, k))
            f = [(2*i, 2*i+2, 2*i+3, 2*i+1) if s > 0 else (2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)]
            objs.append(objet('pg', v, f, m, uv))
    return groupe(objs, (*pos, z), (0, 0, math.radians(rot)))
def mobile(img, pos, rot, z=.05, h=2.0):
    w = h*9/16; m = mat('cc', '#111014', .3, .6); c = plan('c', w+.09, h+.09, m, (0, .06, 0), coin=.15); k = c.modifiers.new('s', 'SOLIDIFY'); k.thickness = .08; k.offset = -1
    e = plan('e', w, h, mat('e', img=I(img), emis=.92), (0, -.024, 0), coin=.11); return groupe([c, e], (*pos, z), (-math.pi/2, 0, math.radians(rot)))
def table(coul, cadre=8.6, cible=(0, 0, 0), incl=26, nom='', w=2000, h=1300):
    sol(coul, rough=.9) if coul else sol(); ambiance(.4)
    lampe((-9, 7, 13), (0, 0, 0), 3.4, 1330); lampe((7, -4, 12), (0, 0, 0), 7, 330)
    d = 26; a = math.radians(incl); c = Vector(cible); camera(c + Vector((0, -d*math.sin(a), d*math.cos(a))), cible, 36*d/cadre); rendre(nom, w, h)
def kaliso():
    ouverte('kaliso-brochure-4', 'kaliso-brochure-5', (.75, .5), -8); feuille('kaliso-fiche-1', (-3.0, 1.35), 7, .01); feuille('kaliso-flyer-1', (-2.75, -.75), -6, .06); mobile('kaliso-statut-1', (3.35, -1.5), 9, .07, 1.9)
    table('#FF5B22', 8.8, (0, 0, 0), nom='s-kaliso')
def ondeva():
    ouverte('ondeva-brochure-6', 'ondeva-brochure-5', (1.35, .3), 6); fermee('ondeva-brochure-1', (-2.3, -.2), -9); table('#CFF3E8', 7.9, nom='s-ondeva')
def tanaboa():
    ouverte('tanaboa-catalogue-4', 'tanaboa-catalogue-5', (-1.1, -.45), 7); fermee('tanaboa-catalogue-1', (2.55, .35), -8); feuille('tanaboa-post-piment-1', (-3.2, 2.1), -10, .01, 2, 2); table('#F3D9A6', 8.4, nom='s-tanaboa')
def habilea():
    feuille('habilea-presentation-4', (1.5, 1.5), 4, .01, 3.55, 2.0); feuille('habilea-presentation-1', (1.85, -.75), -3, .06, 3.55, 2.0); feuille('habilea-fiche-1', (-1.05, .9), 8, .07); fermee('habilea-flyer-1', (-2.35, -.55), -6, .06, ep=.02); table('#8FB3A2', 8.0, nom='s-habilea')
def batoka():
    fermee('batoka-catalogue-1', (2.45, .25), 7); feuille('batoka-fiches-3', (.15, .85), -3, .01); feuille('batoka-fiches-2', (-.95, .3), 3, .05); feuille('batoka-fiches-1', (-2.35, -.35), -6, .09); table('#C9D6FF', 7.9, nom='s-batoka')
def sevara():
    ouverte('sevara-brochure-2', 'sevara-brochure-3', (.95, .45), 5); fermee('sevara-brochure-1', (-2.55, .5), -8, .0); feuille('sevara-programme-1', (3.7, -1.35), -12, .16); feuille('sevara-flyer-1', (-1.45, -1.35), 6, .2); table('#F2B8C6', 9.4, nom='s-sevara')
def accueil():
    """Image d'ouverture du site : les supports des six projets sur une même table (fond transparent)."""
    ouverte('tanaboa-catalogue-4', 'tanaboa-catalogue-5', (.2, 1.0), 5); fermee('ondeva-brochure-1', (-3.55, 1.55), -7); fermee('sevara-brochure-1', (3.75, 1.5), 9)
    feuille('kaliso-flyer-1', (-2.3, -1.25), 8, .1); fermee('batoka-catalogue-1', (2.6, -1.35), -6, .1); feuille('habilea-presentation-1', (.15, -1.75), -4, .2, 3.4, 1.91); feuille('kaliso-fiche-1', (-4.75, -1.0), -12, .02); feuille('habilea-flyer-1', (5.0, -1.0), 12, .02)
    table(None, 11.6, (0, -.1, 0), 24, 'accueil', 2600, 1500)
lancer({'s-kaliso': kaliso, 's-ondeva': ondeva, 's-tanaboa': tanaboa, 's-habilea': habilea, 's-batoka': batoka, 's-sevara': sevara, 'accueil': accueil})
