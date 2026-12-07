/* Vidéos longues publiées sur la chaîne YouTube @fynovates (titres repris tels quels),
   rangées par catégorie de problématique pour l'Espace setter. Classement proposé, à ajuster. */
export interface SetterVideo { id: string; title: string; category: 'A' | 'B' | 'C' | 'D' | 'S' }

export const SETTER_VIDEOS: SetterVideo[] = [
  { id: 'qCgIuPmzPm8', category: 'A', title: '5 Erreurs de Fiscalité qui Coûtent 35 000€ aux Entrepreneurs Digitaux en 2025' },
  { id: 'hdnqWPV6sv0', category: 'A', title: "COMMENT optimiser légalement ta fiscalité (je t'explique tout)" },
  { id: '_KILuM-aMoM', category: 'A', title: 'Optimisation ou Fraude Fiscale, voici la différence.' },
  { id: 'qznoKKuT310', category: 'A', title: "Quelles sont les limites de l'évasion légale?" },
  { id: 'Wzt8hTbP5kQ', category: 'S', title: 'Tout Comprendre sur la HOLDING (Le Guide Ultime)' },
  { id: 'YxT2bkXAV44', category: 'S', title: 'Le piège administratif de la LLC américaine' },
  { id: 'uuP5BOIfQ4Q', category: 'S', title: 'Ton entreprise aux USA en 2026?' },
  { id: '19A96vS7Qns', category: 'D', title: 'Travailler en ligne à l’étranger en 2026 : tout ce qu’il faut savoir' },
  { id: 't17_t6c-IJc', category: 'D', title: 'Mes conseils pour réussir ton expatriation' },
  { id: 'uMPJv8g-Y7U', category: 'D', title: 'La réalité derrière DUBAÏ' },
]
