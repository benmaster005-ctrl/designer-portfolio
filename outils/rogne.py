"""Inscrit les zones de rogne (TrimBox) et de fond perdu (BleedBox) dans les PDF du dossier impression/.
À lancer après outils/supports.mjs --impression. Nécessite : pip install pypdf"""
import glob, os
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject
MM = 72 / 25.4
for f in sorted(glob.glob(os.path.join(os.path.dirname(__file__), '..', 'impression', '*.pdf'))):
    w = PdfWriter(clone_from=PdfReader(f))
    for p in w.pages:
        L, H = float(p.mediabox.width), float(p.mediabox.height)
        zone = lambda m: RectangleObject([m*MM, m*MM, L - m*MM, H - m*MM])
        p.bleedbox = zone(5); p.trimbox = zone(8)   # 5 mm de repères, puis 3 mm de fond perdu
    w.write(f)
