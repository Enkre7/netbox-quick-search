# NetBox Quick Search 0.1.6

Plugin de recherche rapide sur le tableau d'accueil, en lecture seule. Base technique vérifiée dans le code NetBox 4.5.10. Version minimale déclarée : 4.5.0. Les versions ultérieures et le comportement dans une instance réelle restent à valider avant production.

## Nouveautes 0.1.6

- Grille IP dans chaque ligne de Prefix Search, avec le PK du prefixe correspondant. Le raccourci fixe est retire de Quick IP Search.
- Hauteur par defaut des trois widgets : 4 lignes, au lieu de 2. La limite de 10 resultats reste inchangee.
- `dashboard_config.py.example` contient les dix widgets du layout exemple avec coordonnees ajustees. Remplacer le bloc DEFAULT_DASHBOARD existant, ne pas ajouter un second bloc.
- `resize_dashboards.py` permet de redimensionner les tableaux deja enregistres qui correspondent exactement a l'ancien layout exemple. Il conserve les identifiants et configurations des widgets et ignore les dispositions differentes. Par defaut, il ne modifie rien. Pour appliquer, utiliser `NETBOX_DASHBOARD_APPLY=1 /opt/netbox/venv/bin/python manage.py shell < /opt/netbox_quick_search_source/resize_dashboards.py` depuis `/opt/netbox/netbox`. Si le widget Sites a un titre personnalisé, définir `NETBOX_DASHBOARD_SITES_TITLE` avec ce titre avant la simulation et l’application.

## Nouveautes 0.1.5 (historique)

- Suppression des surcharges CSS de taille de police introduites en 0.1.4. Les titres, cellules et en-tetes reprennent les styles natifs du theme NetBox.
- Champs et boutons de taille standard NetBox, messages et compteur a la taille du texte courant. La hauteur des widgets reste de 2 lignes ; le tableau d'accueil enregistre et DEFAULT_DASHBOARD ne changent pas.
- Le bouton Grille IP, les couleurs, la disposition et la logique de recherche restent identiques. Le rendu exact depend du theme et doit etre verifie sur l'instance.

## Nouveautes 0.1.4 (historique, tailles remplacees en 0.1.5)

- Texte agrandi dans les trois widgets : champs, boutons, messages, compteur, lien et tableau. Titres des trois widgets agrandis via CSS cible sur le HTML NetBox 4.5.10. Aucun changement global du theme.
- Taille des champs et du texte des resultats : 1rem ; messages : 0.9375rem ; en-tetes du tableau : 0.875rem ; titres : 1.125rem.
- Disposition, dimensions, couleurs et logique de recherche inchangees. Le rendu doit etre valide dans le navigateur sur l'instance cible (notamment le selecteur CSS :has et la politique CSP).

### Reprendre un tableau d'accueil existant comme modele

Enregistrer la disposition depuis l'interface NetBox, puis exporter la configuration du compte modele (lecture seule). Sur NetBox 4.5.10, les donnees sont dans extras.models.Dashboard.

```bash
cd /opt/netbox/netbox
NETBOX_DASHBOARD_USER='your_username' /opt/netbox/venv/bin/python manage.py shell < /opt/netbox_quick_search_source/export_dashboard.py
```

Remplacer le nom d'utilisateur. Copier uniquement le bloc DEFAULT_DASHBOARD affiche dans configuration.py (remplacer un bloc precedent le cas echeant), puis verifier avec manage.py check et redemarrer les services. Cette operation conserve les options, couleurs, tailles et coordonnees de tous les widgets enregistres dans le tableau modele, y compris les widgets natifs. Elle ne modifie pas les tableaux deja enregistres ; leur reinitialisation est volontaire et supprime leurs personnalisations.

## Nouveautes 0.1.3

- Hauteur par defaut des trois widgets : 2 lignes au lieu de 5. Largeurs conservees : 12, 6 et 6.
- Champs et boutons compacts ; bouton Grille IP sur la meme ligne, avec la couleur primaire du theme NetBox.
- Compteur des resultats et lien vers la liste complete au-dessus du tableau. Au-dela de 10 resultats, indication de troncature sans requete de comptage supplementaire.
- Les dimensions deja enregistrees par utilisateur priment sur les nouvelles valeurs par defaut. Redimensionner les widgets existants ou les supprimer puis les ajouter de nouveau. Les tableaux natifs ne sont pas modifies.
- Les resultats restent accessibles via le defilement natif du widget et le lien vers la liste complete.

