
# 📩 ai_mail

**ai_mail** est un outil Python permettant de parser des fichiers `.eml` (emails), d'en extraire les métadonnées, le contenu, les pièces jointes et les informations de thread, puis d’exporter le tout dans un tableau structuré (`CSV` ou `Excel`).  
Le projet est conçu pour être utilisé en ligne de commande, packagé proprement, testé et compilé avec [Nuitka](https://nuitka.net).

---

## 📦 Packaging & utilisation avec le script `ai-mail`

---

### Installation de la wheel

```bash
pip install dist/ai_mail-0.1.0-py3-none-any.whl
````

---

### Utilisation du CLI via le script `ai-mail`

Vous pouvez lancer l'outil en ligne de commande simplement avec :

```bash
ai-mail ./tests/test_data/test_mail.eml --output result.csv
```

---

### Exemple d’utilisation dans un script Python (après installation)

```python
from ai_mail.core import collect_email_files, parse_email_files, generate_pdf

# Collecter les fichiers email
files = collect_email_files("./tests/test_data")

# Parser les emails en DataFrame et entrées brutes
df, raw_entries = parse_email_files(files)

print(df.head())  # Aperçu du DataFrame

# Générer un PDF depuis les entrées brutes (optionnel)
generate_pdf(raw_entries, output_path="result.pdf")
```

---

Ainsi, grâce au `entry_point` `ai-mail` défini dans `pyproject.toml`, vous pouvez utiliser votre outil en CLI comme un vrai binaire, et importer les fonctions du package dans vos scripts Python.

---

## 🌐 API & Intégration Django

Le projet intègre une API REST légère basée sur **Django Ninja** pour permettre l'accès aux fonctionnalités de parsing des emails via HTTP.

### Fonctionnalités de l'API

* Upload d’un fichier `.eml` ou chemin vers un fichier sur le serveur
* Extraction des métadonnées, corps, pièces jointes et thread
* Retour des résultats en JSON structuré
* Possibilité d’intégrer facilement dans un backend Django existant

### Architecture

* Le dossier `my_django_project/` contient un projet Django configuré avec :

  * Les routes API dans `urls.py`
  * La configuration des tâches asynchrones avec **Dramatiq** dans `settings.py`
  * Points d’entrée ASGI et WSGI pour déploiement sync/async

### Exemple d’appel API (via `curl`)

```bash
curl -X POST "http://localhost:8000/api/parse_email/" \
     -F "file=@/chemin/vers/email.eml"
```

Réponse JSON exemple :

```json
{
  "file_name": "email.eml",
  "from": "expediteur@example.com",
  "to": ["dest1@example.com", "dest2@example.com"],
  "subject": "Sujet de test",
  "body": "Corps du message...",
  "attachments": ["fichier1.pdf", "image2.png"],
  "thread_position": 1
}
```

---

## 🧱 Structure du projet

```
ai_mail/
├── ai_mail/                 # Package principal
│   ├── __init__.py          # Initialise le package ai_mail
│   ├── core.py              # Fonctions principales de parsing et logique métier
│   ├── utils.py             # Fonctions d’aide générales (ex : gestion fichiers, utilitaires)
│   ├── api.py               # Définition des endpoints API (Django Ninja, routes, sérialisation)
│   ├── tasks.py             # Tâches asynchrones (workers Dramatiq, traitement en background)
│   └── main.py              # Point d’entrée CLI principal (script exécutable)
│
├── notebooks/               # Notebooks Jupyter pour tests et exploration
│   ├── ai_mail_test.ipynb   # Exemple de notebook pour tests interactifs
│   └── utils.py             # Fonctions utilitaires spécifiques aux notebooks (optionnel)
│
├── scripts/                 # Scripts indépendants, par ex. pour traitements batch
│   └── batch_parse.py       # Exemple : boucle sur plusieurs fichiers email
│
├── my_django_project/       # Projet Django avec config et routes API
│   ├── settings.py          # Configuration Django + intégration Dramatiq
│   ├── urls.py              # Inclusion des routes API (ninja etc)
│   ├── wsgi.py              # Interface WSGI (déploiement serveur classique)
│   └── asgi.py              # Interface ASGI (support async, websockets, etc)
│
├── tests/                   # Tests unitaires
│   ├── __init__.py
│   ├── test_core.py         # Tests sur core.py (parsing, logique métier)
│   └── test_data/           # Données tests (ex : emails exemples)
│        └── test_mail.eml
│
├── pyproject.toml           # Configuration du package / environnement
├── README.md                # Documentation principale
├── .gitignore               # Fichiers à ignorer par git
└── CHANGELOG.md             # Historique des modifications
```

---

## ✅ Fonctionnalités

* 📬 Lecture des fichiers `.eml`
* 📎 Extraction des pièces jointes
* 🧠 Détection de threads dans le corps du mail
* 🪪 Récupération des champs : `From`, `To`, `Subject`, `Date`, `Message-ID`, etc.
* 📄 Export CSV ou Excel (`.xlsx`)
* 🧪 Tests unitaires intégrés
* 🧵 Extraction automatique des segments de conversation
* 🌐 API REST via Django Ninja
* ⚙️ Traitement asynchrone via Dramatiq (workers background)

---

## 🚀 Installation

### Pour le développement

```bash
git clone https://github.com/ton-utilisateur/ai_mail.git
cd ai_mail
pip install -e .
```

---

## 🧪 Exécuter les tests

```bash
pytest tests/
```

---

## 🧰 Utilisation

```bash
python main.py path/to/email.eml --output result.csv
```

Options supplémentaires :

* `--output result.xlsx` pour un export Excel
* `--verbose` pour activer les logs détaillés

---

## 🗃️ Champs extraits

| Champ              | Description                 |
| ------------------ | --------------------------- |
| `file_name`        | Nom du fichier EML          |
| `Date`             | Date du message             |
| `From`, `To`, `CC` | Expéditeur et destinataires |
| `BCC`              | Copie cachée                |
| `Subject`          | Sujet du message            |
| `Body`             | Corps du message (texte)    |
| `Body_HTML`        | Corps du message (HTML)     |
| `Body_Snippet`     | Extrait court               |
| `Attachments`      | Booléen                     |
| `Attachment_Names` | Liste des fichiers attachés |
| `Has_Attachments`  | Booléen alternatif          |
| `Message_ID`       | Identifiant du message      |
| `In_Reply_To`      | Message auquel on répond    |
| `Thread_Position`  | Position dans la chaîne     |

---

## 🧊 Compilation avec Nuitka (binaire standalone)

```bash
pip install nuitka
nuitka --follow-imports --onefile main.py
./main path/to/email.eml --output result.csv
```

---

## 📦 Packaging

Le projet utilise `pyproject.toml`. Pour construire et publier :

```bash
pip install build twine
python -m build
twine upload dist/*
```

---

## 🔧 Dépendances

* Python ≥ 3.8
* `pandas`
* `openpyxl` (pour l’export Excel)
* `pytest` (pour les tests)
* `email` (standard library)
* `django`
* `django-ninja`
* `dramatiq`

---

## 🧹 `.gitignore`

Inclut :

* `__pycache__/`
* `*.pyc`
* `*.egg-info/`
* `*.eml` (hors `tests/test_data/`)
* `.pytest_cache/`
* `dist/`, `build/`

---

## ✍️ Auteur

**Antoine Brias**
[Sustainable Ecosystem & Environmental Data Scientist](https://linkedin.com/in/antoinebrias)
🔗 [GitHub](https://github.com/ton-utilisateur)

---

## 🗓️ Journal des modifications

Voir [`CHANGELOG.md`](./CHANGELOG.md)

```
```
