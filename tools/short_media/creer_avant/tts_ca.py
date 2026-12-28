import json,urllib.request,os,sys
L=["Entrepreneur français : tu peux créer ta société à l'étranger avant même de partir.",
"Mais tant que tu vis en France, c'est la France qui encaisse.",
"Le fisc regarde trois choses : où tu vis, où tu travailles, où sont tes intérêts économiques.",
"Et il suffit d'une seule pour rester résident français.",
"Tant que tu travailles depuis la France, ce que ta société encaisse pour ton travail peut être imposé directement à ton nom.",
"C'est l'article cent cinquante-cinq A du Code général des impôts.",
"Et ton compte bancaire à l'étranger se déclare chaque année.",
"Sinon, c'est mille cinq cents euros d'amende, par compte.",
"Alors oui, crée ta structure maintenant.",
"Prépare ta banque, tes clients, ton pays.",
"Mais elle encaisse pour toi le jour où tu pars vraiment.",
"Tu veux le bon timing pour ton projet ? Audit offert, lien en bio."]
D=sys.argv[1]
ST=dict(stability=0.45,similarity_boost=0.75,style=0.25,use_speaker_boost=True,speed=1.18)
for i,t in enumerate(L):
    o=f"{D}/s{i+1:02d}.mp3"
    if os.path.exists(o): continue
    b=dict(text=t,model_id="eleven_multilingual_v2",voice_settings=ST,previous_text=L[i-1] if i else None,next_text=L[i+1] if i+1<len(L) else None)
    r=urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/yG4Uc56cLYQyZFnWaYv2?output_format=mp3_44100_192",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","xi-api-key":"proxy-injected"})
    open(o,"wb").write(urllib.request.urlopen(r,timeout=120).read()); print(o,flush=True)
