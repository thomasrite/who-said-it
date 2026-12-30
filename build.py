"""Pack page.html and its fonts into index.html: python build.py"""
import base64
from pathlib import Path
R=Path(__file__).parent; s=(R/'page.html').read_text(encoding='utf8')
for k,f in (('SANS','DMSans_700Bold.ttf'),('SERIF','Fraunces_700Bold_Italic.ttf'),('MONO','DMMono_400Regular.ttf')):
    s=s.replace('{{'+k+'}}',base64.b64encode((R/'assets'/f).read_bytes()).decode())
(R/'index.html').write_text(s,encoding='utf8')
