#!/usr/bin/env python3
"""Build all numbered tutorials from Markdown. Requires pandoc, XeLaTeX, PyYAML."""
import re, subprocess, tempfile, zipfile, shutil
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/pdf/tutorials'
config=yaml.safe_load((ROOT/'_config.yml').read_text())
base=config['url'].rstrip('/')+config['baseurl'].rstrip('/')
rows=[]
for p in (ROOT/'tutorials').rglob('*.md'):
    raw=p.read_text(encoding='utf-8-sig'); parts=raw.split('---',2)
    if len(parts)!=3: continue
    meta=yaml.safe_load(parts[1]); title=meta.get('title','')
    if meta.get('parent')=='Tutorials' and re.match(r'^T\d+\s',title) and not meta.get('nav_exclude'):
        rows.append((int(re.match(r'T(\d+)',title)[1]),p,title,parts[2]))
rows.sort(); assert [r[0] for r in rows]==list(range(1,23)), 'Expected T1–T22'
OUT.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    tmp=Path(tmp)
    header=tmp/'header.tex'; header.write_text(r'''\usepackage{fancyhdr}
\usepackage{fvextra}
\DefineVerbatimEnvironment{Highlighting}{Verbatim}{breaklines,breakanywhere,commandchars=\\\{\}}
\fvset{breaklines=true,breakanywhere=true}
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small HWN | Robotik \& KI}
\fancyhead[R]{\small MobiController Docs}
\fancyfoot[R]{\thepage}
\setlength{\headheight}{15pt}
\usepackage{graphicx}
\setkeys{Gin}{width=\linewidth,height=.36\textheight,keepaspectratio}
''')
    for n,p,title,body in rows:
        body=re.sub(r'^.*<!-- pdf-download -->.*\n?', '',body,flags=re.M)
        body=re.sub(r'^## Inhalt\s*\n\{:[^\n]*\}\s*\n1\. TOC\s*\n\{:toc\}\s*\n','',body,flags=re.M)
        body=re.sub(r'^\{:[^\n]*\}\s*\n','',body,flags=re.M)
        body=re.sub(r'\{:[^\n}]*\}','',body)
        # Resolve local images to filesystem; all other Liquid links to published site.
        body=re.sub(r'(!\[[^\]]*\]\()\{\{\s*[\'\"](/[^\'\"]+)[\'\"]\s*\|\s*relative_url\s*\}\}',lambda m:m[1]+str(ROOT/m[2].lstrip('/')),body)
        body=re.sub(r'\{\{\s*[\'\"](/[^\'\"]+)[\'\"]\s*\|\s*relative_url\s*\}\}',lambda m:base+m[1],body)
        body=re.sub(r'\$\$([^\n$]+)\$\$',r'$\1$',body)
        body=re.sub(r'(?m)(^!\[[^\n]+\n)(?=!\[)',r'\1\n',body)
        md=tmp/'source.md'; md.write_text(body,encoding='utf-8')
        target=OUT/f'T{n:02d}.pdf'
        subprocess.run(['pandoc',str(md),'-f','markdown+tex_math_dollars','--pdf-engine=xelatex','-V','geometry:margin=22mm','-V','papersize:a4','-V','fontsize=10pt','-V','mainfont=DejaVu Sans','-V','monofont=DejaVu Sans Mono','-V','colorlinks=true','-V','linkcolor=blue','-V','urlcolor=blue','-H',str(header),'--metadata',f'title-meta={title}','-o',str(target)],cwd=ROOT,check=True)
        print(target.name,flush=True)
with zipfile.ZipFile(OUT/'Tutorials-T1-T22.zip','w',zipfile.ZIP_DEFLATED) as z:
    for n,*_ in rows: z.write(OUT/f'T{n:02d}.pdf',f'T{n:02d}.pdf')
