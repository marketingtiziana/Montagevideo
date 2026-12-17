import json,urllib.request,subprocess,os,sys
D=sys.argv[1]
L=["Votre plateforme crypto renseigne désormais le fisc sur vous.",
"Depuis le premier janvier deux mille vingt-six, c'est la règle dans toute l'Union : la directive DAC huit.",
"Elle collecte votre nom, votre adresse, votre numéro fiscal, vos date et lieu de naissance.",
"Puis, crypto par crypto, le total de vos achats, ventes, échanges et transferts.",
"En France, elle déclare tout au plus tard le quinze juin deux mille vingt-sept.",
"Puis les pays de l'Union se les échangent.",
"Et ça dépasse l'Europe : soixante-dix-neuf juridictions se sont engagées à l'OCDE, dont les Émirats arabes unis, pour deux mille vingt-huit.",
"Il y a une condition.",
"Sans vos informations fiscales après deux rappels, la plateforme doit bloquer vos transactions, au plus tôt après soixante jours.",
"Un entrepreneur du digital payé en crypto verra donc ces montants remonter à l'administration.",
"Pour un particulier, une plus-value crypto, c'est trente et un virgule quatre pour cent au prélèvement forfaitaire.",
"Et un compte crypto à l'étranger non déclaré, sept cent cinquante euros d'amende par compte.",
"Vos chiffres et ceux de votre plateforme raconteront-ils la même histoire ?"]
ST=dict(stability=0.55,similarity_boost=0.75,style=0.1,use_speaker_boost=True)
for i,t in enumerate(L):
    o=f"{D}/s{i+1:02d}.mp3"
    if os.path.exists(o): continue
    b=dict(text=t,model_id="eleven_multilingual_v2",voice_settings=ST,previous_text=L[i-1] if i else None,next_text=L[i+1] if i+1<len(L) else None)
    r=urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/yG4Uc56cLYQyZFnWaYv2?output_format=mp3_44100_192",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","xi-api-key":"proxy-injected"})
    open(o,"wb").write(urllib.request.urlopen(r,timeout=120).read()); print(o,flush=True)
