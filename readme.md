# Documentation Technique - Projet Mobile Backend

**Date:** Mai 2026  
**Version:** 1.0  
**Type:** API REST Flask

---

## Table des Matières

1. [Vue d'ensemble](#vue-densemble)
2. [Architecture](#architecture)
3. [Technologies utilisées](#technologies-utilisées)
4. [Installation et Configuration](#installation-et-configuration)
5. [Endpoints API](#endpoints-api)
6. [Modèle de Données](#modèle-de-données)
7. [Authentification](#authentification)
8. [Gestion des Erreurs](#gestion-des-erreurs)

---

## Vue d'ensemble

Le projet **Projet Mobile Backend** est une API REST développée avec Flask qui permet de gérer une plateforme de services en ligne reliant des **clients** et des **freelancers**.

### Objectifs principaux :
- Gestion des comptes utilisateurs (clients et freelancers)
- Création et gestion des offres de service
- Gestion des propositions entre clients et freelancers
- Système d'acceptation/rejet de propositions
- Génération de statistiques sur la plateforme
- Envoie de messages entre clients et freelancers
---

## Architecture

### Structure du Projet

```
projet-mobile-backend/
├── app.py                    # Application principale Flask
├── requirements.txt          # Dépendances Python
├── routes/
│   ├── login.py             # Authentification
│   ├── signup.py            # Création de comptes
│   ├── ajout.py             # Création d'offres et services
│   ├── afficher.py          # Récupération des données
│   ├── offreservicecompte.py # affichage des offres et des services pour chaque client/freelancer
│   ├── accepter.py          # Validation des offres/services/comptes freelancer,client par l'Admin
│   ├── rejeter.py           # Rejet de des offres/services/comptes freelancer,client par l'Admin
│   ├── statistiques.py      # Statistiques globales
│   └── userdata.py          # Gestion des données utilisateur(client/freelancer)
└── venv/                     # Environnement virtuel
```

### Pattern d'Architecture

- **Framework:** Flask avec Blueprints
- **Base de données:** MongoDB
- **Authentification:** JWT (JSON Web Tokens)
- **Pattern CORS:** Activé pour les requêtes cross-origin

---

## Technologies utilisées

### Dépendances

| Package | Version | Utilisation |
|---------|---------|------------|
| Flask | 3.0.3 | Framework web |
| Flask-Cors | 4.0.1 | Gestion des requêtes CORS |
| Flask-JWT-Extended | 4.6.0 | Authentification JWT |
| PyMongo | 4.8.0 | Client MongoDB |
| python-dotenv | 1.0.1 | Configuration d'environnement |
| requests | 2.32.3 | Requêtes HTTP |

### Configuration de l'Application

```python
# Configuration principale (app.py)
- JWT_SECRET_KEY: 'secret123'
- JWT_ACCESS_TOKEN_EXPIRES: 3 heures
- CORS: Activé
- DEBUG: True (développement)
```

---

## Installation et Configuration

### Prérequis

- Python 3.8+
- MongoDB en local ou distant
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Cloner le repository:**
   ```bash
   git clone <repository_url>
   cd projet-mobile-backend
   ```

2. **Créer un environnement virtuel:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   # ou
   venv\Scripts\activate  # Windows
   ```

3. **Installer les dépendances:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configurer MongoDB:**
   ```
   URL par défaut: mongodb://localhost:27017/
   Base de données: mydb
   ```

5. **Lancer l'application:**
   ```bash
   python app.py
   ```

L'API sera accessible à `http://localhost:5000`

---

## Endpoints API

### 1. Authentification

#### Login Client
- **Route:** `POST /login/loginclient`
- **Description:** Authentifier un client
- **Body:**
  ```json
  {
    "email": "client@example.com",
    "password": "password123"
  }
  ```
- **Response (200):**
  ```json
  {
    "jwt": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
  }
  ```
- **Erreurs:** 404 (utilisateur non trouvé), 401 (mot de passe invalide), 500 (erreur serveur)

#### Login Freelancer
- **Route:** `POST /login/loginfreel`
- **Description:** Authentifier un freelancer
- **Body:**
  ```json
  {
    "email": "freelancer@example.com",
    "password": "password123"
  }
  ```
- **Response:** Même structure que login client

#### Login Admin
- **Route:** `POST /login/loginadmin`
- **Description:** Authentifier un administrateur

---

### 2. Inscription

#### Créer un Compte Client
- **Route:** `POST /signup/signclient`
- **Description:** Créer un nouveau compte client
- **Body:**
  ```json
  {
    "nom": "Dupont",
    "prenom": "Jean",
    "email": "jean.dupont@example.com",
    "password": "secure_password",
    "profession": "Développeur Web"
  }
  ```
- **Response (201):**
  ```json
  {
    "message": "user added"
  }
  ```

#### Créer un Compte Freelancer
- **Route:** `POST /signup/signfreelancer`
- **Description:** Créer un nouveau compte freelancer
- **Body:**
  ```json
  {
    "nom": "Martin",
    "prenom": "Sophie",
    "email": "sophie.martin@example.com",
    "password": "secure_password",
    "profession": "Designer Graphique",
    "bio": "Designer avec 5 ans d'expérience",
    "competances": ["Photoshop", "Illustrator", "Figma"],
    "cv": "<url_ou_contenu_cv>",
    "portfolio": "<url_portfolio>"
  }
  ```
- **Response (201):**
  ```json
  {
    "message": "freelancer added"
  }
  ```

---

### 3. Gestion des Offres et Services

#### Ajouter une Offre (Client)
- **Route:** `POST /ajout/ajoutoffre`
- **Authentification:** Requise (JWT)
- **Description:** Créer une nouvelle offre de travail
- **Body:**
  ```json
  {
    "titre": "Développement site web e-commerce",
    "description": "Besoin d'un site e-commerce pour mon business",
    "budget": 2000,
    "delais": "1 mois",
    "tags": "ecommerce"
  }
  ```
- **Response (201):**
  ```json
  {
    "message": "offre added"
  }
  ```

#### Ajouter un Service (Freelancer)
- **Route:** `POST /ajout/ajoutservice`
- **Authentification:** Requise (JWT)
- **Description:** Créer un nouveau service à proposer
- **Body:**
  ```json
  {
    "titre": "Développement Frontend React",
    "prix": 50,
    "tags": "react"
  }
  ```
- **Response (201):**
  ```json
  {
    "message": "service added"
  }
  ```

#### Afficher Tous les Services
- **Route:** `GET /afficher/services`
- **Description:** Récupérer tous les services disponibles
- **Response (200):**
  ```json
  [
    {
      "_id": "507f1f77bcf86cd799439011",
      "titre": "Service 1",
      "prix": 50,
      "tags": "react",
      "statut": "accepte",
      "nom_free": "Martin",
      "prenom_free": "Sophie"
    }
  ]
  ```

#### Afficher Services par Catégorie
- **Route:** `GET /afficher/services/categorie/<tags>`
- **Description:** Récupérer les services par catégorie (tags)
- **Paramètre:** `tags` - Catégorie du service
- **Response (200):** Liste des services filtrés

#### Afficher Détails d'un Service
- **Route:** `GET /afficher/services/<id>`
- **Description:** Récupérer les détails complets d'un service

---

### 4. Gestion Personnelle (Offres/Services du Compte)

#### Mes Offres (Client)
- **Route:** `GET /offreservicecompte/offre`
- **Authentification:** Requise (JWT)
- **Description:** Récupérer toutes les offres du client connecté
- **Response (200):** Liste des offres du client

#### Mes Services (Freelancer)
- **Route:** `GET /offreservicecompte/service`
- **Authentification:** Requise (JWT)
- **Description:** Récupérer tous les services du freelancer connecté
- **Response (200):** Liste des services du freelancer

---

### 5. Gestion des Propositions

#### Accepter une Proposition
- **Route:** `POST /accepter/accepter`
- **Authentification:** Requise (JWT)
- **Description:** Accepter une proposition
- **Body:**
  ```json
  {
    "id_proposition": "507f1f77bcf86cd799439011"
  }
  ```

#### Rejeter une Proposition
- **Route:** `POST /rejeter/rejeter`
- **Authentification:** Requise (JWT)
- **Description:** Rejeter une proposition
- **Body:**
  ```json
  {
    "id_proposition": "507f1f77bcf86cd799439011"
  }
  ```

---

### 6. Statistiques

#### Récupérer les Statistiques Globales
- **Route:** `GET /statistiques/stas`
- **Description:** Obtenir les statistiques de la plateforme
- **Response (200):**
  ```json
  {
    "nbrcli": 45,
    "nbrfr": 30,
    "nbrser": 120,
    "nbrofr": 85
  }
  ```
- **Champs:**
  - `nbrcli`: Nombre de clients
  - `nbrfr`: Nombre de freelancers
  - `nbrser`: Nombre de services
  - `nbrofr`: Nombre d'offres

---

### 7. Gestion des Données Utilisateur

#### Récupérer Profil Utilisateur
- **Route:** `GET /userdata/getuserdata`
- **Authentification:** Requise (JWT)
- **Description:** Récupérer les données du profil connecté

#### Mettre à Jour Profil Utilisateur
- **Route:** `PUT /userdata/updateuser`
- **Authentification:** Requise (JWT)
- **Description:** Mettre à jour les informations du profil

---

## Modèle de Données

### Collections MongoDB

#### Collection: `client`
```javascript
{
  "_id": ObjectId,
  "nom": String,
  "prenom": String,
  "email": String (unique),
  "password": String (hachéisé),
  "profession": String,
  "statut": String // "encours", "accepte", "rejet"
}
```

#### Collection: `freelancer`
```javascript
{
  "_id": ObjectId,
  "nom": String,
  "prenom": String,
  "email": String (unique),
  "password": String (hachéisé),
  "profession": String,
  "statut": String,
  "bio": String,
  "competances": Array,
  "cv": String (URL ou contenu),
  "portfolio": String (URL)
}
```

#### Collection: `offre`
```javascript
{
  "_id": ObjectId,
  "titre": String,
  "description": String,
  "budget": Number,
  "delais": String,
  "tags": String,
  "id_cli": ObjectId,
  "statut": String // "enattente", "accepte", "rejet"
}
```

#### Collection: `service`
```javascript
{
  "_id": ObjectId,
  "titre": String,
  "prix": Number,
  "tags": String,
  "id_fre": ObjectId,
  "statut": String // "enattente", "accepte", "rejet"
}
```

#### Collection: `proposition`
```javascript
{
  "_id": ObjectId,
  "id_offre": ObjectId,
  "id_service": ObjectId,
  "statut": String // "enattente", "accepte", "rejete"
}
```

#### Collection: `admin`
```javascript
{
  "_id": ObjectId,
  "email": String (unique),
  "password": String (hachéisé)
}
```

---

## Authentification

### Système JWT

L'application utilise **JWT (JSON Web Tokens)** pour l'authentification.

### Flux d'Authentification

1. **Login:** L'utilisateur envoie ses identifiants (email + mot de passe)
2. **Vérification:** L'API vérifie les identifiants dans MongoDB
3. **Token Génération:** Un JWT est généré contenant:
   - `identity`: Email de l'utilisateur
   - `id`: ID MongoDB de l'utilisateur
4. **Transmission:** Le token est retourné à l'utilisateur
5. **Utilisation:** Le client envoie le token dans le header `Authorization: Bearer <token>`

### Configuration JWT

- **Secret Key:** `secret123`
- **Durée d'expiration:** 3 heures
- **Claims personnalisées:** `id` (MongoDB ObjectId)

### Utilisation dans les Requêtes Protégées

```bash
curl -H "Authorization: Bearer <jwt_token>" \
     http://localhost:5000/ajout/ajoutoffre
```

### Décorateur Flask

```python
@jwt_required()
def protected_endpoint():
    claims = get_jwt()
    user_id = claims.get('id')
    # ...
```

---

## Gestion des Erreurs

### Codes HTTP Utilisés

| Code | Signification | Exemple |
|------|---------------|---------|
| 200 | Succès | Récupération de données |
| 201 | Créé | Nouvel utilisateur/offre créée |
| 400 | Mauvaise requête | Données invalides |
| 401 | Non autorisé | Mot de passe incorrect |
| 404 | Non trouvé | Utilisateur inexistant |
| 500 | Erreur serveur | Exception non gérée |

### Format d'Erreur Standard

```json
{
  "error": "Description de l'erreur",
  "details": "Détails techniques"
}
```

### Gestion des Exceptions

L'application utilise des try-catch pour capturer les exceptions et retourner des réponses cohérentes:

```python
try:
    # Traitement
except Exception as e:
    return jsonify({'error': str(e)}), 500
```

---

## Recommandations de Sécurité

### À Implémenter

1. **Validation des Données**
   - Valider tous les inputs utilisateur
   - Utiliser des schémas de validation (ex: marshmallow)

2. **Sécurité du Mot de Passe**
   - ✓ Hachage avec werkzeug (déjà implémenté)
   - À améliorer: Ajouter un salt de bonne taille

3. **Gestion des Secrets**
   - Utiliser des variables d'environnement pour les secrets
   - Utiliser python-dotenv (déjà dans requirements.txt)

4. **HTTPS**
   - En production: Forcer HTTPS
   - Implémenter SSL/TLS

5. **Rate Limiting**
   - Implémenter un rate limiter pour éviter les abus
   - Utiliser Flask-Limiter

6. **Logging**
   - Ajouter un système de logging
   - Monitorer les accès et erreurs

---

## Guide de Développement

### Structure d'une Route

```python
from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt

# Créer un blueprint
mon_bp = Blueprint('mon_module', __name__)

# Configurer la connexion MongoDB
uri = "mongodb://localhost:27017/"
client = MongoClient(uri)
database = client.get_database("mydb")
ma_collection = database.get_collection("ma_collection")

# Définir une route
@mon_bp.route('/ma_route', methods=['POST'])
@jwt_required()  # Si authentification requise
def ma_fonction():
    try:
        data = request.get_json()
        claims = get_jwt()
        user_id = claims.get('id')
        
        # Traitement
        result = ma_collection.insert_one(data)
        
        return jsonify({"message": "Succès"}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Enregistrer dans app.py
app.register_blueprint(mon_bp, url_prefix='/mon_module')
```

### Ajouter une Nouvelle Fonctionnalité

1. Créer un nouveau fichier dans `routes/`
2. Implémenter le blueprint
3. Ajouter les imports dans `app.py`
4. Enregistrer le blueprint avec `app.register_blueprint()`

---

## Tests et Validation

### Outils Recommandés

- **Postman:** Pour tester les endpoints
- **pytest:** Pour les tests unitaires
- **MongoDB Compass:** Pour explorer la base de données

### Exemple de Test avec curl

```bash
# Créer un client
curl -X POST http://localhost:5000/signup/signclient \
  -H "Content-Type: application/json" \
  -d '{
    "nom": "Dupont",
    "prenom": "Jean",
    "email": "jean@example.com",
    "password": "pwd123",
    "profession": "Dev"
  }'

# Login
curl -X POST http://localhost:5000/login/loginclient \
  -H "Content-Type: application/json" \
  -d '{
    "email": "jean@example.com",
    "password": "pwd123"
  }'
```

---

## Dépannage

### Problèmes Courants

1. **Connexion MongoDB échouée**
   - Vérifier que MongoDB est en cours d'exécution
   - Vérifier l'URI de connexion
   - Vérifier les permissions

2. **Token JWT expiré**
   - Réduire le délai d'expiration pour les tests
   - Implémenter un refresh token

3. **CORS errors**
   - Flask-CORS est activé par défaut
   - Vérifier les origins autorisées si besoin

---

## Améliorations Futures

1. **Pagination:** Ajouter la pagination pour les listes
2. **Filtrage Avancé:** Implémenter des filtres complexes
3. **Search:** Ajouter une recherche full-text
4. **Notifications:** Système de notifications en temps réel
5. **Reviews:** Système d'évaluation et d'avis
6. **Messaging:** Chat entre clients et freelancers
7. **Paiements:** Intégration d'une passerelle de paiement
8. **Analytics:** Dashboard analytique

---

## Conclusion

Cette documentation fournit une vue complète de l'architecture, des fonctionnalités et de l'utilisation de l'API Mobile Backend. Pour toute question ou amélioration, consulter les fichiers source ou contacter l'équipe de développement.

---

**Dernière mise à jour:** Mai 2026  
**Auteur:** Équipe Développement
