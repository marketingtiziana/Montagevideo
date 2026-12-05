"""Script de la vidéo « Comptes à l'étranger : ce que voit vraiment le fisc » (Fynovates).

Sujet : compte bancaire à l'étranger et néobanques, ce que voit vraiment le fisc français.
Chaque réplique a un identifiant stable (S01, S02…) : la timeline des animations s'y accroche,
et les temps réels sont recalculés à partir de l'enregistrement de la voix (tts.py puis align_words.py).
Voix : voix de synthèse masculine ElevenLabs « Kael » (indiquée comme telle dans les livrables).
Chaque affirmation de droit est sourcée dans livrables/SOURCES_ET_VERIFICATIONS.md. Aucune banque n'est citée.
"""
TITLE = "Comptes à l'étranger : ce que voit vraiment le fisc"
KICKER = "Banque · Fiscalité internationale"

# (id, chapitre, texte lu)
LINES = [
 # ---------------------------------------------------------------- ouverture (cold open)
 ("S01", 0, "Un compte à l'étranger. Une néobanque. Une carte qui marche partout."),
 ("S02", 0, "Beaucoup pensent que si le compte n'est pas en France, le fisc français ne le voit pas."),
 ("S03", 0, "En réalité, ce compte, l'administration peut en être informée sans que tu aies rien dit."),
 ("S04", 0, "C'est une question qu'on nous pose très souvent en appel : « j'ai un compte dans une néobanque, ou à l'étranger, est-ce que je dois le déclarer ? »"),
 ("S05", 0, "Aujourd'hui, on voit ce que dit la loi, ce que l'administration reçoit déjà, pourquoi ta banque te pose autant de questions, et comment rester serein."),
 ("S06", 0, "Petite précision avant de commencer : cette vidéo est informative. Elle ne remplace pas un conseil adapté à ta situation."),
 # ---------------------------------------------------------------- chapitre 1
 ("S07", 1, "Chapitre un. Déclarer chaque compte, chaque année."),
 ("S08", 1, "Si tu es domicilié fiscalement en France, l'article 1649 A du Code général des impôts t'oblige à déclarer, avec ta déclaration de revenus, les comptes ouverts, détenus, utilisés ou clos à l'étranger."),
 ("S09", 1, "Quatre verbes, et chacun compte. Un compte fermé dans l'année se déclare. Un compte utilisé une seule fois aussi."),
 ("S10", 1, "Concrètement, tu coches la case 8UU de ta déclaration, et tu remplis le formulaire 3916, une déclaration par compte."),
 ("S11", 1, "Et les néobanques ? Service-public.fr rappelle qu'une néobanque est souvent domiciliée à l'étranger. Le premier réflexe : regarde ton IBAN. S'il ne commence pas par FR, c'est sûrement un compte à l'étranger."),
 ("S12", 1, "Il existe une exception étroite : le compte de paiement en ligne, adossé à un compte ouvert en France, qui sert à des achats ou à des ventes de biens, avec pas plus de 10 000 euros d'encaissements par an."),
 ("S13", 1, "Et « utilisé », ça va loin. Une simple procuration sur un compte à l'étranger suffit à t'obliger à le déclarer."),
 ("S14", 1, "Y compris pour le compte d'une société. En 2023, le Conseil d'État a jugé qu'un résident français qui utilisait le compte bancaire d'une société étrangère devait le déclarer, même si cette société en était la titulaire."),
 # ---------------------------------------------------------------- chapitre 2
 ("S15", 2, "Chapitre deux. Ce que coûte un oubli."),
 ("S16", 2, "D'abord, l'amende : 1 500 euros par compte non déclaré, et par année concernée."),
 ("S17", 2, "Elle passe à 10 000 euros par compte si le pays n'a pas conclu avec la France de convention d'assistance qui permet d'accéder aux renseignements bancaires."),
 ("S18", 2, "Ensuite, une présomption. L'argent qui transite par un compte non déclaré, vers l'étranger ou depuis l'étranger, est considéré, sauf preuve contraire, comme un revenu imposable."),
 ("S19", 2, "Et s'il y a un rappel d'impôt lié à ce compte non déclaré, il peut être majoré de 80 %."),
 ("S20", 2, "L'administration peut aussi te demander d'expliquer l'origine des sommes. Si tu ne la justifies pas, ces avoirs peuvent être taxés comme une donation, au taux le plus élevé."),
 ("S21", 2, "Enfin, le temps. Le délai pendant lequel l'administration peut revenir sur ta situation passe de trois à dix ans. Sauf si tu prouves que le total de tes soldes à l'étranger n'a jamais dépassé 50 000 euros dans l'année."),
 ("S22", 2, "Bref, un compte oublié ne coûte pas seulement une amende."),
 # ---------------------------------------------------------------- chapitre 3
 ("S23", 3, "Chapitre trois. Ce que l'administration reçoit déjà."),
 ("S24", 3, "Avec la norme commune de déclaration adoptée par l'OCDE en 2014, les institutions financières des pays participants identifient la résidence fiscale de leurs clients."),
 ("S25", 3, "Elles transmettent ensuite les informations à leur propre administration, qui les envoie aux pays où résident les titulaires des comptes."),
 ("S26", 3, "Dans l'Union européenne, ce mécanisme passe par une directive de 2014, appelée DAC 2."),
 ("S27", 3, "Ce qui est transmis : ton identité, ton adresse, ton numéro fiscal, le numéro du compte, son solde en fin d'année, et les intérêts ou autres revenus versés."),
 ("S28", 3, "C'est pour ça qu'à l'ouverture, ta banque te demande de certifier ta résidence fiscale et ton numéro fiscal."),
 ("S29", 3, "Avec les États-Unis, c'est l'accord FATCA, signé en 2013. Les informations circulent aussi dans l'autre sens : les États-Unis transmettent des informations sur certains comptes de résidents français, sans les soldes pour l'instant."),
 ("S30", 3, "Retiens l'idée : ne pas déclarer un compte ne veut pas dire que personne ne le sait."),
 # ---------------------------------------------------------------- chapitre 4
 ("S31", 4, "Chapitre quatre. Pourquoi ta banque te pose autant de questions."),
 ("S32", 4, "Ce n'est pas de la curiosité. C'est la lutte contre le blanchiment. En France, le Code monétaire et financier impose aux banques d'identifier leur client, et de vérifier son identité sur document probant, avant d'entrer en relation."),
 ("S33", 4, "Elles doivent aussi recueillir des informations sur l'objet et la nature de la relation. Autrement dit : à quoi va servir ton compte."),
 ("S34", 4, "Et pendant toute la relation, elles exercent une vigilance constante. Tes opérations doivent rester cohérentes avec ce qu'elles savent de toi."),
 ("S35", 4, "Si la banque ne peut pas remplir ces obligations, elle n'exécute aucune opération, et elle ne peut pas nouer ni poursuivre la relation avec toi."),
 ("S36", 4, "Et le droit au compte ? Il existe en France. Si une banque te refuse et que tu n'as pas d'autre compte en France, la Banque de France peut t'en désigner une, qui doit t'ouvrir un compte avec des services bancaires de base."),
 ("S37", 4, "Mais ce droit a des limites. Il porte sur un compte de dépôt avec des services de base. Et même la banque désignée peut fermer le compte dans des cas prévus par la loi, notamment quand elle ne peut pas remplir ses obligations de vigilance."),
 # ---------------------------------------------------------------- chapitre 5
 ("S38", 5, "Chapitre cinq. Compte perso, compte de société, et ce qu'il faut préparer."),
 ("S39", 5, "Si tu as une société à l'étranger, une LTD anglaise ou une LLC américaine par exemple, garde une règle simple : la société a son compte, et toi le tien."),
 ("S40", 5, "Une LTD est juridiquement distincte des personnes qui la détiennent. Au Royaume-Uni, l'argent en sort par des voies identifiées : un salaire, des dividendes, ou un prêt d'administrateur suivi dans les comptes."),
 ("S41", 5, "Encaisser les clients de ta société sur ton compte personnel, ou payer tes dépenses perso avec le compte de la société, brouille la frontière entre les deux. Et c'est ce qui rend tes flux difficiles à justifier, pour ta banque comme pour l'administration."),
 ("S42", 5, "Et rappelle-toi : si tu es résident fiscal français et que tu utilises le compte de ta société à l'étranger, il entre dans ta déclaration de comptes."),
 ("S43", 5, "Pour ouvrir ou garder un compte sereinement, prépare quatre choses."),
 ("S44", 5, "Un : tes justificatifs d'identité et d'adresse, à jour."),
 ("S45", 5, "Deux : une explication claire de l'usage du compte. À quoi il sert, pour quels montants, avec quels pays."),
 ("S46", 5, "Trois : la cohérence entre ta résidence fiscale, ton activité et tes flux. Ce que tu dis à ta banque doit correspondre à ce que tu déclares au fisc."),
 ("S47", 5, "Quatre : les pièces qui expliquent l'origine de ton argent. Contrats, factures, bulletins de salaire, actes de vente."),
 ("S48", 5, "Et ce qu'il ne faut pas faire : oublier un compte qui dort, donner à ta banque une résidence fiscale qui ne correspond pas à ta situation réelle, ou faire transiter de l'argent sans pouvoir l'expliquer."),
 # ---------------------------------------------------------------- conclusion
 ("S49", 6, "Pour conclure."),
 ("S50", 6, "Avoir un compte à l'étranger, ou dans une néobanque étrangère, n'a rien d'interdit. Le problème, c'est de ne pas le déclarer."),
 ("S51", 6, "Chaque compte ouvert, détenu, utilisé ou clos se déclare, chaque année. Et l'administration reçoit déjà beaucoup d'informations par l'échange automatique."),
 ("S52", 6, "Ta meilleure protection, c'est la cohérence : entre ta résidence, ton activité, tes comptes et tes déclarations."),
 ("S53", 6, "Si tu veux faire le point sur tes comptes, ta résidence et ta structure, réserve un appel avec l'équipe Fynovates. Le lien est dans la description."),
]
CHAPTERS = {1: "Déclarer chaque compte, chaque année", 2: "Ce que coûte un oubli", 3: "Ce que l'administration reçoit déjà",
            4: "Pourquoi ta banque te pose des questions", 5: "Perso, société, et ce qu'il faut préparer", 6: "Conclusion"}

if __name__ == '__main__':
    n = sum(len(t.split()) for _, _, t in LINES); c = sum(len(t) for _, _, t in LINES)
    print(len(LINES), 'répliques,', n, 'mots,', c, 'caractères, ≈', round(n / 178, 1), 'min de parole à 178 mots/min (débit Kael mesuré sur la LLC)')
