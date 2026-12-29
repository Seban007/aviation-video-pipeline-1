# usage: fl.py "query" tag [licenses]   -> dl/tag.fl.json + dl/tag.fl.jpg contact sheet
import sys, re, json, time, io, urllib.request, urllib.parse
from PIL import Image, ImageDraw
D='/tmp/claude-0/s/068610786061/scratchpad/jets/dl'
UA={"User-Agent":"Mozilla/5.0 (X11; Linux x86_64) EightJetsVideo/1.0"}
LIC={4:'CC BY 2.0',5:'CC BY-SA 2.0',7:'No known copyright restrictions',8:'United States Government Work',9:'CC0 1.0',10:'Public Domain Mark 1.0'}
q,tag=sys.argv[1],sys.argv[2]; lic=sys.argv[3] if len(sys.argv)>3 else '4,7,8,9,10'
url='https://www.flickr.com/search/?'+urllib.parse.urlencode({'text':q,'license':lic,'sort':'relevance'})
h=urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=40).read().decode('utf8','replace')
out=[]
for m in re.finditer(r'\{"_flickrModelRegistry":"photo-lite-models",(.*?)"exportMetaType":"pojo"\},"modelExport', h):
    pass
# robust: find each photo-lite-models object by brace matching
i=0
while True:
    i=h.find('{"_flickrModelRegistry":"photo-lite-models"',i)
    if i<0: break
    d=0;j=i
    while True:
        ch=h[j]
        if ch=='{': d+=1
        elif ch=='}':
            d-=1
            if d==0: break
        j+=1
    try:
        o=json.loads(h[i:j+1]); 
        sz=o['sizes']['data']; best=None
        for k in ('k','h','b','c','z'):
            if k in sz: best=(k,sz[k]['data']); break
        pid=re.search(r'/(\d+)_',sz['q']['data']['url']).group(1)
        if o.get('license') in LIC:
            out.append(dict(id=pid,title=o.get('title',''),owner=o.get('realname') or o.get('username'),alias=o.get('pathAlias') or o.get('ownerNsid'),
                lic=o['license'],license=LIC[o['license']],url='https:'+best[1]['url'],w=best[1]['width'],h=best[1]['height'],thumb='https:'+sz['q']['data']['url'].replace('_q.','_n.') if 'n' not in sz else 'https:'+sz['n']['data']['url'],
                page=f"https://www.flickr.com/photos/{o.get('pathAlias') or o.get('ownerNsid')}/{pid}"))
    except Exception as e: pass
    i=j
seen=set(); out=[o for o in out if not (o['id'] in seen or seen.add(o['id']))][:30]
json.dump(out,open(f'{D}/{tag}.fl.json','w'),indent=1)
ims=[]
for n,o in enumerate(out):
    try: im=Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(o['thumb'],headers=UA),timeout=30).read())).convert('RGB'); im.thumbnail((240,170))
    except Exception: im=Image.new('RGB',(240,170),'grey')
    c=Image.new('RGB',(250,215),'white'); c.paste(im,(5,30)); dr=ImageDraw.Draw(c)
    dr.text((3,2),f"{n} L{o['lic']} {o['w']}px {str(o['owner'])[:18]}",fill='red'); dr.text((3,15),o['title'][:38],fill='blue'); ims.append(c)
if ims:
    cols=6; sh=Image.new('RGB',(250*cols,215*((len(ims)+cols-1)//cols)),'white')
    for n,im in enumerate(ims): sh.paste(im,((n%cols)*250,(n//cols)*215))
    sh.save(f'{D}/{tag}.fl.jpg',quality=85)
print(tag,len(out))
