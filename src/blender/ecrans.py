import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
def portable(img, pos=(0, 0, 0), rot=0, ouv=.3):
    al = mat('alu', '#c9c5d0', .3, .9); n = mat('n', '#0c0911', .35); t = mat('t', '#1d1826', .6); W, D = 2.16, 1.46
    o = [boite('base', (W, D, .05), al, (0, 0, .03), .02), boite('creux', (1.86, .66, .004), t, (0, .2, .055), .002), boite('pave', (.72, .44, .003), mat('p', '#bdb8c6', .28, .9), (0, -.44, .055), .001)]
    for r in range(5):
        k = 14 if r < 4 else 9
        for i in range(k):
            w = 1.8/k*(1 if r < 4 else 1); o.append(boite('k', (w-.018, .1, .012), n, (-.9+w*(i+.5), .44-r*.122, .062), .004, seg=2))
    e = [boite('capot', (W, .03, 1.4), al, (0, .015, .7), .012), plan('cadre', W-.02, 1.38, n, (0, -.0015, .7), coin=.03), plan('ecr', 2.04, 1.275, mat('e', img=img, emis=.95), (0, -.003, .71))]
    o.append(groupe(e, (0, D/2, .05), (-ouv, 0, 0))); return groupe(o, pos, (0, 0, rot))
def telephone(img, pos=(0, 0, 0), rot=(0, 0, 0), h=1.2):
    w = h*390/844; c = plan('c', w+.055, h+.055, mat('cc', '#17111f', .3, .7), (0, .0305, 0), coin=.085)
    k = c.modifiers.new('s', 'SOLIDIFY'); k.thickness = .06; k.offset = 1 if False else -1
    f = plan('v', w+.04, h+.04, mat('vv', '#050308', .1), (0, -.0305, 0), coin=.075); e = plan('e', w, h, mat('e'+img, img=img, emis=.95), (0, -.032, 0), coin=.062)
    r = boite('r', (.13, .002, .035), mat('n', '#050308', .2), (0, -.033, h/2-.05), 0); return groupe([c, f, e, r], pos, rot)
def duo():
    portable('ecrans/k-bord.png', (-.2, 0, 0), .16); telephone('ecrans/k-m-stock.png', (1.12, -.86, .635), (-.16, 0, -.18))
    sol(); studio(1.5); camera((.35, -7.6, 2.0), (.06, 0, .66), 82); rendre('k-duo', 2000, 1400)
def ordi():
    portable('ecrans/k-facture.png', (0, 0, 0), -.32); sol(); studio(1.4); camera((-.6, -7, 2.1), (0, 0, .62), 82); rendre('k-portable', 1800, 1300)
def tel():
    telephone('ecrans/k-m-vente.png', (-.36, 0, .98), (-.05, .1, .34), 1.8); telephone('ecrans/k-m-stock.png', (.52, .3, .98), (-.05, .1, .34), 1.8)
    bpy.context.scene.render.film_transparent = True; studio(1.6); camera((0, -8, 1.3), (.06, 0, .98), 98); rendre('k-telephones', 1500, 1500)
def boitier():
    b = mat('blanc', '#f1f4f2', .35, coat=.5); p = mat('pet', '#00393B', .4, coat=.4)
    boite('socle', (1.0, .5, .07), p, (0, 0, .035), .03, seg=8); boite('corps', (1.34, .22, 1.42), b, (0, 0, .78), .105, seg=12)
    for i, (r, z) in enumerate(((.13, 0), (.23, 0), (.33, 0))):
        v = []; n = 60
        for k in range(n+1):
            a = math.pi/2 + math.radians(270)*k/n
            for q in (r-.022, r+.022): v.append((q*math.cos(a), -.1115, .95+q*math.sin(a)))
        if i: objet('a', v, [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(n)], p, None, False)
    d = tour('pt', [(0, .002), (.055, .002)], mat('co', '#FF5470', emis=1.2)); d.rotation_euler = (math.pi/2, 0, 0); d.location = (.24, -.111, 1.19)
    for i in range(4): boite('led', (.035, .004, .035), mat('l', '#2BD6A4', emis=1.8 if i < 3 else .3), (-.15+i*.1, -.111, .32), .0)
    sol(); studio(1.4); camera((2.1, -6.4, 1.9), (0, 0, .72), 95); rendre('o-boitier', 1400, 1400)
lancer({'k-duo': duo, 'k-portable': ordi, 'k-telephones': tel, 'o-boitier': boitier})
