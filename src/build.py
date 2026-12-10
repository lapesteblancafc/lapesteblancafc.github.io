"""Arma ../index.html a partir de los datos.
Uso (desde esta carpeta):  python3 build.py
1) data.py genera seed.json y seed_logos.json
2) se inyectan en app.html y se escribe ../index.html
"""
import subprocess, sys, os
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
subprocess.run([sys.executable,'data.py'],check=True)
a=open('app.html').read()
s=open('seed.json').read().replace('</','<\\/'); l=open('seed_logos.json').read().replace('</','<\\/')
open('../index.html','w').write(a.replace('/*__SEED__*/null',s).replace('/*__LOGOS__*/null',l))
print('index.html listo')
