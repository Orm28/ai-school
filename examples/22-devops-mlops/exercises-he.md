# Docker, Compose, CI/CD, MLOps, GCP ו-AWS — 10 תרגילים

## PRO22-1 — Docker version

בדקו מנוע Docker.

פתחו Docker Desktop וטרמינל.

תוצאה: גרסה ומנוע פועל.

רמז: 

פתרון:

```
docker --version
docker info
```

## PRO22-2 — Build image

ארזו API.

פתחו תיקיית הפרק (Dockerfile קיים).

תוצאה: image ai-school-api.

רמז: 

פתרון:

```
docker build -t ai-school-api .
```

## PRO22-3 — Run container

הריצו API.

הריצו את הפקודה ופתחו /health.

תוצאה: 200 ok true.

רמז: 

פתרון:

```
docker run --rm -p 127.0.0.1:8080:8080 ai-school-api
```

## PRO22-4 — Compose

הפעילו שני services.

עצרו שרת קודם והריצו Compose.

תוצאה: api + vector; Qdrant dashboard בפורט 6333.

רמז: 

פתרון:

```
docker compose up --build
docker compose ps
```

## PRO22-5 — Logs

בדקו יומני API.

טרמינל נוסף, הריצו פקודה.

תוצאה: לוגים של uvicorn.

רמז: 

פתרון:

```
docker compose logs api
```

## PRO22-6 — Cleanup

עצרו Compose ללא מחיקת volume.

הריצו down.

תוצאה: הקונטיינרים נעצרים, volume נשאר.

רמז: 

פתרון:

```
docker compose down
```

## PRO22-7 — CI test

הריצו בדיקות מקומית.

התקינו requirements ו-pytest/httpx והפעילו.

תוצאה: בדיקה אחת עוברת.

רמז: 

פתרון:

```
python -m pip install -r requirements.txt pytest httpx
python -m pytest -q
```

## PRO22-8 — GitHub Actions

בדקו CI במאגר תרגול נפרד.

העתיקו את תיקיית הפרק למאגר חדש; .github/workflows/test.yml כלול. דחפו, פתחו Actions וקראו סטטוס.

תוצאה: workflow מריץ בדיקה.

רמז: 

פתרון:

```
git status
git add .
git commit -m "Test API in CI"
git push
```

## PRO22-9 — Cloud Run · אופציונלי

פרסו שרת פרטי רק בחשבון מורשה.

הגדירו project ואזור והפעילו לפי השיעור. בדקו Invoker.

תוצאה: URL פרטי; ייתכן חיוב.

רמז: 

פתרון:

```
gcloud run deploy ai-school-api --source . --region us-central1 --no-allow-unauthenticated --max-instances 1
```

## PRO22-10 — AWS ומדיניות rollback

מפו שירותים ותכננו פריסה בטוחה.

כתבו שירות compute, registry, storage, IAM, logs ודרך חזרה לגרסה.

תוצאה: ECS/Fargate, ECR, S3, IAM, CloudWatch; rollback לארטיפקט קודם.

רמז: 

פתרון:

```
ECR → ECS/Fargate; S3; IAM; CloudWatch; previous task definition/image
```
