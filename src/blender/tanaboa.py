import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
E_ = 'etiquettes/'
def pot(pos=(0, 0, 0), rot=0):
    r, H = .37, 1.24
    corps = tour('pot', arrondi([(0, 0), (r, 0), (r, H-.12), (r-.06, H-.03), (r-.06, H+.02)], .05), mat('beurre', '#A8632A', .22, coat=1))
    et = bandeau('et', r+.004, .06, 1.03, mat('et', img=E_+'t-arachide.png', rough=.42)); et.scale = (1, 1, 1)
    cv = tour('cv', arrondi([(0, H+.17), (r+.005, H+.17), (r+.005, H-.03), (r-.03, H-.03)], .02), mat('cv', '#3A1A10', .32, coat=.6))
    return groupe([corps, et, cv], pos, (0, 0, rot))
def bouteille(pos=(0, 0, 0), rot=0):
    r = .27
    corps = tour('b', arrondi([(0, 0), (r, 0), (r, .92), (.1, 1.18), (.095, 1.36), (0, 1.36)], .09), mat('sauce', '#8E0F08', .1, coat=1))
    et = bandeau('et', r+.004, .1, .1+2*math.pi*r*820/2000, mat('et', img=E_+'t-piment.png', rough=.42))
    cp = tour('cp', arrondi([(0, 1.62), (.115, 1.62), (.125, 1.33), (.1, 1.33)], .025), mat('cp', '#1F5B34', .35, coat=.5))
    return groupe([corps, et, cp], pos, (0, 0, rot))
def boite_ronde(pos=(0, 0, 0), rot=0):
    r = .38; H = 2*math.pi*r*1000/2000
    al = mat('alu', '#d9d4cc', .28, 1)
    c = tour('c', arrondi([(0, .0), (r-.01, 0), (r+.012, .012), (r+.012, .035), (r, .045), (r, H+.045), (r+.012, H+.055), (r+.012, H+.08), (r-.01, H+.09), (0, H+.09)], .006), al)
    et = bandeau('et', r+.003, .046, H+.044, mat('et', img=E_+'t-cacao.png', rough=.4))
    cv = tour('cv', arrondi([(0, H+.2), (r+.012, H+.2), (r+.02, H+.075), (r, H+.075)], .02), mat('cv', '#C6281C', .35, coat=.4))
    return groupe([c, et, cv], pos, (0, 0, rot))
def sachet(pos=(0, 0, 0), rot=0, incl=.06):
    w, h, n, k = 1.05, 1.47, 90, 126
    def face(s):
        v = []; uv = []
        for j in range(k+1):
            for i in range(n+1):
                a, b = 2*i/n-1, 2*j/k-1
                g = max(0, 1-abs(a)**2.6)**.62 * max(0, 1-(abs(b)/.9)**3.2 if abs(b) < .9 else 0)**.62
                pli = .012*math.sin(a*17+b*3)*max(0, abs(b)-.45)*(1-abs(a)**6) + .007*math.sin(b*23+a*5)*max(0, abs(a)-.5)
                sertis = .004*math.sin(j*2.1) if abs(b) > .92 else 0
                x = a*w/2*(1-.055*g*0-.05*(1-abs(b)**2)*.9); v.append((x, s*(-.2*g-pli-.004)+sertis, (b+1)*h/2)); uv.append((i/n, j/k))
        f = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)]
        return v, (f if s > 0 else [t[::-1] for t in f]), uv
    o = objet('av', *face(1)[:2], mat('film', img=E_+'t-plantain.png', rough=.3, coat=.35), face(1)[2])
    d = objet('ar', *face(-1)[:2], mat('dos', '#1F5B34', .3, coat=.35), face(-1)[2])
    return groupe([o, d], pos, (-incl, 0, rot))
def seul(f, nom, h, w=1100, H=1400, **k):
    def s():
        f(**k); sol(); studio(1.25); camera((0, -6.2, h*.5+.55), (0, 0, h*.49), 100 if h > 1.45 else 105); rendre(nom, w, H)
    return s
def gamme():
    sachet((-1.12, .12, 0), .16, .08); pot((-.2, -.18, 0), .05); boite_ronde((.66, .1, 0), -.1); bouteille((1.34, -.12, 0), -.16)
    sol(); studio(1.35); camera((0, -7.4, 1.4), (.03, 0, .72), 71); rendre('t-gamme', 2000, 1200)
def serie():
    """Pots empilés, pour la couverture."""
    for x in (-.86, 0, .86): pot((x, 0, 0), x*.12)
    for x in (-.43, .43): pot((x, .02, 1.415), -x*.2)
    sol(); studio(1.7); camera((0, -8.4, 1.6), (0, 0, 1.32), 86); rendre('t-pots', 1700, 1700)
lancer({'t-arachide': seul(pot, 't-arachide', 1.41, rot=.04), 't-piment': seul(bouteille, 't-piment', 1.62), 't-cacao': seul(boite_ronde, 't-cacao', 1.4), 't-plantain': seul(sachet, 't-plantain', 1.47, rot=.12), 't-gamme': gamme, 't-pots': serie})
