# TP-Jenkins-Security

Projet de TP sur l'intégration continue et la sécurité avec Jenkins (DevSecOps).

## Objectifs

- Installer et configurer Jenkins
- Créer un pipeline CI/CD
- Intégrer des tests automatiques
- Ajouter des scans de sécurité (SAST et SCA)
- Bloquer le build en cas de vulnérabilité critique

## Structure du projet

```
TP-Jenkins-Security/
├── app.py              # Application principale
├── test_app.py         # Tests unitaires avec pytest
├── requirements.txt    # Dépendances Python
├── Jenkinsfile         # Pipeline Jenkins
└── README.md          # Documentation du projet
```

## Installation de Jenkins

1. Installer Docker
2. Exécuter la commande :
   ```bash
   docker run -p 8080:8080 -p 50000:50000 jenkins/jenkins:lts
   ```
3. Accéder à : http://localhost:8080
4. Récupérer le mot de passe initial :
   ```bash
   docker logs <container_id>
   ```

## Configuration de Jenkins

1. Déverrouiller Jenkins avec le mot de passe initial
2. Installer les plugins recommandés
3. Créer un utilisateur administrateur

## Plugins nécessaires

Installer les plugins suivants :
- Git plugin
- Pipeline plugin
- SonarQube Scanner
- OWASP Dependency-Check
- Publish HTML Reports
- Test Results Analyzer

## Configuration du projet dans Jenkins

1. Créer un nouveau projet "Pipeline"
2. Nom : `TP-Jenkins-Security`
3. Configurer le dépôt Git avec l'URL du projet
4. Sélectionner "Pipeline script from SCM"

## Pipeline CI/CD

Le pipeline inclut les étapes suivantes :

1. **Clone Repository** : Clone le dépôt Git
2. **Setup Python Environment** : Installe les dépendances
3. **Run Tests** : Exécute les tests unitaires avec pytest
4. **Code Quality** : Vérifie la qualité du code avec Flake8
5. **SAST Scan** : Analyse statique du code avec SonarQube
6. **SCA Scan** : Analyse des dépendances avec OWASP Dependency-Check
7. **Quality Gate** : Vérifie les critères de qualité

## Tests automatiques

Exécuter les tests localement :
```bash
pip install -r requirements.txt
pytest
```

## Analyse de sécurité

### SAST (Static Application Security Testing)
- Utilise SonarQube pour analyser le code source
- Détecte les vulnérabilités et mauvaises pratiques
- Intégré dans le pipeline Jenkins

### SCA (Software Composition Analysis)
- Utilise OWASP Dependency-Check
- Analyse les dépendances pour détecter les CVE
- Génère un rapport HTML
- Bloque le build si CVSS >= 7.0

## Critères d'échec du build

Le build échoue si :
- Les tests unitaires échouent
- Des vulnérabilités critiques (CVSS >= 7.0) sont détectées
- La qualité de code SonarQube n'est pas valide

## Rapports générés

- **Rapport de tests** : résultats des tests unitaires
- **Rapport de couverture** : couverture de code
- **Rapport SonarQube** : analyse de qualité et sécurité
- **Rapport Dependency-Check** : analyse des dépendances

## Questions d'analyse

1. **Pourquoi intégrer la sécurité dans CI/CD ?**
   - Détecter les vulnérabilités tôt dans le cycle de développement
   - Réduire les coûts de correction
   - Automatiser la vérification de sécurité

2. **Quelle différence entre SAST et SCA ?**
   - **SAST** : Analyse du code source pour trouver des vulnérabilités
   - **SCA** : Analyse des dépendances pour détecter des CVE connues

3. **Pourquoi bloquer un build vulnérable ?**
   - Éviter de déployer du code vulnérable en production
   - Forcer les développeurs à corriger les problèmes rapidement
   - Maintenir un niveau de sécurité minimal

4. **Quels sont les avantages du DevSecOps ?**
   - Sécurité intégrée dès le début
   - Détection rapide des vulnérabilités
   - Collaboration entre équipes Dev et Sec
   - Automatisation des contrôles de sécurité

## Dépendances intentionnellement vulnérables

Pour les besoins du TP, certaines dépendances avec des vulnérabilités connues ont été incluses :
- `requests==2.25.1`
- `urllib3==1.26.5`
- `Jinja2==3.0.3`

Ces dépendances permettront de tester l'analyse SCA et de voir comment le pipeline réagit aux vulnérabilités détectées.
