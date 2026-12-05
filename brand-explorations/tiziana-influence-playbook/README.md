# Tiziana — Influence & Reputation Engine

Document de pilotage court (14 pages A4 paysage) : une question, un schéma, une ligne « qui / quand / mesure » par page.

- `final-pdf/Tiziana-Influence-Reputation-Engine.pdf` + aperçus
- `document-source/` : `book.js`, `book.css`, `book.html`, `make-pdf.cjs`, `build_tableurs.py`
- `tableurs/crm-100-relations.xlsx` : CRM vierge (100 lignes, listes déroulantes, synthèse)
- `tableurs/calendrier-90-jours.xlsx` : 15 actions sur 13 semaines
- `tableurs/tableau-de-bord-mensuel.xlsx` : 8 indicateurs × 12 mois + page de reporting

Positionnement « The Whole Picture » : hypothèse à valider avec Tiziana. Chiffres = objectifs d’activité. Aucun contact, média ou partenariat réel cité.

Régénérer : `cd document-source && node make-pdf.cjs && python3 build_tableurs.py`
