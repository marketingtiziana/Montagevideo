# Voix Kael (ElevenLabs) pour les 3 shorts actu ; une ligne = un plan. Usage : python3 tts3.py <dossier_sortie>
import json,urllib.request,os,sys
D=sys.argv[1]
S={
'bq':["Tu vis à l'étranger ? Ta banque française peut fermer ton compte.",
 "Une consultation officielle a interrogé onze mille cinq cent cinquante-sept Français de l'étranger.",
 "Vingt-quatre pour cent disent avoir vu leur compte français fermé.",
 "Et parmi eux, vingt-neuf pour cent n'ont même pas été prévenus.",
 "Pourtant, aucune règle n'impose de fermer un compte juste parce que tu vis à l'étranger.",
 "Le vrai piège : si ta banque n'obtient pas tes informations à jour, elle doit clôturer.",
 "Soixante-dix-neuf pour cent ne connaissent pas le droit au compte, auprès de la Banque de France.",
 "Dès le premier juillet deux mille vingt-sept, les banques s'engagent à indiquer tes recours dans chaque courrier de clôture.",
 "Mets tes infos à jour, et garde toujours une deuxième banque."],
'carf':["Dubaï, la Suisse, Singapour : tes données crypto vont circuler entre fiscs dès deux mille vingt-huit.",
 "Le quinze décembre, l'OCDE a mis à jour sa liste.",
 "Soixante-dix-neuf pays et territoires s'engagent à échanger les données des comptes crypto.",
 "Quarante-six dès deux mille vingt-sept, dont la France, l'Espagne et le Portugal.",
 "Vingt-sept en deux mille vingt-huit, dont les Émirats, la Suisse et Singapour.",
 "Et même les États-Unis, en deux mille vingt-neuf.",
 "Les plateformes transmettent ton nom, ton numéro fiscal et tes opérations.",
 "Résident fiscal en France ? Un compte crypto à l'étranger non déclaré, c'est sept cent cinquante euros d'amende par compte.",
 "Mets tes déclarations à jour avant que les données arrivent."],
'cpt':["Un compte à l'étranger oublié dans ta déclaration ? C'est mille cinq cents euros d'amende.",
 "Si tu es résident fiscal en France, tu dois déclarer chaque compte ouvert à l'étranger.",
 "Même s'il est rattaché à un compte français, ou fermé dans l'année.",
 "Ça se fait avec le formulaire trois mille neuf cent seize, en même temps que ta déclaration de revenus.",
 "Un compte oublié, c'est mille cinq cents euros. Dix mille euros si le pays n'a pas de convention d'échange avec la France.",
 "Pour un compte crypto à l'étranger, c'est sept cent cinquante euros.",
 "Seule exception : un compte de paiement en ligne, lié à ton compte français, qui encaisse moins de dix mille euros par an.",
 "Fais la liste de tes comptes avant ta déclaration deux mille vingt-sept."]}
ST=dict(stability=0.5,similarity_boost=0.75,style=0.15,use_speaker_boost=True,speed=1.12)
for k,L in S.items():
    os.makedirs(f"{D}/{k}",exist_ok=True)
    for i,t in enumerate(L):
        o=f"{D}/{k}/s{i+1:02d}.mp3"
        if os.path.exists(o): continue
        b=dict(text=t,model_id="eleven_multilingual_v2",voice_settings=ST,previous_text=L[i-1] if i else None,next_text=L[i+1] if i+1<len(L) else None)
        r=urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/yG4Uc56cLYQyZFnWaYv2?output_format=mp3_44100_192",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","xi-api-key":"proxy-injected"})
        open(o,"wb").write(urllib.request.urlopen(r,timeout=120).read()); print(o,flush=True)