## Fonctionnement

- **Quick IP Search** : adresse IPv4/IPv6 exacte sans masque, réseau CIDR (IP du réseau), IP partielle (début d'adresse), DNS, description. Colonnes : IP, DNS, VRF, statut, description.
- **Prefix Search** : préfixe, IP contenue dans un préfixe ou description selon le filtre natif. Colonnes : préfixe, VRF, statut, description.
- **Device Search** : équipements physiques (pas les VM), filtre natif par nom, numéro de série, asset tag, etc. Colonnes : équipement, site, série, statut, description.
- Recherche après 400 ms de saisie, ou bouton Search/Entrée. De 2 à 128 caractères, maximum 10 résultats, lien vers la liste native filtrée. Une IP complète est interprétée comme exacte ; pour rechercher par début d'adresse, terminer par un point ou un deux-points si applicable.
- Authentification par session NetBox, permissions de consultation et restrictions par objet. Les noms de VRF et de site sont aussi filtrés par leurs propres permissions. Pas de token, de modèle, de migration propre au plugin, de fichier JavaScript ni de service externe.

### Raccourci Grille IP

Chaque résultat de Prefix Search propose un bouton **Grille IP**, vers `/plugins/ipam-grid/prefix/<id>/grid/`, construit à partir de la clé primaire du préfixe retourné par la recherche. Par exemple, le préfixe 123 ouvre `/plugins/ipam-grid/prefix/123/grid/`. Le plugin [NetBox Prefix Gridview](https://github.com/Enkre7/netbox-prefix-gridview) doit être installé et les permissions de la page cible restent applicables. Le lien est relatif au domaine et s'ouvre dans le même onglet.

### Mise à jour depuis la version 0.1.5

Pour une installation classique, installer le nouveau dossier source avec `sudo /opt/netbox/venv/bin/python -m pip install --upgrade /opt/netbox_quick_search_source`, après avoir remplacé le dossier source existant ; conserver le même chemin dans `local_requirements.txt`, exécuter `manage.py check` et redémarrer les services comme ci-dessous. Pour Docker, remplacer le dossier source référencé dans le Dockerfile, reconstruire l'image et recréer les services. Conserver les entrées `PLUGINS` et mettre à jour `DEFAULT_DASHBOARD` avec le nouveau layout fourni : les classes de widgets restent inchangées. Aucune migration supplémentaire n'est nécessaire.

## Installation classique

Cloner le dépôt dans un emplacement persistant :

```bash
git clone https://github.com/Enkre7/netbox-quick-search.git /opt/netbox_quick_search_source
```

Si le plugin est déjà installé, conserver le chemin des sources et mettre à jour le dépôt selon votre procédure.

```bash
sudo /opt/netbox/venv/bin/python -m pip install /opt/netbox_quick_search_source
```

Ajouter le chemin absolu du paquet source dans `/opt/netbox/local_requirements.txt` pour conserver le plugin aux prochaines mises à jour (sans effacer le contenu actuel).

Dans `/opt/netbox/netbox/netbox/configuration.py`, ajouter le nom à la liste existante `PLUGINS`, par exemple :

```python
PLUGINS = [
    "netbox_quick_search",
]
```

Ne pas remplacer les autres plugins. Aucun paramètre `PLUGINS_CONFIG` n'est requis.

```bash
cd /opt/netbox/netbox
sudo /opt/netbox/venv/bin/python manage.py check
sudo systemctl restart netbox netbox-rq
```

Les noms de service peuvent différer selon l'installation. Aucune migration ou collecte de fichiers statiques supplémentaire n'est requise pour ce plugin seul.

## Installation Docker (netbox-docker)

Décompresser ce dossier à la racine du dépôt netbox-docker. Adapter le Dockerfile existant si des plugins sont déjà installés. Exemple `Dockerfile-Plugins` :

```dockerfile
ARG NETBOX_BASE_IMAGE
FROM ${NETBOX_BASE_IMAGE}
COPY netbox-quick-search-0.1.6 /opt/quick-search
RUN /usr/local/bin/uv pip install --no-deps /opt/quick-search
```

Utiliser exactement le tag de votre image actuelle, obtenu par `docker compose config --images`. Exemple d'ajout à `docker-compose.override.yml` (fusionner avec le fichier existant) :

```yaml
services:
  netbox:
    image: netbox-quick-search:local
    build:
      context: .
      dockerfile: Dockerfile-Plugins
      args:
        NETBOX_BASE_IMAGE: ${NETBOX_BASE_IMAGE:?Set the current NetBox image}
  netbox-worker:
    image: netbox-quick-search:local
```

Si votre version possède d'autres services utilisant l'image NetBox, utiliser la même image personnalisée pour eux aussi. Dans `configuration/plugins.py` (ou votre fichier de configuration monté), ajouter `netbox_quick_search` à `PLUGINS`. Ne pas supprimer les plugins existants.

```bash
export NETBOX_BASE_IMAGE='netboxcommunity/netbox:<your-current-tag>'
docker compose build netbox
docker compose run --rm --no-deps --entrypoint /opt/netbox/venv/bin/python netbox /opt/netbox/netbox/manage.py check
docker compose up -d --force-recreate netbox netbox-worker
```

Remplacer le tag fictif avant exécution. Le check nécessite les services de base (PostgreSQL/Redis) accessibles si l'instance les sollicite. Pour une image ancienne sans uv, utiliser `/opt/netbox/venv/bin/python -m pip install --no-deps /opt/quick-search` si pip est présent. Avec un Dockerfile personnalisé existant, conserver les instructions des autres plugins.

## Ajouter les widgets

Se connecter, ouvrir le tableau d'accueil, cliquer sur Unlock Dashboard puis Add Widget. Ajouter Quick IP Search (12 colonnes), Prefix Search et Device Search (6 colonnes chacun), puis verrouiller le tableau. La taille est ajustable par utilisateur.

Pour définir le tableau par défaut, copier le contenu de `dashboard_config.py.example` dans la configuration NetBox, en l'adaptant. L'exemple contient les dix widgets de demonstration ; adapter les paramètres propres à l'instance si nécessaire. Les tableaux déjà enregistrés ne sont pas modifiés automatiquement : ajouter les widgets manuellement ou utiliser la réinitialisation du tableau si disponible dans votre version. Une réinitialisation supprime les personnalisations précédentes.

## Validation avant production

Les tests unitaires autonomes ne nécessitent pas Django :

```bash
python -m unittest discover -s tests -v
```

Sur une instance de test : vérifier le chargement du tableau, les trois widgets, le rendu HTMX, le lien vers chaque fiche, la liste complète et le bouton Grille IP (y compris les droits sur la grille cible). Tester une IP connue exacte (sans masque), IPv6, un CIDR, un début d'adresse, un DNS, une absence de résultat et une recherche large (>10). Vérifier que deux widgets du même type n'interfèrent pas. Avec un compte non administrateur restreint à certains objets, confirmer l'absence des objets interdits et des noms de VRF/sites non autorisés. Vérifier également l'URL de recherche directe `/plugins/quick-search/search/ip/?q=...` avec ce compte. Le comportement des filtres natifs de Device Search est celui de la version de NetBox utilisée.

## Désinstallation

Supprimer les widgets des tableaux utilisateurs et de `DEFAULT_DASHBOARD` avant de désactiver le plugin, afin d'éviter les références à des classes non enregistrées. Retirer le plugin de `PLUGINS` et des exigences locales, puis désinstaller le paquet ou reconstruire l'image Docker sans celui-ci. Redémarrer les services. Le plugin ne modifie pas les données IPAM/DCIM.

## Références techniques

- https://netbox.readthedocs.io/en/stable/plugins/development/dashboard-widgets/
- https://netbox.readthedocs.io/en/stable/configuration/default-values/
- https://github.com/netbox-community/netbox/tree/v4.5.10/netbox/extras/dashboard
- https://github.com/netbox-community/netbox/blob/v4.5.10/netbox/ipam/filtersets.py
- https://github.com/netbox-community/netbox-docker/wiki/Using-Netbox-Plugins
