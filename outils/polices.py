"""Télécharge les polices Google (licence OFL) en local et écrit src/fonts/fonts.css."""
import re, urllib.request, pathlib
D = pathlib.Path(__file__).parent.parent / 'src/fonts'
F = ['Sofia+Sans+Extra+Condensed:wght@400..900','Sofia+Sans:wght@400..800','Red+Hat+Display:wght@400..900',
 'Sora:wght@300..800','Caprasimo','Figtree:wght@400..800','Jost:wght@300..700',
 'Barlow+Condensed:wght@500;600;700','Barlow:wght@400;500;600;700','Lexend:wght@300..800']
UA = {'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA)).read()
out = []
for f in F:
    css = get(f'https://fonts.googleapis.com/css2?family={f}&display=swap').decode()
    for sub, bloc in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})', css, re.S):
        if sub not in ('latin', 'latin-ext'): continue
        url = re.search(r'url\((.*?)\)', bloc)[1]
        w = re.search(r'font-weight: ([\d ]+)', bloc)[1].replace(' ', '-')
        nom = f"{f.split(':')[0].replace('+','')}-{w}-{sub}.woff2"
        if not (D/nom).exists(): (D/nom).write_bytes(get(url))
        out.append(bloc.replace(url, nom))
(D/'fonts.css').write_text('\n'.join(out))
print(len(out), 'fichiers')
