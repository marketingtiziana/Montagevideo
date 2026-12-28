# Construit les "info" Metricool des shorts du 26/12/2026 (file d'attente 2 shorts/jour, 08:00 et 18:00 Europe/Madrid).
# Usage : python3 metricool14.py <clé> <A|B> <AAAA-MM-JJTHH:MM:SS> <yt:0|1> <url_video>
import json,os,sys
k,brand,dt,yt,url=sys.argv[1:6]
p=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../output/short_quotidien/2026-12-26/posts14.json')))[k]
i=dict(autoPublish=True,draft=False,text=p['text'],media=[url],publicationDate=dict(dateTime=dt,timezone='Europe/Madrid'))
if brand=='A':
    i['providers']=[{'network':'instagram'},{'network':'linkedin'}]
    i['instagramData']={'type':'TRIAL_REEL','showReelOnFeed':False}; i['linkedinData']={'type':'post'}
else:
    i['providers']=[{'network':'tiktok'}]+([{'network':'youtube'}] if yt=='1' else [])
    i['tiktokData']={'privacyOption':'PUBLIC_TO_EVERYONE','title':p['tiktok_title'],'isAigc':True}
    if yt=='1': i['youtubeData']={'type':'short','title':p['yt_title'][:100],'privacy':'public','madeForKids':False,'category':'EDUCATION'}
print(json.dumps(i,ensure_ascii=False))
