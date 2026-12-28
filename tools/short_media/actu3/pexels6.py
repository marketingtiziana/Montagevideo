# Recherche Pexels (clé injectée par le proxy). Usage : python3 pexels6.py "requête" [n]
import json,sys,urllib.request,urllib.parse
q=sys.argv[1]; n=int(sys.argv[2]) if len(sys.argv)>2 else 8
u="https://api.pexels.com/v1/search?"+urllib.parse.urlencode(dict(query=q,per_page=n,orientation="portrait"))
r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"Authorization":"proxy-injected","User-Agent":"Mozilla/5.0"}),timeout=30))
for p in r["photos"]: print(p["id"],p["photographer"],"|",p["alt"][:70],"|",p["src"]["large2x"])
