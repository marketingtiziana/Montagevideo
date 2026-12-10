"""Shorts tirés de « Comment choisir ton pays d'expatriation en 2027 » (rush 260806, mêmes coupes que la vidéo longue v3).
Temps en secondes SOURCE (base de la vidéo longue : build/edl.json, words_flat.json). Les cartes B-roll reprennent
les formulations vérifiées et les nuances de la vidéo longue (aucune donnée nouvelle).
kw : mots / expressions affichés en CAPITALES grasses dans les sous-titres."""
TITLE = "Comment choisir ton pays d'expatriation en *2027*"

SHORTS = [
 dict(id='s01_meilleur_pays', src=(957.4, 992.1),
      title="« C'est quoi le meilleur pays pour s'expatrier ? »",
      kw=['meilleur pays', 'mauvaise question', 'pire cauchemar', 'épuisés', 'classement', 'mieux'],
      cards=[
        dict(tpl='chat', src=(957.4, 961.06), who='Message · abonné', initial='M',
             msgs=[("Tiziana, c'est quoi le *meilleur pays* pour s'expatrier ? 🤔", 957.7, 'l')]),
        dict(tpl='contrast', src=(965.6, 969.8),
             a=('Sur le papier', 'Le *meilleur* pays', 966.0, True), b=('Dans la vraie vie', 'Ton *pire cauchemar*', 968.4, False)),
        dict(tpl='note', src=(972.6, 978.1), title='Le pays « parfait »', pix='star',
             items=[("*0 %* d'impôt", 974.6, 'ok'), ('Deux ans plus tard…', 976.9, 'small')]),
        dict(tpl='notifs', src=(980.2, 986.2), date='deux ans plus tard',
             notifs=[('Ma Banque', 'Compte *bloqué*', 'Opérations suspendues sur votre compte.', 980.3, 'no'),
                     ('Actualités', 'Loi fiscale *modifiée*', 'Nouvelles règles applicables du jour au lendemain.', 982.5, 'no')]),
      ]),
]
