# NetBox Quick Search

Plugin NetBox permettant de rechercher rapidement des adresses IP, des préfixes et des équipements depuis le tableau d'accueil.

## Fonctionnalités

- **Quick IP Search** : recherche par IP, DNS, description ou CIDR.
- **Prefix Search** : recherche de préfixes avec accès direct à la Grille IP.
- **Device Search** : recherche d'équipements par nom, numéro de série ou asset tag.

Les résultats apparaissent pendant la saisie et donnent accès aux fiches NetBox. La recherche respecte les permissions NetBox. Le bouton Grille IP nécessite le plugin [NetBox IPAM Grid](https://github.com/Enkre7/netbox-prefix-gridview).

## Installation

Sur une installation classique de NetBox :

```bash
git clone https://github.com/Enkre7/netbox-quick-search.git /opt/netbox_quick_search_source
/opt/netbox/venv/bin/python -m pip install /opt/netbox_quick_search_source
```

Dans `/opt/netbox/netbox/netbox/configuration.py`, ajouter le plugin à la liste existante :

```python
PLUGINS = [
    "netbox_quick_search",
]
```

Conserver les autres plugins déjà configurés. Ajouter également cette ligne dans `/opt/netbox/local_requirements.txt` :

```text
/opt/netbox_quick_search_source
```

Appliquer la configuration :

```bash
cd /opt/netbox/netbox
/opt/netbox/venv/bin/python manage.py check && systemctl restart netbox netbox-rq
```

## Utilisation

Depuis le tableau d'accueil, débloquer le dashboard et ajouter les trois widgets via **Add Widget**.

Le fichier [dashboard_config.py.example](dashboard_config.py.example) contient un exemple de tableau d'accueil par défaut. Adapter son contenu dans `configuration.py`. Les dashboards déjà enregistrés ne sont pas remplacés automatiquement.

## Mise à jour

```bash
git -C /opt/netbox_quick_search_source pull --ff-only
/opt/netbox/venv/bin/python -m pip install --upgrade --force-reinstall /opt/netbox_quick_search_source
cd /opt/netbox/netbox
/opt/netbox/venv/bin/python manage.py check && systemctl restart netbox netbox-rq
```
