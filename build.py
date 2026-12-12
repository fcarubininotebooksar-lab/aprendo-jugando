# Arma index.html desde src/index.src.html pasando el JS a una versión que entienden iPads viejos (Safari 11+).
import re,subprocess,sys
ESB=sys.argv[1] if len(sys.argv)>1 else 'esbuild'
s=open('src/index.src.html').read()
a=s.index('<script>\n{')+len('<script>');b=s.index('</script>',a)
js=subprocess.run([ESB,'--loader=js','--target=safari11','--charset=utf8'],input=s[a:b].encode(),capture_output=True,check=True).stdout.decode()
err='''<script>window.onerror=function(m,u,l,c){var d=document.createElement('div');d.style.cssText='position:fixed;left:0;right:0;bottom:0;background:#fff;color:#c00;font:16px sans-serif;padding:12px;z-index:99';d.textContent='Error: '+m+' (línea '+l+':'+c+'). Mandale una foto de esto a Fede.';document.body.appendChild(d)};</script>
<script>'''
open('index.html','w').write(s[:a-len('<script>')]+err+js+s[b:])
print('ok',len(js))
