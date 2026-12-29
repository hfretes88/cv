import subprocess, sys
from plantillas import *
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for lang in ("es","en"):
    for tipo,fn in (("",diseno),("_ATS",ats)):
        h=f"out/{lang}{tipo}.html"; open(h,"w").write(fn(lang))
        subprocess.run([CH,"--headless=new","--disable-gpu","--no-pdf-header-footer",f"--print-to-pdf=out/{lang}{tipo}.pdf",h],capture_output=True)
