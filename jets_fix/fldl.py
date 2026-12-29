import json,sys,urllib.request,time,os
from PIL import Image
J='/tmp/claude-0/s/068610786061/scratchpad/jets'; DL='/tmp/claude-0/s/068610786061/scratchpad/types/dl'; UA={"User-Agent":"Mozilla/5.0 Video/1.0"}
cred=json.load(open(J+'/credits.json')) if os.path.exists(J+'/credits.json') else {}
for line in open(J+'/flpicks.txt'):
    tag,idx,key=line.split(); o=json.load(open(f'{DL}/{tag}.fl.json'))[int(idx)]
    if os.path.exists(f'{J}/img/{key}.jpg'): continue
    big=o['url'].rsplit('_',1)[0]+'_b.jpg'
    for u in (big,o['url']):
        try:
            d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
            open(f'{J}/img/{key}.jpg','wb').write(d); im=Image.open(f'{J}/img/{key}.jpg'); print(key,im.size,o['license']); break
        except Exception as e: print(' fail',key,u[-30:],e)
    cred[key]=dict(source='Flickr',title=o['title'],author=o['owner'],license=o['license'],url=o['page'])
    time.sleep(1)
json.dump(cred,open(J+'/credits.json','w'),indent=1)
