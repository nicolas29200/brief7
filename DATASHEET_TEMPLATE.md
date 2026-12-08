# Datasheet for Dataset — Modèle Standard (Gebru et al., 2021)

> **Référence** : Gebru, T., Morgenstern, J., Vecchione, B., Vaughan, J. W., Wallach, H., Daumé III, H., & Crawford, K. (2021). *Datasheets for Datasets*. Communications of the ACM, 64(12), 86-92.  
> **Objectif** : Documenter la traçabilité, la représentativité, les biais potentiels, les droits d'usage et la gouvernance d'un jeu de données destiné à l'IA/ML (conformité AI Act & RGPD).

---

## 1. Motivation (Motivation)

* **Pourquoi ce jeu de données a-t-il été créé ?**  
Il a été créé pour prédire les frais médicaux en fonction de caractéristiques démographiques et de santé. 
* **Qui l'a créé ?**  
* (mirichoi0218 sur Kaggle). Le dataset a été publié sur Kaggle pour s'entrainer au ML.

* **Qui a financé la création du jeu de données ?**  
Données publiques provenant de sources libres sur les caractéristiques d'assurance médicale personnelle aux États-Unis. 
Ce dataset est utilisé dans un livre : 'Machine Learning with R' par Brett Lantz. 

* **Autres remarques sur la motivation :**  
L'utilisateur a voulu mettre à disposition de tous ce dataset utilisé dans un livre.

---

## 2. Composition (Composition)

* **Que représentent les instances du dataset ?**  
Chaque ligne représente une personne assurée avec ses caractéristiques personnelles (âge, sexe, région), ses données de santé (BMI, nb enfants, fumeur) et les charges médicales.

* **Combien d'instances contient le dataset ?**  
1 338 individus au total. P

* **Le dataset est-il un échantillon d'un ensemble plus large ?**  
Il reprend les données du jeu de données de kaggle avec les différentes améliorations qui ont pu etre réalisées


* **Quelles sont les caractéristiques (features) de chaque instance ?**  
  - `age` : Int - Age en années 
  - `sexe` : String - Sexe : 'male' ou 'female'
  - `bmi` : Float - Indice de Masse Corporelle
  - `nb_enfants` : Int - Nombre d'enfants à charge 
  - `fumeur` : Bool - Statut fumeur 
  - `region` : Strings - Régions
  - `charges` : Float - Frais médicaux 

* **Y a-t-il des données manquantes ?**  
Non, le dataset est complet (0 valeurs NaN). Aucune valeur manquante détectée lors de l'analyse exploratoire.

* **Les relations entre les instances sont-elles explicitées ?**  
Les instances sont indépendantes.

* **Y a-t-il des splits officiels (train / dev / test) ?**  
Non

* **Y a-t-il des erreurs, du bruit ou des redondances connus ?**  
Non

* **Le dataset est-il autosuffisant ou dépend-il de ressources externes ?**  
Il est autosuffisant. 

* **Le dataset contient-il des données confidentielles, sensibles ou protégées (RGPD art. 9 & 10) ?**  
Oui : age, sexe, nb_enfants, les données de santé également (BMI, fumeur).

* **Le dataset contient-il des données identifiantes ou réidentifiables (PII) ?**  
Non. 

---

## 3. Processus de Collecte (Collection Process)

