"""Script de la vidéo « LLC : choisir selon ta résidence, pas selon la mode ».

Chaque réplique a un identifiant stable (S01, S02…) : la timeline des animations s'y accroche,
et les temps réels sont recalculés automatiquement à partir de l'enregistrement de la voix (align.py).
Voix : voix de synthèse masculine (indiquée comme telle dans les livrables).
"""
TITLE = "LLC : le piège de la mode"
KICKER = "Structure juridique · Résidence fiscale"

# (id, chapitre, texte lu)
LINES = [
 # ---------------------------------------------------------------- ouverture (cold open)
 ("S01", 0, "Tout le monde parle de LLC."),
 ("S02", 0, "Les entrepreneurs en parlent. Les influenceurs la recommandent. Les vidéos YouTube la présentent comme une solution miracle."),
 ("S03", 0, "Mais combien savent réellement pourquoi ils en ont une ?"),
 ("S04", 0, "Aujourd'hui, on déconstruit le réflexe le plus répandu chez les entrepreneurs francophones : « tout le monde a une LLC, donc j'en veux une »."),
 ("S05", 0, "Et on va voir comment choisir une structure selon ta résidence, et pas selon la mode."),
 ("S06", 0, "Petite précision avant de commencer : cette vidéo est informative. Elle ne remplace pas un conseil juridique ou fiscal adapté à ta situation."),
 # ---------------------------------------------------------------- chapitre 1
 ("S07", 1, "Chapitre un. Le piège de la mode."),
 ("S08", 1, "Le scénario est presque toujours le même."),
 ("S09", 1, "Un entrepreneur voit passer une vidéo. Puis une deuxième. Puis un ami lui dit qu'il a ouvert sa LLC en quelques jours, en ligne."),
 ("S10", 1, "Et très vite, la question n'est plus « est-ce que c'est adapté à ma situation ? », mais « dans quel État américain je l'ouvre ? »."),
 ("S11", 1, "C'est du mimétisme entrepreneurial. On copie la structure de quelqu'un d'autre, sans copier sa situation."),
 ("S12", 1, "Or une structure juridique, ce n'est pas un vêtement à la mode. C'est un choix qui engage ta fiscalité, tes obligations déclaratives et parfois ta responsabilité pendant des années."),
 ("S13", 1, "Et le problème, c'est que la personne que tu copies n'a peut-être ni ta résidence, ni ton activité, ni tes clients."),
 # ---------------------------------------------------------------- chapitre 2
 ("S14", 2, "Chapitre deux. Ce qu'une LLC est réellement."),
 ("S15", 2, "LLC, c'est l'abréviation de Limited Liability Company : une société à responsabilité limitée, créée selon le droit d'un État américain."),
 ("S16", 2, "Pas selon un droit fédéral unique : chaque État a sa propre loi, ses propres frais et ses propres formalités."),
 ("S17", 2, "Côté fiscal américain, une LLC n'a pas de statut figé. Par défaut, une LLC à associé unique est traitée comme une entité dite « disregarded » : l'administration américaine ne la voit pas, elle regarde directement son propriétaire."),
 ("S18", 2, "Avec plusieurs associés, elle est traitée par défaut comme une société de personnes. Et elle peut aussi choisir d'être imposée comme une société de capitaux."),
 ("S19", 2, "Retiens bien cette idée : la LLC est une coquille juridique. Ce qui se passe fiscalement dépend de la façon dont chaque pays la regarde."),
 ("S20", 2, "Et c'est là que naît la confusion la plus coûteuse : confondre la structure juridique et la résidence fiscale."),
 ("S21", 2, "Créer une société dans un pays, ce n'est pas déménager fiscalement dans ce pays. Ta société peut être immatriculée au Wyoming, toi, tu restes résident là où tu vis réellement."),
 ("S22", 2, "Donc non : une LLC ne rend pas tes revenus automatiquement non imposables. Même quand une LLC détenue par un non-résident ne paie pas d'impôt fédéral américain, faute d'activité et de revenus imposables aux États-Unis, ça ne dit rien de ce que ton propre pays va te réclamer."),
 # ---------------------------------------------------------------- chapitre 3
 ("S23", 3, "Chapitre trois. Le facteur que tout le monde oublie : ta résidence."),
 ("S24", 3, "C'est le cœur du sujet. La même LLC peut produire des résultats radicalement différents selon l'endroit où tu es résident fiscal."),
 ("S25", 3, "Premier cas : tu es résident fiscal français."),
 ("S26", 3, "La France impose ses résidents sur leurs revenus mondiaux. Ta LLC ne te fait pas sortir de ce cadre."),
 ("S27", 3, "Et surtout, la France applique sa propre analyse : elle compare la LLC aux formes de sociétés françaises pour décider comment l'imposer. Et sa conclusion n'est pas forcément la même que celle des États-Unis."),
 ("S28", 3, "Et si tu diriges ta LLC depuis ton salon à Lyon, la question de la direction effective, et même d'un établissement en France, peut se poser très concrètement."),
 ("S29", 3, "Deuxième cas : tu es résident dans un autre pays européen."),
 ("S30", 3, "Chaque pays a ses propres règles de classification et ses propres dispositifs anti-abus. Ce qui fonctionne pour un résident d'un pays peut être requalifié dans un autre."),
 ("S31", 3, "Troisième cas : tu es réellement résident fiscal aux Émirats arabes unis."),
 ("S32", 3, "Réellement, ça veut dire avec des critères vérifiables : du temps passé sur place, un logement, le centre de tes intérêts. Pas une adresse de façade."),
 ("S33", 3, "Les Émirats n'imposent pas les salaires ni les revenus d'investissement personnels. Mais ils appliquent un impôt sur les sociétés depuis 2023. Et la question devient alors : est-ce qu'une LLC américaine t'apporte quoi que ce soit, ou est-ce qu'elle ajoute juste une couche de complexité ?"),
 ("S34", 3, "Quatrième cas : tu changes vraiment de résidence."),
 ("S35", 3, "Là, l'ordre des opérations compte autant que la destination : la date du départ, ce que tu détiens au moment où tu pars, l'endroit où ton activité est réellement pilotée."),
 ("S36", 3, "Quatre situations, une même LLC, et quatre conséquences fiscales différentes. Aucune juridiction n'est avantageuse par magie. Tout dépend de ta situation réelle."),
 # ---------------------------------------------------------------- chapitre 4
 ("S37", 4, "Chapitre quatre. Les erreurs qui peuvent coûter cher."),
 ("S38", 4, "Erreur numéro un : créer la LLC avant d'avoir étudié les conséquences dans ton pays de résidence."),
 ("S39", 4, "Erreur numéro deux : confondre le lieu d'incorporation et ta résidence fiscale. L'adresse de ta société au Delaware ne dit rien de l'endroit où tu vis."),
 ("S40", 4, "Erreur numéro trois : ignorer la direction effective. Là où se prennent réellement les décisions, là peut se trouver l'imposition."),
 ("S41", 4, "Erreur numéro quatre : négliger les obligations déclaratives. Aux États-Unis, une LLC à associé unique détenue par un étranger doit déposer chaque année une déclaration spécifique, le formulaire 5472. Et l'oubli peut coûter vingt-cinq mille dollars par formulaire."),
 ("S42", 4, "Et dans ton pays aussi : en France, par exemple, un compte bancaire ouvert à l'étranger doit être déclaré chaque année, sous peine d'amende."),
 ("S43", 4, "Erreur numéro cinq : oublier les règles de transparence et de classification des entités. Ta LLC peut être transparente pour un pays et opaque pour l'autre, avec des conséquences très différentes."),
 ("S44", 4, "Erreur numéro six : sous-estimer le coût de conformité. Frais annuels de l'État, agent enregistré, comptabilité, déclarations, banque : une LLC a un coût récurrent, chaque année."),
 ("S45", 4, "Et l'erreur numéro sept, celle qui résume toutes les autres : croire qu'une LLC permet automatiquement d'éviter l'impôt. Ce n'est pas le cas."),
 # ---------------------------------------------------------------- chapitre 5
 ("S46", 5, "Chapitre cinq. Comment choisir intelligemment."),
 ("S47", 5, "Avant de créer quoi que ce soit, pose-toi sept questions, dans cet ordre."),
 ("S48", 5, "Un : où suis-je réellement résident fiscal ?"),
 ("S49", 5, "Deux : où mon entreprise est-elle effectivement dirigée ?"),
 ("S50", 5, "Trois : où se trouvent mes clients ?"),
 ("S51", 5, "Quatre : quelle est la nature exacte de mon activité ?"),
 ("S52", 5, "Cinq : dans quels pays mes revenus sont-ils imposables ?"),
 ("S53", 5, "Six : quelles obligations déclaratives vais-je devoir respecter, dans chaque pays ?"),
 ("S54", 5, "Et sept : quel est le coût réel de cette structure, non pas la première année, mais sur plusieurs années ?"),
 ("S55", 5, "Si tu ne sais pas répondre à l'une de ces questions, ce n'est pas le moment de créer une structure. C'est le moment de faire analyser ta situation."),
 ("S56", 5, "La meilleure structure n'est pas la plus populaire. C'est celle qui correspond à ta réalité juridique, fiscale et opérationnelle."),
 # ---------------------------------------------------------------- chapitre 6
 ("S57", 6, "Pour conclure."),
 ("S58", 6, "Ne choisis pas une LLC parce que tout le monde en possède une."),
 ("S59", 6, "Choisis une structure parce qu'elle correspond à ta résidence, à ton activité et à ta stratégie."),
 ("S60", 6, "Une bonne optimisation commence par comprendre sa situation, pas par copier celle des autres."),
 ("S61", 6, "Si tu veux faire le point sur ta situation, résidence, activité, structure, réserve un appel avec l'équipe Fynovates. Le lien est dans la description."),
]
CHAPTERS = {1: "Le piège de la mode", 2: "Ce qu'une LLC est réellement", 3: "Le facteur oublié : ta résidence",
            4: "Les erreurs qui coûtent cher", 5: "Comment choisir intelligemment", 6: "Conclusion"}

if __name__ == '__main__':
    n = sum(len(t.split()) for _, _, t in LINES); c = sum(len(t) for _, _, t in LINES)
    print(len(LINES), 'répliques,', n, 'mots,', c, 'caractères, ≈', round(n / 150, 1), 'min à 150 mots/min')
