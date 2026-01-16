# Classification des joueurs de la NBA pour le recrutement en terme de performance 


Dans ce projet, je mets en place une page web et une API Rest qui permet de prédire (la classe d'appartenance) si un joueur de Basketball peut ou ne pas être recruté par une équipe de la NBA. Dans cette derière version, il se pourrait que les routes aient changées, donc attention aux images. 

## Application


* Lancement du serveur :
![image](https://user-images.githubusercontent.com/33010802/123536644-ee821480-d72b-11eb-849d-2ae85eeb7155.png)

* Test du serveur sur le navigateur
![image](https://user-images.githubusercontent.com/33010802/123536691-33a64680-d72c-11eb-9fbf-058d97e883fe.png)

* Lancement de l'application et test de l'application
![image](https://user-images.githubusercontent.com/33010802/123536760-8a138500-d72c-11eb-88cb-de6085ba1e4a.png)


## Modele de classification

Le modèle de classification ici choisit est la regression logistique.

## Objectif 

* Vous pouvez après avoir entré le nom d'un joueur, savoir si ce dernier possède le potentiel nécessaire afin d'être retenu.
* Enfin, vous pouvez aussi, en ayant les caractéristique de ce dernier, déterminer la classe (à recruter, à ne pas recruter) d'appartenance d'un joueur

## Explication des features

Vous trouverez ci-joint un dataset nba_logreg.csv qui contient des statistiques sportives sur
les joueurs débutants de la NBA. L’objectif est de fournir un classifier permettant de prédire
qu’un joueur vaut le coup d’investir sur lui car il va durer plus de 5 ans en NBA en s’appuyant
sur ses statistiques sportives. Ce modèle vise a conseiller des investisseur cherchant a
capitaliser sur de futurs talents de la NBA.

![image](https://user-images.githubusercontent.com/33010802/123536855-f55d5700-d72c-11eb-86fe-0707442f04c0.png)


## QUESTIONS

#### Question 1 : Training

Vous trouverez ci-joint un fichier template (test.py) à compléter qui lit et décode les données,
et propose une fonction de scoring. Votre but sera de proposer, d’entraîner et de valider un classifier répondant le mieux possible
à l’objectif des investisseurs. Le fichier fournit également une fonction de scoring en recall,
que vous êtes libre de modifier tant que vous justifiez pourquoi. Plus que le résultat, c’est la
démarche analytique qui nous intéresse. Il n’y a pas de restrictions sur le format de remise, si
un jupyter notebook vous semble plus pertinent. 

#### Question 2 :  Intégration

Une fois votre classifier entraîné, vous devrez l’intégrer sous forme de requête unitaire dans
un webservice. Vous êtes libre de choisir la librairie qui vous convient (flask, django ou autre)
Ce web service au format d’API REST devra prendre en entrée tous les paramètres pertinents
que vous aurez identifié comme s’il était mis à disposition d’un utilisateur voulant faire une
requête sur un seul joueur au modèle que vous aurez entraîné.


## CCM


0. Dézippez les deux fichiers `.zip`.

1. Installez VS code ou PyCharm (ou un autre IDE).

2. Ouvrez le projet `nba_classification/` dans votre IDE.

3. Installez les dépendances :
   - Ouvrez le fichier `requirements.txt`
   - Cliquez sur **Install requirements** (Pour les windows)
   - ou exécutez dans le terminal :
     ```bash
     pip install -r requirements.txt
     ```

# 4. Lancez le serveur FastAPI sur le port 8080 :
   ```bash
   uvicorn app:app --reload --port 8080
   ```

Si le port 8080 est déjà utilisé, choisissez un autre port, par exemple 8000 :
```bash
uvicorn app:app --reload --port 8000
```

Cliquez sur l’URL affichée dans le terminal, par exemple :

http://localhost:8080/docs


ou

http://localhost:8080/redoc


(Pensez à adapter les chemins, les urls, les paths!)

Une fois le serveur démarré, ouvrez la page web index.html (contenue dans NBA web.zip) dans votre navigateur.

Sur la page web, vous pouvez :

Tout en respectant la case, entrer le nom d’un joueur NBA (ex. ```LeBron James```) ou dans la barre url du navigateur ```http://localhost:8080/api/nba/info?Name=LeBron%20James``` ou encore 

ou entrer les caractéristiques d’un joueur pour obtenir une prédiction basée sur ses statistiques au lieu de faire ceci dans le navigateur : 
```http://localhost:8080/api/nba/predict?TOV=1&GP=1&MIN=1&PTS=1&FGM=1&FGA=1&FGP=1&PM=1&PA=1&PAP=1&FTM=1&FTA=1&FTP=1&OREB=1&DREB=1&REB=1&AST=1&STL=1&BLK=1.```

Dans les trois cas, la prédiction vous indiquera s’il est "recrutable" ou non.

Vous pouvez aussi tester avec des outils comme ```Postman```.

PROPRITAIRE : Ketsia MULAPI.