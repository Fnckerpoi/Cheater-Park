import urllib.request, re, html, sys, io
from html.parser import HTMLParser
sys.stdout.reconfigure(encoding='utf-8')
class T(HTMLParser):
    def __init__(self):
        super().__init__(); self.skip=0; self.out=[]
    def handle_starttag(self,tag,attrs):
        if tag in ('style','script'): self.skip+=1
        if tag in ('p','div','li','h1','h2','h3','h4','tr','pre','br','section','table'): self.out.append('\n')
        if tag in ('td','th'): self.out.append(' | ')
    def handle_endtag(self,tag):
        if tag in ('style','script'): self.skip=max(0,self.skip-1)
    def handle_data(self,d):
        if not self.skip: self.out.append(d)
url=sys.argv[1]; dest=sys.argv[2]
req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
raw=urllib.request.urlopen(req,timeout=60).read().decode('utf-8')
p=T(); p.feed(raw)
txt=''.join(p.out)
txt=re.sub(r'[ \t]+',' ',txt)
txt=re.sub(r'\n\s*\n+','\n',txt)
open(dest,'w',encoding='utf-8').write(txt)
print('saved',dest,len(txt))