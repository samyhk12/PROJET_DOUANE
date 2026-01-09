# DutyFlow Pro - Système Expert Douanier IA

DutyFlow Pro est un système expert pour la **classification douanière**, le **calcul des droits et taxes**, et la **génération automatique du DAU** (Déclaration d’Achat/Exportation).  
Il combine intelligence artificielle (vision et LLM) et logique métier douanière officielle.

---

## Fonctionnalités principales

1. **Classification du produit**
   - Analyse d’images produit via IA (BLIP) pour générer une description.
   - Recherche automatique du **Code NC** dans la base de données Snowflake.
   - Possibilité de saisir manuellement la description pour vérification ou correction.

2. **Expertise réglementaire**
   - Calcul automatique des droits de douane, TVA, TAPT selon la législation algérienne.
   - Génération d’un **rapport détaillé** indiquant les taxes applicables et les références réglementaires.

3. **Remplissage automatique du DAU**
   - Extraction de données depuis les fichiers PDF (AWB et facture).
   - Génération des instructions pour remplir les cases du DAU (1, 2, 8, 15, 20, 22, 31, 33, 44, 47).
   - Création d’un PDF final prêt à télécharger.

---

## Étapes d’utilisation

1. **Connexion Snowflake**
   - Depuis la barre latérale, entrez votre **code MFA** pour accéder à la base de données.
   - Une connexion valide est obligatoire pour récupérer les codes NC et effectuer les calculs douaniers.

2. **Onglet 1 – Classification**
   - Choisissez le mode d’entrée : **Photo** ou **Saisie texte**.
   - Si photo : téléversez une image du produit et lancez l’analyse IA.
   - Si texte : saisissez manuellement le nom du produit.
   - La description générée est utilisée pour proposer les **codes NC pertinents**.
   - Sélectionnez le code NC retenu pour l’étape suivante.

3. **Onglet 2 – Expertise réglementaire**
   - Indiquez le **code NC retenu**, la **valeur en EUR**, et le **type de flux** (IMPORT/EXPORT).
   - Cliquez sur « Calculer Expertise » pour générer le **rapport réglementaire complet**.
   - Le rapport contient les droits et taxes applicables ainsi que les références légales.

4. **Onglet 3 – Génération DAU**
   - Téléversez les PDF de l’**AWB** et de la **facture**.
   - Cliquez sur « Générer le DAU ».
   - L’IA génère des instructions claires pour remplir les cases du DAU.
   - Le PDF final est généré et prêt à **télécharger**.

---
