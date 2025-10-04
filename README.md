````markdown
# 🌧️ Weather & Outfit Advisor

## Description du Projet

**Weather & Outfit Advisor** est une application web simple développée avec **Flask** (Python) qui permet aux utilisateurs d'obtenir les conditions météorologiques détaillées pour n'importe quelle ville dans le monde et de recevoir une recommandation vestimentaire basée sur la température et le type de temps.

Le projet utilise l'API externe **OpenWeatherMap** pour récupérer les données en temps réel.

## 🚀 Fonctionnalités (V1.2)

* **Recherche par Ville :** Formulaire de recherche simple et efficace.
* **Affichage Détaillé :** Température, ressenti, humidité, pression, vitesse/direction du vent, lever et coucher du soleil.
* **Icône Météo :** Affichage de l'icône OpenWeatherMap correspondante.
* **Logique Vestimentaire :** Algorithme Python (`recommander_tenue`) pour générer un conseil précis (pull, manteau, parapluie, etc.).
* **Gestion d'Erreurs :** Affichage de messages spécifiques pour les villes introuvables (`404`) ou les problèmes d'authentification API.

---

## 📂 Structure du Projet

```
weather_advisor/
├── static/
│   └── css/
│       └── style.css       # Style du formulaire et de l'affichage
├── templates/
│   └── index.html          # Template HTML principal (avec Jinja2)
├── app.py                  # Fichier principal Flask, routage, logique API
├── config.py               # Configuration de la clé API (IGNORÉ par Git)
└── requirements.txt        # Liste des dépendances Python

```
---

## 🛠️ Installation et Exécution

### Pré-requis

* **Python 3.8+**
* **pip**

### 1. Cloner le Projet

```bash
git clone [https://github.com/erwan-git032/weather_outfit_advisor.git](https://github.com/erwan-git032/weather_outfit_advisor.git)
cd weather_advisor
````

### 2\. Créer et Activer l'Environnement Virtuel

```bash
python -m venv venv
# Activation (Linux/macOS)
source venv/bin/activate
# Activation (Windows)
.\venv\Scripts\activate
```

### 3\. Installation des Dépendances

```bash
pip install -r requirements.txt
```

### 4\. Configuration de la Clé API (Sécurité Cruciale) ⚠️

Pour des raisons de sécurité, le fichier **`config.py`** est ignoré par Git. Vous devez le créer manuellement.

1.  Obtenez une clé API gratuite sur le site d'OpenWeatherMap.
2.  Créez un fichier nommé **`config.py`** à la racine de votre projet (`weather_advisor/`).
3.  Ajoutez le code suivant, en remplaçant le placeholder par votre vraie clé :


```python
# config.py

API_KEY = "VOTRE_CLE_API_SECRETE_ICI" 
WEATHER_URL = "[http://api.openweathermap.org/data/2.5/weather](http://api.openweathermap.org/data/2.5/weather)"
```

### 5\. Lancement de l'Application

Assurez-vous que votre environnement virtuel est activé, puis lancez le serveur Flask :

```bash
python app.py
```

Accédez à l'application dans votre navigateur : **`http://127.0.0.1:5000/`**.

## Auteur

Axel Erwan: [https://github.com/erwan-git032](https://github.com/erwan-git032)





