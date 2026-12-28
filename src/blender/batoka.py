import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
G = lambda: mat('graphite', '#23272F', .42, coat=.15, bump=.25); G2 = lambda: mat('graphite2', '#14171C', .5); B = lambda: mat('bleu', '#1448FF', .35, coat=.4)
ECR = 'etiquettes/'
def imprimante(pos=(0, 0, 0), rot=0):
    g, n = G(), G2(); o = [boite('bas', (1.12, 1.2, .52), g, (0, 0, .28), .07, seg=8), boite('capot', (1.12, .74, .42), g, (0, .2, .74), .08, seg=8), boite('joint', (1.08, 1.16, .03), n, (0, 0, .545), .01),
        boite('fente', (.74, .1, .03), n, (0, -.19, .955), .008), boite('avant', (1.02, .34, .05), n, (0, -.38, .55), .02), boite('b', (.2, .11, .02), B(), (.36, -.38, .58), .008)]
    for i, c in enumerate(('#5fe08a', '#23272F', '#23272F')): o.append(boite('led', (.05, .03, .01), mat('l', c, emis=2 if i == 0 else 0), (-.42+i*.09, -.38, .578), .004))
    # ticket courbé qui sort de la fente
    v, uv, n1, W = [], [], 60, .64
    for i in range(n1+1):
        t = i/n1; a = t*.62; L = 1.0
        z = .95 + L*math.sin(a)/.62*.98; y = -.19 - L*(1-math.cos(a))/.62*1.05
        for x in (-W/2, W/2): v.append((x, y, z)); uv.append((x/W+.5, t))
    o.append(objet('ticket', v, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n1)], mat('papier', img=ECR+'b-ticket.png', rough=.8), uv))
    return groupe(o, pos, (0, 0, rot))
def caisse(pos=(0, 0, 0), rot=0):
    g, n = G(), G2(); inc = -.32; o = [boite('socle', (.95, .8, .06), g, (0, .12, .04), .028), boite('pied', (.34, .1, .72), g, (0, .34, .38), .04, (-.18, 0, 0))]
    c = boite('dalle', (1.86, .09, 1.1), n, (0, 0, 0), .035); e = plan('ecran', 1.74, .979, mat('ecr', img=ECR+'b-caisse.png', emis=.92, rough=.2), (0, -.0465, 0), coin=.02)
    o.append(groupe([c, e], (0, .14, .82), (inc, 0, 0))); return groupe(o, pos, (0, 0, rot))
def lecteur(pos=(0, 0, 0), rot=0):
    g, n = G(), G2()
    def sub(o, k=3): m = o.modifiers.new('s', 'SUBSURF'); m.render_levels = k; m.levels = k; return o
    def loft(nom, secs, m):
        """secs : (centre y, z, demi-largeur, demi-hauteur, angle) sections super-elliptiques"""
        v = []; k = 40
        for cy, cz, a, b, an in secs:
            for i in range(k):
                t = 2*math.pi*i/k; ex = .62; c, s = math.cos(t), math.sin(t)
                x = a*math.copysign(abs(c)**ex, c); q = b*math.copysign(abs(s)**ex, s); v.append((x, cy - q*math.sin(an), cz + q*math.cos(an)))
        f = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(secs)-1) for i in range(k)] + [tuple(range(k))[::-1], tuple(range((len(secs)-1)*k, len(secs)*k))]
        o = objet(nom, v, f, m); e = o.modifiers.new('e', 'EDGE_SPLIT'); e.split_angle = math.radians(50); return o
    tete = loft('tete', [(-.62, 1.42, .29, .15, 0), (-.6, 1.42, .315, .175, 0), (-.35, 1.44, .3, .175, .05), (-.05, 1.45, .25, .17, .1), (.2, 1.42, .19, .15, .25), (.34, 1.36, .12, .09, .5), (.38, 1.33, .03, .03, .6)], g)
    vitre = loft('vitre', [(-.628, 1.42, .25, .11, 0), (-.612, 1.42, .25, .11, 0)], mat('v', '#12060a', .08, coat=1)); lueur = boite('lu', (.42, .004, .02), mat('r', '#ff2a2a', emis=3), (0, -.632, 1.42), 0)
    manche = loft('m', [(-.08, 1.4, .15, .17, 1.35), (.0, 1.15, .135, .155, 1.38), (.07, .8, .13, .15, 1.4), (.13, .42, .14, .16, 1.42), (.16, .16, .155, .175, 1.45), (.165, .1, .13, .15, 1.45)], g)
    gach = loft('g', [(-.24, 1.27, .055, .05, 1.2), (-.2, 1.1, .06, .055, 1.4), (-.13, .95, .05, .05, 1.5)], B())
    band = boite('ban', (.18, .3, .012), B(), (0, -.2, 1.62), .005, (.03, 0, 0))
    socle = tour('s', arrondi([(0, .12), (.2, .12), (.42, .05), (.45, 0), (0, 0)], .03), n); socle.location = (0, .15, 0); socle.scale = (1, 1.1, 1)
    return groupe([tete, vitre, lueur, manche, gach, band, socle], pos, (0, 0, rot))
