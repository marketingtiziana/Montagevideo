/* Dossiers de tournage de Tiziana : retranscription mot pour mot du document « Scripts de tournage · Tiziana » (Team Fynovates, 14 déc. 2026). */

export interface PlanTournage { temps: string; titre: string; quote: string; notes: string[] }
export interface DossierTournage { n: number; titre: string; dossier: string; duree: string; utiliseeSur: string; objectif: string; plans: PlanTournage[]; verifier: string[] }

export const dossiersTournage: DossierTournage[] = [
  {
    "n": 1,
    "titre": "VSL LLC",
    "dossier": "01-vsl-llc",
    "duree": "8 minutes",
    "utiliseeSur": "page VSL LLC, en haut de page, sous le titre",
    "objectif": "que la personne comprenne que la LLC n'est pas le problème, que tout se joue sur l'endroit d'où elle est dirigée, qu'elle se reconnaisse dans un des deux cas, et qu'elle réserve un appel pour savoir lequel.",
    "plans": [
      {
        "temps": "0:00 à 0:30",
        "titre": "Accroche · face caméra, tableau vide",
        "quote": "« Si tu as ouvert une LLC parce qu'on t'a dit que tu ne paierais plus d'impôts, reste avec moi huit minutes. Cette vidéo peut t'éviter un redressement. Je suis Tiziana, et avec l'équipe Fynovates, on a accompagné plus de 800 entrepreneurs sur ces questions depuis huit ans. »",
        "notes": [
          "Phrase 1 sans regarder l'iPad, posée, pas alarmiste.",
          "Une vraie pause après « redressement ».",
          "Sourire léger sur ta présentation : tu rassures."
        ]
      },
      {
        "temps": "0:30 à 2:00",
        "titre": "Tension · plein écran tableau",
        "quote": "« Je vais te dire une chose que beaucoup de vendeurs de LLC ne disent pas. La LLC n'est pas le problème. C'est une structure parfaitement légale. Le problème, c'est l'endroit d'où tu la diriges. Je trace deux zones : à gauche l'étranger, à droite la France. Garde-les en tête, tout va se jouer là. »",
        "notes": [
          "Trace les deux grands rectangles en pointillés pendant que tu parles.",
          "Écris ÉTRANGER en gris, FRANCE en navy, en capitales.",
          "Appuie sur « l'endroit d'où tu la diriges » : c'est la phrase clé de toute la vidéo."
        ]
      },
      {
        "temps": "2:00 à 3:30",
        "titre": "Explication 1 : la LLC est transparente · plein écran tableau",
        "quote": "« Côté étranger, je pose ta LLC. Sur le papier, elle est aux États-Unis. Mais dans la plupart des cas, une LLC à associé unique est transparente : elle ne paie pas d'impôt à ta place. C'est toi qui es imposé. Et toi, tu vis où ? Si tu vis en France, je te mets ici. Et la flèche part de la LLC, vers toi. »",
        "notes": [
          "Dessine « Ta LLC » dans la zone étranger, écris « sur le papier » en dessous.",
          "Dessine « Toi » dans la zone France.",
          "Trace la flèche de gauche à droite et écris « transparente » dessous."
        ]
      },
      {
        "temps": "3:30 à 5:00",
        "titre": "Explication 2 : la direction effective · plein écran tableau",
        "quote": "« La question que se pose l'administration, ce n'est pas : où est immatriculée ta société ? C'est : où sont prises les décisions ? Où tu signes tes contrats, où tu parles à tes clients, où tu gères ton compte. Si tout ça se passe depuis ton bureau à Lyon ou à Bordeaux, alors pour le fisc, le cœur de ton activité est en France. Je l'entoure en or. Et j'écris : le fisc regarde ici. »",
        "notes": [
          "Grand cercle or autour de « Toi », trace-le lentement.",
          "Écris « où tu décides » dans le cercle.",
          "Écris « le fisc regarde ici » en rouge, juste en dessous."
        ]
      },
      {
        "temps": "5:00 à 6:15",
        "titre": "Explication 3 : le piège américain · plein écran tableau",
        "quote": "« Et il y a un deuxième piège, côté américain cette fois. Une LLC détenue par un non- résident américain doit déposer chaque année un formulaire, le 5472, avec une déclaration 1120 pro forma. Même si elle n'a rien facturé. L'oubli peut coûter 25 000 dollars de pénalité. Je ne te dis pas ça pour te faire peur. Je te le dis pour que tu le saches. »",
        "notes": [
          "Bandeau rouge en bas du tableau, sur toute la largeur.",
          "Écris « 25 000 $ » en gros.",
          "Ton plus lent sur « même si elle n'a rien facturé »."
        ]
      },
      {
        "temps": "6:15 à 7:00",
        "titre": "Explication 4 : tu es dans quel cas ? · plein écran tableau",
        "quote": "« Alors, tu es dans quel cas ? Si tu vis vraiment hors de France, que tes clients sont internationaux et que rien n'est piloté depuis la France, la LLC peut être un très bon outil. Coche verte. Si tu vis en France, ou que tu diriges tout depuis la France, c'est là qu'elle devient risquée. Croix rouge. »",
        "notes": [
          "Coche verte à gauche, croix rouge à droite, sous le bandeau.",
          "Laisse une seconde de silence après « croix rouge » : le spectateur se situe."
        ]
      },
      {
        "temps": "7:00 à 8:00",
        "titre": "Appel à l'action · face caméra, tableau complet en fond",
        "quote": "« Si tu te reconnais dans la croix rouge, ou si tu n'es pas sûr, réserve 30 minutes avec nous. C'est gratuit et sans engagement. On regarde ta situation et on te dit franchement si la LLC est faite pour toi. Si elle ne l'est pas, on te le dit aussi, et on te montre l'alternative. Le calendrier est juste sous cette vidéo. »",
        "notes": [
          "Regard caméra, sourire.",
          "Pointe vers le bas sur « juste sous cette vidéo ».",
          "Mot pour mot, c'est la phrase qui convertit."
        ]
      }
    ],
    "verifier": [
      "La formulation « dans la plupart des cas, transparente » : la qualification d'une LLC en France dépend de chaque situation.",
      "Le montant actuel de la pénalité pour un 5472 non déposé."
    ]
  },
  {
    "n": 2,
    "titre": "VSL Clôture LLC",
    "dossier": "02-vsl-cloture-llc",
    "duree": "6 minutes",
    "utiliseeSur": "page VSL Clôture LLC, en haut de page",
    "objectif": "créer une urgence réelle autour du 15 avril, montrer qu'il y a deux côtés à déclarer, et déclencher l'appel avant le rush de mars.",
    "plans": [
      {
        "temps": "0:00 à 0:30",
        "titre": "Accroche · face caméra, tableau vide",
        "quote": "« Ta LLC n'a rien facturé cette année ? Tu dois quand même déclarer. Et l'oubli peut coûter 25 000 dollars. Dans cette vidéo, je te donne la checklist exacte qu'on applique sur chaque LLC qu'on clôture. »",
        "notes": [
          "Phrase 1 en question, regard direct.",
          "Pause après « 25 000 dollars »."
        ]
      },
      {
        "temps": "0:30 à 1:30",
        "titre": "Tension : la date qui ne bouge pas · plein écran tableau",
        "quote": "« Il y a une date que tu dois entourer : le 15 avril. C'est la date limite côté américain. Elle ne bouge pas, et la pénalité ne dépend pas de ton chiffre d'affaires. Alors on ne commence pas en avril. En janvier, on rassemble les relevés. En février, on rapproche les comptes. En mars, on prépare les formulaires. Et le 15 avril, tout est déposé. »",
        "notes": [
          "Trace la ligne de temps en haut du tableau, avec 4 points.",
          "Écris un mois sous chaque point au moment où tu le cites.",
          "Entoure « 15 avril » en or, deux fois."
        ]
      },
      {
        "temps": "1:30 à 2:30",
        "titre": "Explication 1 : côté USA · plein écran tableau",
        "quote": "« Côté américain, deux documents. Le formulaire 5472, et la déclaration 1120 pro forma qui l'accompagne. Le 5472 déclare les échanges entre toi et ta LLC : l'argent que tu y mets, et l'argent que tu en sors. »",
        "notes": [
          "Colonne de gauche, titre « CÔTÉ USA » en navy.",
          "Deux puces : 5472, 1120 pro forma."
        ]
      },
      {
        "temps": "2:30 à 3:30",
        "titre": "Explication 2 : côté France · plein écran tableau",
        "quote": "« Côté français, si tu es résident fiscal français : ta déclaration de revenus, et la déclaration de tes comptes ouverts à l'étranger, le formulaire 3916. Le compte de ta LLC peut être concerné. »",
        "notes": [
          "Colonne de droite, titre « CÔTÉ FRANCE » en or.",
          "Deux puces : déclaration de revenus, 3916."
        ]
      },
      {
        "temps": "3:30 à 4:15",
        "titre": "Explication 3 : la cohérence · plein écran tableau",
        "quote": "« Et voici le point que presque tout le monde rate. Les deux côtés doivent raconter la même histoire. Ce que tu déclares aux États-Unis doit être cohérent avec ce que tu déclares en France. Une incohérence d'un côté se voit de l'autre. »",
        "notes": [
          "Double flèche or entre les deux colonnes.",
          "Écris « cohérence » dessous.",
          "C'est le moment fort : ralentis."
        ]
      },
      {
        "temps": "4:15 à 5:00",
        "titre": "Explication 4 : garder ou fermer · plein écran tableau",
        "quote": "« Dernier point : c'est le bon moment pour te demander si tu gardes ta LLC. Trois questions. Est-ce qu'elle a encore une activité ? Est-ce qu'elle est cohérente avec ta résidence ? Est-ce que tu peux la tenir à jour chaque année ? Trois oui, tu la gardes. Un seul non, on en parle. »",
        "notes": [
          "Encadré en bas, titre « GARDER OU FERMER ? ».",
          "Écris les trois questions courtes, puis « 3 oui : tu gardes · 1 non : on en parle » en or."
        ]
      },
      {
        "temps": "5:00 à 6:00",
        "titre": "Appel à l'action · face caméra, tableau complet en fond",
        "quote": "« Si tu n'as jamais déposé ces formulaires, ou si tu as un doute sur une année passée, ne laisse pas traîner jusqu'en avril. Réserve ton appel maintenant, avant le rush de mars. En 30 minutes, on te dit exactement quoi déposer, et dans quel ordre. Le calendrier est juste sous cette vidéo. »",
        "notes": [
          "Regard caméra.",
          "Insiste sur « avant le rush de mars » : c'est l'urgence réelle."
        ]
      }
    ],
    "verifier": [
      "La date du 15 avril pour une LLC clôturant au 31 décembre.",
      "Le montant actuel de la pénalité 5472.",
      "Les cas où le compte de la LLC doit figurer sur le 3916."
    ]
  },
  {
    "n": 3,
    "titre": "VSL Comptes Bancaires 2027",
    "dossier": "03-vsl-comptes-bancaires-2027",
    "duree": "7 minutes",
    "utiliseeSur": "page VSL Comptes Bancaires 2027, en haut de page",
    "objectif": "faire comprendre qu'un compte gelé se prévient, donner une configuration simple à retenir, rappeler l'obligation de déclaration, et pousser vers l'appel pour vérifier sa configuration.",
    "plans": [
      {
        "temps": "0:00 à 0:30",
        "titre": "Accroche · face caméra, tableau vide",
        "quote": "« Tu peux avoir tout fait légalement, et te réveiller un matin avec un compte bloqué. Plus de paiements clients, plus de virements, pendant des semaines. Dans cette vidéo, je te montre comment l'éviter, et ce que tu dois déclarer en 2027. »",
        "notes": [
          "Ton concret, pas dramatique.",
          "Pause après « pendant des semaines »."
        ]
      },
      {
        "temps": "0:30 à 2:00",
        "titre": "Tension : les 3 signaux · plein écran tableau",
        "quote": "« Un compte n'est presque jamais gelé sans prévenir. Il y a trois signaux. Un : des flux incohérents avec l'activité que tu as déclarée à ta banque. Deux : des justificatifs absents le jour où la banque te les demande. Trois : un pays de résidence jamais mis à jour. »",
        "notes": [
          "Colonne de gauche : trois petits drapeaux rouges, un par signal.",
          "Écris chaque signal en quelques mots."
        ]
      },
      {
        "temps": "2:00 à 4:00",
        "titre": "Explication 1 : la configuration en 3 étages · plein écran tableau",
        "quote": "« La configuration qu'on recommande, c'est trois comptes avec trois rôles. Un compte d'activité, qui encaisse tes clients. Un compte de réserve, où tu mets de côté tes impôts et ta trésorerie. Et un compte personnel dans ton pays de résidence, qui reçoit ta rémunération. Quand chaque euro a un chemin clair, la banque n'a plus de question à te poser. »",
        "notes": [
          "Au centre : trois cadres empilés, reliés par des flèches vers le bas.",
          "Le compte de réserve en or : c'est celui que les gens oublient.",
          "Phrase finale mot pour mot."
        ]
      },
      {
        "temps": "4:00 à 5:15",
        "titre": "Explication 2 : ce qui se déclare · plein écran tableau",
        "quote": "« Côté fiscal, si tu es résident fiscal français, tu dois déclarer tes comptes ouverts, utilisés ou clos à l'étranger. Ça inclut les néobanques étrangères, et les comptes sur lesquels tu as une procuration. »",
        "notes": [
          "Colonne de droite, titre « À DÉCLARER » en rouge.",
          "Trois puces."
        ]
      },
      {
        "temps": "5:15 à 6:00",
        "titre": "Explication 3 : le coût d'un oubli · plein écran tableau",
        "quote": "« Et l'oubli coûte 1 500 euros par compte non déclaré, et davantage dans certains pays. Sur trois comptes, fais le calcul. »",
        "notes": [
          "Bandeau rouge en bas : « 1 500 € par compte non déclaré ».",
          "Laisse un silence après « fais le calcul »."
        ]
      },
      {
        "temps": "6:00 à 7:00",
        "titre": "Appel à l'action · face caméra, tableau complet en fond",
        "quote": "« Si tes comptes sont répartis entre plusieurs pays, ou si tu as déjà eu un blocage, réserve ton appel. En 30 minutes, on regarde ta configuration et on te dit ce qu'il faut ajuster, avant que ta banque ne te le demande. Le calendrier est juste sous cette vidéo. »",
        "notes": [
          "Regard caméra, pointe vers le bas à la fin."
        ]
      }
    ],
    "verifier": [
      "Le montant de l'amende pour un compte étranger non déclaré, et les cas où il est plus élevé.",
      "La liste exacte des comptes concernés par le 3916."
    ]
  },
  {
    "n": 4,
    "titre": "LP Simulateur",
    "dossier": "04-lp-simulateur",
    "duree": "3 min 30",
    "utiliseeSur": "landing Simulateur, bloc « Tu te reconnais ici ? » sous l'outil",
    "objectif": "expliquer que l'écart vient de la structure et pas du chiffre d'affaires, donner les 3 leviers, et pousser à valider l'estimation pendant un appel.",
    "plans": [
      {
        "temps": "0:00 à 0:20",
        "titre": "Accroche · face caméra",
        "quote": "« Tu ne paies pas trop d'impôts parce que tu gagnes trop. Tu paies trop parce que ta structure n'est plus adaptée à ce que tu gagnes. »",
        "notes": [
          "Mot pour mot. Pause entre les deux phrases."
        ]
      },
      {
        "temps": "0:20 à 0:50",
        "titre": "Tension · plein écran tableau",
        "quote": "« Prenons un exemple : 100 000 euros de chiffre d'affaires. La plupart des entrepreneurs ont choisi leur statut au lancement, quand ils faisaient le quart de ça. Et ils ne l'ont jamais réévalué. »",
        "notes": [
          "En haut : un cadre « 100 000 € de chiffre d'affaires »."
        ]
      },
      {
        "temps": "0:50 à 1:40",
        "titre": "Explication 1 : deux résultats · plein écran tableau",
        "quote": "« Avec le même chiffre, voilà ce qu'il te reste avec ta structure actuelle. Et voilà ce qu'il pourrait te rester avec une structure adaptée. Je ne te donne pas de chiffre exact, parce qu'il dépend de toi. Mais l'écart, lui, est bien réel. »",
        "notes": [
          "Deux barres horizontales : la première courte en rouge, la seconde plus longue en or.",
          "Dis bien « je ne te donne pas de chiffre exact » : c'est ce qui rend la vidéo crédible."
        ]
      },
      {
        "temps": "1:40 à 2:30",
        "titre": "Explication 2 : les 3 leviers · plein écran tableau",
        "quote": "« Trois leviers font cet écart. Ton statut. Ta rémunération : salaire, dividendes, ou les deux. Et ta résidence fiscale. On ne joue jamais sur un seul levier. C'est l'équilibre des trois qui compte. »",
        "notes": [
          "Trois curseurs côte à côte, un par levier."
        ]
      },
      {
        "temps": "2:30 à 3:00",
        "titre": "Explication 3 : ce que l'outil ne voit pas · plein écran tableau",
        "quote": "« Et le simulateur ne voit pas tout. Ta situation familiale, tes charges réelles, ton patrimoine, les conventions entre pays. Ça, on le regarde ensemble. »",
        "notes": [
          "Un grand point d'interrogation, et quatre étiquettes autour."
        ]
      },
      {
        "temps": "3:00 à 3:30",
        "titre": "Appel à l'action · face caméra, tableau complet en fond",
        "quote": "« Le chiffre que tu viens de voir est une estimation. Pour le transformer en vrai plan, valide-le avec nous en 30 minutes. C'est gratuit, et tu repars avec tes prochaines étapes. Le bouton est juste en dessous. »",
        "notes": [
          "Regard caméra, pointe vers le bas."
        ]
      }
    ],
    "verifier": [
      "Les taux moyens utilisés par le simulateur, pour que ton discours colle aux résultats affichés."
    ]
  },
  {
    "n": 5,
    "titre": "LP Quiz Résidence",
    "dossier": "05-lp-quiz-residence",
    "duree": "4 minutes",
    "utiliseeSur": "landing Quiz Résidence, bloc « Tu te reconnais ici ? » sous le quiz",
    "objectif": "faire comprendre qu'un seul critère suffit pour rester résident fiscal français, expliquer le rôle de la convention, donner les gestes d'un départ propre, et pousser au diagnostic.",
    "plans": [
      {
        "temps": "0:00 à 0:20",
        "titre": "Accroche · face caméra",
        "quote": "« Avoir une adresse à Dubaï ne fait pas de toi un non-résident fiscal. Et beaucoup d'expatriés le découvrent trop tard. »",
        "notes": [
          "Mot pour mot, regard direct."
        ]
      },
      {
        "temps": "0:20 à 1:20",
        "titre": "Tension : un seul critère suffit · plein écran tableau",
        "quote": "« En France, tu es considéré résident fiscal si tu remplis un seul de ces trois critères. Ton foyer ou ton lieu de séjour principal est en France. Ton activité professionnelle principale est en France. Ou le centre de tes intérêts économiques est en France. Pas les trois. Un seul suffit. »",
        "notes": [
          "Trois cases empilées, écris chaque critère.",
          "Coche la première en or.",
          "Écris « une seule case suffit » en rouge."
        ]
      },
      {
        "temps": "1:20 à 2:30",
        "titre": "Explication 1 : la convention tranche · plein écran tableau",
        "quote": "« Et quand deux pays te considèrent tous les deux comme résident ? C'est la convention fiscale entre ces deux pays qui tranche. Elle a ses propres critères, et elle ne te donne pas toujours raison. »",
        "notes": [
          "Une balance : France d'un côté, ton pays d'accueil de l'autre.",
          "En dessous : « la convention fiscale tranche » en or."
        ]
      },
      {
        "temps": "2:30 à 3:20",
        "titre": "Explication 2 : le départ propre · plein écran tableau",
        "quote": "« Pour partir proprement, il y a trois gestes. Un : la déclaration de départ auprès des impôts. Deux : un foyer réellement déplacé, pas seulement une adresse. Trois : tes comptes et tes adresses mis à jour. Et surtout, garder la preuve de chacun. »",
        "notes": [
          "Frise en bas avec trois points numérotés.",
          "Insiste sur « garder la preuve »."
        ]
      },
      {
        "temps": "3:20 à 4:00",
        "titre": "Appel à l'action · face caméra, tableau complet en fond",
        "quote": "« Si ton score au test est moyen ou élevé, ne laisse pas traîner. Réserve ton diagnostic gratuit : on reprend tes réponses une par une, et on te dit quoi régulariser en premier. »",
        "notes": [
          "Regard caméra, pointe vers le bas."
        ]
      }
    ],
    "verifier": [
      "La formulation exacte des trois critères de résidence fiscale française."
    ]
  },
  {
    "n": 6,
    "titre": "LP Webinar",
    "dossier": "06-lp-webinar",
    "duree": "2 minutes",
    "utiliseeSur": "landing Webinar, bloc « Tu te reconnais ici ? » avant ta bio",
    "objectif": "donner envie de s'inscrire au live sans révéler les 5 erreurs.",
    "plans": [
      {
        "temps": "0:00 à 0:15",
        "titre": "Accroche · face caméra",
        "quote": "« Chaque semaine, on corrige les mêmes cinq erreurs chez des entrepreneurs expatriés. »",
        "notes": [
          "Mot pour mot."
        ]
      },
      {
        "temps": "0:15 à 0:45",
        "titre": "Tension · plein écran tableau",
        "quote": "« Ces erreurs ne viennent pas de gens imprudents. Elles viennent de conseils trouvés sur YouTube ou dans des groupes, qui marchent pour une situation, mais pas forcément pour la tienne. Je ne vais pas te les donner ici. »",
        "notes": [
          "Cinq cases numérotées avec un cadenas dans chacune.",
          "Petit sourire sur « je ne vais pas te les donner ici »."
        ]
      },
      {
        "temps": "0:45 à 1:40",
        "titre": "Explication : le live · plein écran tableau",
        "quote": "« Je te les montre en live. 45 minutes, pas une de plus. Des cas réels, anonymisés, et tes questions en direct. Et si tu ne peux pas être là, tu reçois le replay. »",
        "notes": [
          "Un cercle or « 45 minutes », et trois étiquettes : cas réels, questions en direct, replay envoyé."
        ]
      },
      {
        "temps": "1:40 à 2:00",
        "titre": "Appel à l'action · face caméra",
        "quote": "« Inscris-toi juste sous cette vidéo, c'est gratuit. Je t'attends le [date] à [heure]. »",
        "notes": [
          "Grande flèche or vers le bas sur le tableau, puis regard caméra.",
          "Remplace [date] et [heure] avant de tourner."
        ]
      }
    ],
    "verifier": [
      "La date et l'heure du live."
    ]
  },
  {
    "n": 7,
    "titre": "LP Contrôle Fiscal",
    "dossier": "07-lp-controle-fiscal",
    "duree": "3 minutes",
    "utiliseeSur": "landing Contrôle Fiscal, bloc « Tu te reconnais ici ? » avant « Ce qu'on fait »",
    "objectif": "calmer, faire comprendre qu'il ne faut pas répondre seul ni dans la précipitation, et pousser à appeler un expert sous 48 heures.",
    "plans": [
      {
        "temps": "0:00 à 0:20",
        "titre": "Accroche · face caméra",
        "quote": "« La pire chose à faire quand tu reçois un courrier des impôts, c'est d'y répondre le soir même. Respire. On va voir ensemble ce que tu as entre les mains. »",
        "notes": [
          "Voix posée, la plus calme de toutes les vidéos.",
          "Pas de musique dramatique au montage."
        ]
      },
      {
        "temps": "0:20 à 1:00",
        "titre": "Tension : tous les courriers ne se valent pas · plein écran tableau",
        "quote": "« Tous les courriers ne se valent pas. Une demande de renseignements, c'est léger : l'administration te pose une question. Une demande d'éclaircissements ou de justifications, c'est plus sérieux. Une proposition de rectification, c'est important : l'administration te dit ce qu'elle veut corriger. »",
        "notes": [
          "Trois enveloppes côte à côte, avec une barre verte, orange, rouge."
        ]
      },
      {
        "temps": "1:00 à 1:50",
        "titre": "Explication 1 : les 3 réflexes · plein écran tableau",
        "quote": "« Avant de répondre quoi que ce soit, trois réflexes. Lis le courrier en entier. Repère le délai de réponse, il est écrit dessus. Et n'envoie rien seul, ni document, ni explication, avant d'avoir compris ce qu'on te demande. »",
        "notes": [
          "Trois icônes : un œil, un calendrier, un panneau stop."
        ]
      },
      {
        "temps": "1:50 à 2:30",
        "titre": "Explication 2 : ce qu'on fait · plein écran tableau",
        "quote": "« Ce qu'on fait pour toi : on analyse le courrier avec toi, on met en conformité ce qui doit l'être, et on structure la suite pour que ça ne revienne pas. »",
        "notes": [
          "Trois cadres reliés par des flèches : analyse, conformité, structure pour la suite."
        ]
      },
      {
        "temps": "2:30 à 3:00",
        "titre": "Appel à l'action · face caméra, tableau complet en fond",
        "quote": "« Garde ton courrier sous la main et réserve un créneau. Un expert t'appelle sous 48 heures, le lit avec toi et te dit quoi faire. C'est confidentiel. »",
        "notes": [
          "Regard caméra, ton rassurant."
        ]
      }
    ],
    "verifier": [
      "Que l'équipe peut tenir l'engagement « sous 48 heures »."
    ]
  },
  {
    "n": 8,
    "titre": "LP Calendrier 2027",
    "dossier": "08-lp-calendrier-2027",
    "duree": "3 minutes",
    "utiliseeSur": "landing Calendrier 2027, bloc « Tu te reconnais ici ? » sous le formulaire",
    "objectif": "montrer que les dates dépendent du profil, et pousser à faire vérifier lesquelles s'appliquent.",
    "plans": [
      {
        "temps": "0:00 à 0:15",
        "titre": "Accroche · face caméra",
        "quote": "« Le PDF te donne les dates. Cette vidéo te dit lesquelles te concernent vraiment. »",
        "notes": [
          "Mot pour mot."
        ]
      },
      {
        "temps": "0:15 à 1:00",
        "titre": "Tension : deux mois à risque · plein écran tableau",
        "quote": "« Voici ton année fiscale 2027. Douze mois. Et deux mois concentrent l'essentiel du risque : mars et avril. Le 15 mars et le 15 avril. Une date ratée, c'est une pénalité. »",
        "notes": [
          "Douze barres, une par mois.",
          "Mars et avril plus hautes, en or. Écris « 15 mars · 15 avril » dessous."
        ]
      },
      {
        "temps": "1:00 à 2:30",
        "titre": "Explication : ta ligne · plein écran tableau",
        "quote": "« Mais toutes les dates ne te concernent pas. Repère ta ligne. Tu as une LLC : le 15 avril, ou le 15 mars si elle a plusieurs associés. Une LTD : tes comptes annuels, selon ta date de clôture. Tu es en France : ta déclaration de revenus, en mai et juin. Tu es expatrié : tes revenus de source française, à déclarer quand même. »",
        "notes": [
          "Quatre lignes de profil, chacune avec sa couleur."
        ]
      },
      {
        "temps": "2:30 à 3:00",
        "titre": "Appel à l'action · face caméra, tableau complet en fond",
        "quote": "« Tu as le calendrier. Si tu veux savoir quelles dates s'appliquent vraiment à toi, et si ta structure est en règle pour 2027, réserve ton diagnostic gratuit juste en dessous. »",
        "notes": [
          "Regard caméra, pointe vers le bas."
        ]
      }
    ],
    "verifier": [
      "Les dates 2027 exactes : 15 mars, 15 avril, période de déclaration de revenus en France."
    ]
  }
]
