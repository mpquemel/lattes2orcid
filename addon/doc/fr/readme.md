# Lattes2Orcid — Manuel de l'utilisateur

**Version 1.0.0** · Auteur : **Melhym Quemel** — <mpquemel@gmail.com> · [Page du projet](https://github.com/mpquemel/lattes2orcid)

## 1. Description

**Lattes2Orcid** (`lattes2orcid`) convertit le fichier XML d'un **Curriculum Lattes** (CNPq, Brésil) en trois fichiers qui facilitent l'importation des données du chercheur dans **ORCID** :

1. **BibTeX (`.bib`) contenant les publications** — à importer dans la section **Works** d'ORCID (Works → Add → Add BibTeX). Seules les productions bibliographiques figurent dans ce fichier.
2. **XML ORCID 3.0** contenant la formation académique et les emplois professionnels — à utiliser avec l'API ORCID ou comme référence structurée.
3. **Guide HTML accessible** — contenant les données Education et Employment prêtes à être saisies manuellement dans ORCID, selon une structure de titres que NVDA lit avec **H**, **K** et les touches fléchées.

L'objectif principal est de séparer les **publications** des **affiliations**, afin d'éviter le problème fréquent des entrées Lattes apparaissant comme « autres travaux » dans ORCID.

## 2. Configuration requise

- **NVDA 2026.1 ou version ultérieure** (Python 3.13, 64-bit).
- **Windows 10 ou version ultérieure**.
- L'**exportation XML de votre Curriculum Lattes** (téléchargée depuis la plateforme Lattes du CNPq).
- Droits d'écriture dans le dossier où se trouve le fichier XML (les trois fichiers sont créés à côté de celui-ci).
- **Aucune connexion Internet n'est requise.**

## 3. Installation

1. Téléchargez le paquet `lattes2orcid-1.0.0.nvda-addon`.
2. Ouvrez le fichier directement, ou accédez à **Menu NVDA → Outils → Boutique de modules complémentaires → Installer depuis une source externe** et sélectionnez le fichier téléchargé.
3. Confirmez la demande d'installation et redémarrez NVDA lorsqu'il vous y invite.
4. Appuyez sur **NVDA+Shift+Alt+L** pour commencer.

Pour le supprimer ultérieurement : **Menu NVDA → Outils → Boutique de modules complémentaires → Modules complémentaires installés → Lattes2Orcid → Supprimer**.

## 4. Commandes et raccourcis clavier

| Raccourci | Catégorie | Action |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Ouvre le sélecteur de fichiers pour choisir le XML Lattes. |

> **Note.** Dans les versions précédentes, le raccourci était **NVDA+L**, qui, dans la disposition de clavier *Laptop* de NVDA, est la commande native permettant de lire la ligne courante. Le raccourci a été modifié en **NVDA+Shift+Alt+L** afin d'éviter ce conflit. Vous pouvez définir tout autre geste dans **Menu NVDA → Préférences → Gestes de commande → Lattes2Orcid**.

## 5. Utilisation étape par étape

1. Exportez le fichier XML de votre Curriculum Lattes depuis la plateforme Lattes du CNPq et enregistrez-le sur votre ordinateur (par exemple `4629884576807167.xml`).
2. Appuyez sur **NVDA+Shift+Alt+L**. La boîte de dialogue de sélection de fichier s'ouvre.
3. Choisissez le fichier XML et appuyez sur **Enter**.
4. Le module complémentaire annonce `Conversion de Lattes vers ORCID...` et s'exécute en arrière-plan.
5. Une fois l'opération terminée, trois fichiers sont créés **dans le même dossier que le XML** :

| Fichier | Contenu |
|---|---|
| `<nom>_publicacoes.bib` | BibTeX contenant les publications (à importer dans ORCID Works) |
| `<nom>_orcid_afiliacoes.xml` | XML ORCID 3.0 contenant Education et Employment |
| `<nom>_guia_orcid.html` | Guide HTML accessible à remplir manuellement |

6. NVDA annonce `Terminé : N publications, M affiliations.` et affiche un rapport indiquant le nombre d'entrées et le chemin de chaque fichier, en vous demandant si vous souhaitez ouvrir le dossier. Choisissez **Oui** pour l'ouvrir dans l'Explorateur Windows.

### 5.1 Exemple avec un curriculum réel

Avec le fichier XML `4629884576807167.xml` (7 publications, 6 entrées de formation et 8 entrées d'emploi), le module complémentaire crée :

- `4629884576807167_publicacoes.bib` — 7 entrées BibTeX (`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...) ;
- `4629884576807167_orcid_afiliacoes.xml` — 6 entrées de formation et 8 entrées d'emploi ;
- `4629884576807167_guia_orcid.html` — le guide contenant les mêmes données.

> **Astuce.** Le fichier `.bib` est mentionné par son propre nom dans le guide HTML (par exemple `4629884576807167_publicacoes.bib`), afin qu'il n'y ait aucun doute sur le fichier à sélectionner dans ORCID.

### 5.2 Ce qui est converti en BibTeX

| Production Lattes | Type BibTeX |
|---|---|
| Article dans une revue | `@article` |
| Communication dans un événement (actes) | `@inproceedings` |
| Chapitre de livre | `@incollection` |
| Livre | `@book` |
| Texte dans un journal/une revue | `@article` |
| Thèse / mémoire | `@phdthesis` / `@mastersthesis` |

Chaque entrée inclut le titre, l'année, les auteurs (convertis en `Nom, Prénom`), la revue/booktitle, le volume, le numéro (fascicule ou série), les pages, l'ISSN, le DOI, l'URL et la note (ISBN, date ou nature, lorsqu'ils sont présents).

> **Note.** Seules les productions bibliographiques sont converties. Les productions techniques (logiciels, brevets, produits) ne sont pas incluses dans cette version.

### 5.3 Ce qui est inclus dans le XML ORCID et le guide HTML

- **Education :** premier cycle, spécialisation, master, doctorat, postdoctorat, master professionnel — avec établissement, formation, année de début et de fin (vide lorsque la formation est en cours).
- **Employment :** établissement et fonction (les champs de saisie Lattes `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO` sont utilisés dans cet ordre ; les valeurs sentinelles de Lattes telles que `LIVRE` sont ignorées).

> **Note.** L'**interface web** d'ORCID n'accepte pas l'importation XML pour Education et Employment. Utilisez le **guide HTML** pour les remplir manuellement — le guide répertorie chaque entrée avec Organization, Department, Degree/Role, Start et End, prêts à être copiés et collés. Le fichier XML sert à l'API ORCID ainsi que de référence structurée.

## 6. Configuration

Il n'y a pas de panneau de paramètres : le module complémentaire ne comporte aucune option à configurer. Le raccourci peut être modifié dans **Menu NVDA → Préférences → Gestes de commande → Lattes2Orcid**.

## 7. Confidentialité

Le module complémentaire fonctionne hors ligne : il lit uniquement le fichier XML que vous avez sélectionné et crée les trois fichiers à côté de celui-ci. Il ne se connecte pas à Internet et n'envoie aucune donnée où que ce soit.

## 8. Dépannage

- **« Sélectionnez le fichier XML Lattes »** — la boîte de dialogue s'est ouverte vide ; vérifiez que le fichier XML est bien enregistré sur le disque.
- **« Aucune entrée trouvée dans le XML. »** — le fichier n'est pas un XML de Curriculum Lattes ou ne contient aucune production bibliographique ni affiliation ; vérifiez l'exportation sur la plateforme Lattes.
- **« Erreur de conversion. Consultez le journal. »** — le fichier XML est corrompu ou le dossier ne dispose pas des droits d'écriture ; consultez les détails dans le journal de NVDA (**Menu NVDA → Outils → Afficher le journal**).
- **« Impossible d'écrire sur le disque dans ce mode. »** — NVDA est en mode sécurisé ou ne peut pas écrire avec la configuration actuelle ; effectuez l'opération dans une session normale.
- **Le raccourci ne répond pas** — vérifiez le geste dans **Gestes de commande** et assurez-vous que le module complémentaire est activé.
- **Dans ORCID, les entrées apparaissent comme « autres travaux »** — c'est précisément la raison d'être du module complémentaire : importez le fichier `.bib` uniquement dans **Works** et renseignez Education/Employment manuellement à l'aide du guide HTML.

## 9. Historique des versions

### 1.0.0

- Version initiale.
- Convertit le XML Lattes en BibTeX (publications), en XML ORCID 3.0 (education/employment) et en guide HTML accessible.
- Prise en charge de l'ISSN et du DOI, filtrage des valeurs sentinelles de Lattes, prise en charge du postdoctorat et du master professionnel.
- Interface et manuel traduits en 17 langues.

## 10. Licence

GPL v2 — même licence que NVDA.

## 11. Crédits

- Auteur : Melhym Quemel — <mpquemel@gmail.com>