def onduleur(pos=(0, 0, 0), rot=0):
    g, n = G(), G2(); o = [boite('c', (.72, 1.5, 1.24), g, (0, 0, .66), .045, seg=6), boite('f', (.64, .04, 1.14), n, (0, -.75, .66), .018), plan('lcd', .46, .2415, mat('l', img=ECR+'b-onduleur.png', emis=1.0), (0, -.772, .98)),
        tour('bt', arrondi([(0, .03), (.07, .03), (.075, 0)], .01), B())]
    o[-1].rotation_euler = (math.pi/2, 0, 0); o[-1].location = (0, -.768, .68)
    for i in range(9): o.append(boite('v', (.46, .012, .012), G(), (0, -.772, .2+i*.036), .004)); o.append(boite('v', (.006, .9, .022), n, (.361, .1, .3+i*.07), 0)); o.append(boite('v', (.006, .9, .022), n, (-.361, .1, .3+i*.07), 0))
    return groupe(o, pos, (0, 0, rot))
def switch(pos=(0, 0, 0), rot=0):
    g, n = G(), G2(); o = [boite('c', (2.2, 1.0, .24), g, (0, 0, .15), .02), boite('f', (2.12, .02, .19), n, (0, -.5, .15), .006), boite('b', (.24, .012, .19), B(), (-.94, -.507, .15), .004)]
    met = mat('or', '#c9a14a', .3, 1); noir = mat('noir', '#020203', .7); led = mat('led', '#5fe08a', emis=2.4); gris = mat('gr', '#8b919c', .35, .8)
    for i in range(16):
        x = -.7 + i*.104 + (.03 if i > 7 else 0)
        o += [boite('p', (.088, .02, .092), gris, (x, -.508, .135), .004), boite('t', (.07, .02, .07), noir, (x, -.512, .135), .003), boite('l', (.014, .01, .008), led if i % 5 else noir, (x-.02, -.512, .205), 0), boite('l', (.014, .01, .008), led if i < 11 else noir, (x+.02, -.512, .205), 0)]
        o += [boite('c', (.004, .004, .02), met, (x-.024+k*.0068, -.523, .16), 0) for k in range(8)]
    return groupe(o, pos, (0, 0, rot))
def seul(f, nom, cam, cib, foc, w=1500, H=1200, h=1.3, **k):
    def s(): f(**k); sol(); studio(h, 1.25); camera(cam, cib, foc); rendre(nom, w, H)
    return s
def gamme():
    onduleur((-1.75, .7, 0), .28); caisse((-.35, .35, 0), .08); imprimante((1.18, .1, 0), -.32); lecteur((2.15, .75, 0), -.5); switch((-.25, -1.0, 0), .06)
    sol(); studio(1.8, 1.15); camera((.1, -9.6, 2.6), (.24, 0, .66), 74); rendre('b-gamme', 2200, 1200)
lancer({'b-imprimante': seul(imprimante, 'b-imprimante', (-2.6, -5.2, 2.6), (0, -.05, .88), 78, rot=0), 'b-caisse': seul(caisse, 'b-caisse', (2.0, -6, 2.0), (0, 0, .72), 80, rot=0),
 'b-lecteur': seul(lecteur, 'b-lecteur', (-3.9, -4.6, 2.3), (0, -.1, .84), 80, H=1500, w=1300), 'b-onduleur': seul(onduleur, 'b-onduleur', (-3.2, -5.4, 2.2), (0, 0, .62), 82), 'b-switch': seul(switch, 'b-switch', (1.6, -5.4, 1.9), (0, 0, .12), 80, H=900), 'b-gamme': gamme})
