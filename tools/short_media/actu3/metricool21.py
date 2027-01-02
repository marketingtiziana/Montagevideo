# Construit les "info" Metricool des shorts du 02/01/2027 (file d'attente 2 shorts/jour, 08:00 et 18:00 Europe/Madrid).
# Usage : python3 metricool21.py <clé> <A|T|Y> <AAAA-MM-JJTHH:MM:SS> <url_video>
# A = Instagram Trial Reel + LinkedIn (8375886) ; T = TikTok seul ; Y = YouTube seul, à 09:30 (5046173). Sans validation.
import json,os,sys
k,brand,dt,url=sys.argv[1:5]
p=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../output/short_quotidien/2027-01-02/posts21.json')))[k]
i=dict(autoPublish=True,draft=False,text=p['text'],media=[url],publicationDate=dict(dateTime=dt,timezone='Europe/Madrid'))
if brand=='A':
    i['providers']=[{'network':'instagram'},{'network':'linkedin'}]
    i['instagramData']={'type':'TRIAL_REEL','showReelOnFeed':False}; i['linkedinData']={'type':'post'}
elif brand=='T':
    i['providers']=[{'network':'tiktok'}]
    i['tiktokData']={'privacyOption':'PUBLIC_TO_EVERYONE','title':p['tiktok_title'],'isAigc':True}
else:
    i['providers']=[{'network':'youtube'}]
    i['youtubeData']={'type':'short','title':p['yt_title'][:100],'privacy':'public','madeForKids':False,'category':'EDUCATION'}
print(json.dumps(i,ensure_ascii=False))