* **Comment les données ont-elles été collectées ou générées ?**  
Les données ont été collectées sur Kaggle (https://www.kaggle.com/datasets/mirichoi0218/insurance)

* **Quels mécanismes ont été utilisés pour collecter les données ?**  
Téléchargement du csv insurance.csv

* **Qui a été impliqué dans la collecte et comment ont-ils été rémunérés/informés ?**  
Je me suis occupé de la collecte.

* **Sur quelle période temporelle les données ont-elles été collectées ?**  
Pas de date

* **Y a-t-il eu un échantillonnage ou un filtrage des données sources ?**  
Non

* **Le consentement préalable des personnes a-t-il été recueilli ?**  
Oui

* **Un mécanisme de notification ou d'information a-t-il été mis en place ?**  
Non

* **Une analyse d'impact sur la protection des données (AIPD / DPIA) a-t-elle été menée ?**  
Non

---

## 4. Prétraitement, Nettoyage et Étiquetage (Preprocessing / Cleaning / Labeling)

* **Quels prétraitements ou transformations ont été appliqués ?**  
  - Pas de données manquantes à imputer (dataset complet) mais j'ai tout de même mis en place une imputation 'inconnu' pour les catégories et KNNimputer pour les valeurs numeriques
  - Encodage OneHotEncoder pour 'sex' et 'region' et 'smoker'
  - StandardScaler pour normaliser 'age','bmi' et 'nb_enfants'
  - Création de variable binaire 'charges_binaire' (charges élevées vs autres) pour audit de fairness
  - Création de tranches d'âge pour l'audit par groupe d'âge

* **La "vérité terrain" (label `y`) est-elle brute ou dérivée ?**  
y est la valeur brute des frais médicaux annuels issus des dossiers d'assurance mais je l'ai dérivée en 3 catégories (élevées, moyennes, faibles) et avec une version binaire également pour l'audit

* **Qui a labellisé ou validé les étiquettes ?**  
Pas d'annotations

* **Quelle est la qualité / cohérence de la labellisation ?**  
Qualité élevée car provient de documents administratifs

* **Les données sources brutes sont-elles conservées et accessibles ?**  
Oui. Dataset brut disponible sur Kaggle : https://www.kaggle.com/datasets/mirichoi0218/insurance
et le dataset amélioré disponible dans le fichier data/insurance_clean.parquet

* **Le code de prétraitement est-il versionné et reproductible ?**  
Oui. Code Python versionnés dans ce notebook (data_pipeline.ipynb). 
-> installation des dépendances avec uv sync

---

## 5. Utilisations Prévues et Usages Non Recommandés (Uses)

* **Quels sont les cas d'usage prévus et validés pour ce dataset ?**  
Entraînement de modèles de régression pour prédire les frais médicaux individuels ou la BMI
Entraînement de modèles de classification (3 classes : charges faibles/moyennes/élevées) ou équivalent pour la BMI


* **Le dataset a-t-il déjà été utilisé dans des travaux ou produits antérieurs ?**  
  Oui, 2300 notebook de code public sur kaggle

* **Quels sont les usages explicitement NON recommandés ou dangereux (Out-of-scope) ?**  
Généralisation en dehors des régions observées
Utiliser pour déterminer les frais médicaux, le dataset est bien trop petit pour etre fiable.

* **Quelles sont les limites de représentativité et les biais connus ?**  
Age entre 18 et 64 ans : exclut seniors > 64 ans 
Région USA : distributions d'âge, santé et charges non transposables
Biais logique lié à l'age, plus une personne est agée plus les frais sont élevés

---

## 6. Distribution et Accès (Distribution)

* **Le dataset est-il public, restreint ou confidentiel ?**  
Public. Dataset anonymisé librement disponible sur Kaggle sans restriction d'accès.

* **Comment et par qui le dataset peut-il être obtenu ?**  
Téléchargement direct depuis Kaggle : https://www.kaggle.com/datasets/mirichoi0218/insurance  
Accès ouvert à tous (compte Kaggle optionnel). Pas de formulaire d'accès restreint.

* **Sous quelle licence ou quelles conditions d'utilisation est-il distribué ?**  
  CC0 1.0 Universal (Public Domain Dedication). Libre d'usage commercial et académique.

* **Y a-t-il des restrictions d'exportation ou de localisation des données ?**  
  Non. Dataset public, pas de restriction de localisation ou de juridiction.

* **Date de première mise à disposition et version actuelle :**  
  Publié sur Kaggle vers 2017-2018 (estimation). Version courante stable depuis plusieurs années (pas de mises à jour régulières documentées).

---

## 7. Maintenance et Gouvernance (Maintenance)

* **Qui est responsable de la maintenance du dataset ?**  
  Miri Choi (@mirichoi0218) sur Kaggle. Pas de support technique formalisé ni SLA défini.

* **Le dataset sera-t-il mis à jour ? Si oui, à quelle fréquence et comment ?**  
  Pas de mises à jour planifiées. Dataset figé depuis publication. Peu probable qu'il soit re-collecté ou enrichi (données historiques statiques).

* **Comment les utilisateurs peuvent-ils signaler des erreurs ou des biais constatés ?**  
  Via la section "Discussion" de Kaggle ou commentaires. Pas de système de tickets formalisé. Réactivité limitée.

* **Quelle est la politique en cas de demande d'effacement ou de rectification (droit à l'oubli RGPD) ?**  
  Pas de processus documenté. Dataset anonymisé et public ; demandes d'oubli peu applicables. Contact Kaggle/éditeur si GDPR concern.

* **Politique d'obsolescence (Sunset / Deprecation policy) :**  
  Pas de politique déclarée. Dataset archivé mais toujours accessible. Risque de **data drift** élevé (données ~5+ ans) si utilisé pour décisions actuelles.

---

## 8. Synthèse des Contrôles d'Équité & Conformité (Fairness & Compliance Checklist)

| Contrôle | Statut (Oui / Non / Partiel) | Détails / Mesures d'atténuation |
| :--- | :---: | :--- |
| **Variables sensibles identifiées** | ✅ Oui | Variables sensibles : `age`, `sex`, `region` (et implicitement données de santé via `smoker`, `bmi`) |
| **Variables proxies auditées** | ✅ Oui | Corrélation forte entre `age` et `smoker`/`bmi`/`children`. Variables proxies agissent comme relais du biais d'âge |
| **Audit des disparités de sous-groupes (DIR, $\Delta_{DP}$, $\Delta_{EO}$)** | ✅ Oui | Audit complet réalisé : DIR age jeunes=0.36 (FAIL), age seniors=6.12 (FAIL), sex=0.95 ✅, region=0.99 ✅. Δ_EO élevé pour âge (~0.60) |
| **Fairness through Unawareness testé** | ✅ Oui | Modèle BLIND (sans colonnes sensibles) : échoue à éliminer biais. Region passe de 0.99 à 1.32, age jeunes de 0.36 à 1.64. **Approche naïve inefficace** |
| **Représentativité par classe cible** | ⚠️ Partiel | Charges fortement asymétriques. Distribution multi-modale (fumeurs vs non-fumeurs). Pas d'équilibre de classe documenté |
| **Conformité RGPD & AI Act (Système à haut risque)** | ⚠️ Partiel | Variables sensibles présentes → DPIA requise si déploiement opérationnel. Tracabilité code ✅, audit fairness ✅. Recours humain ? Droit à l'explication ? À documenter |

### **Recommandations finales pour usage éthique et conforme :**

1. **Ne PAS utiliser seul** pour décisions automatisées sur charges/assurance sans audit et recours humain
2. **Documenter les biais d'âge** : lié à réalité économique (seniors charges ↑) mais risque discrimination implicite
3. **Envisager débiasing** : adversarial training, reweighting, fairness constraints plutôt que suppression naïve
4. **Mettre à jour régulièrement** : dataset ~5+ ans, risque data drift. Re-collecter données récentes si déploiement
5. **Transparence** : informer utilisateurs finaux des limites d'âge [18-64] et marché géographique USA seulement
