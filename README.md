# Práctica CI/CD con FastAPI, Docker, Kubernetes y ArgoCD

Repositorio de práctica de CI/CD con una API FastAPI, GitHub Actions, GHCR y despliegue GitOps con ArgoCD.

## Indice

- [Que incluye](#qué-incluye)
- [Arquitectura](#arquitectura)
- [Estructura](#estructura)
- [Arranque local](#arranque-local)
- [Endpoints](#endpoints)
- [Calidad en local](#calidad-en-local)
- [Git Flow](#git-flow)
- [Pipeline CI/CD](#pipeline-cicd)
- [Secretos necesarios](#secretos-necesarios)
- [Artefacto publicado](#artefacto-publicado)
- [Kubernetes y ArgoCD](#kubernetes-y-argocd)
- [Flujo GitOps](#flujo-gitops)
- [Evidencias](#evidencias)
- [Recursos](#recursos)

## Qué incluye

- API FastAPI con endpoints de calculadora
- Tests con `pytest` y cobertura
- Lint con `flake8`
- Análisis de seguridad con `bandit`
- Análisis externo con SonarCloud y Snyk
- Imagen Docker publicada en GHCR
- Manifiestos de Kubernetes
- Aplicación ArgoCD para sincronizar el despliegue
- Cluster local con Kind

## Arquitectura

```
┌────────────────┐    push     ┌──────────────────────────────────────┐
│   Developer    │────────────►│           GitHub Actions             │
│  (local)       │             │                                      │
└────────────────┘             │  build-test ► sonarcloud ► snyk      │
                               │       │                              │
                               │       ▼ (solo main)                  │
                               │  docker-build-push                   │
                               └──────────┬───────────────────────────┘
                                          │ push image
                                          ▼
                               ┌──────────────────────┐
                               │        GHCR          │
                               │  ghcr.io/toni-pl/    │
                               │  practica-cicd       │
                               └──────────────────────┘
                                          │
                          update tag      │
┌────────────────┐     (manual commit)    │
│   k8s/         │◄───────────────────────┘
│   deployment   │
│   .yaml        │
└───────┬────────┘
        │ git push
        ▼
┌──────────────────────┐    sync    ┌──────────────────────┐
│       ArgoCD         │───────────►│  Kubernetes (Kind)   │
│  watches main branch │            │  namespace:          │
│                      │            │  practica-cicd       │
└──────────────────────┘            └──────────────────────┘
```

## Estructura

```text
practica-cicd/
├── app/
├── tests/
├── .github/workflows/ci.yml
├── kind/
├── k8s/
├── argocd/
├── evidencias/
├── Dockerfile
├── requirements.txt
├── setup.cfg
└── sonar-project.properties
```

## Arranque local

```bash
python3 -m venv venv
source venv/bin/activate
python3 -m pip install -r requirements.txt
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

La API queda en `http://localhost:8000`.

En Ubuntu/WSL usa `python3`. Si te falta soporte para entornos virtuales:

```bash
sudo apt update
sudo apt install python3-venv
```

## Endpoints

- `GET /` — mensaje de bienvenida
- `GET /health` — health check
- `POST /add` — suma
- `POST /subtract` — resta
- `POST /multiply` — multiplicación
- `POST /divide` — división (documenta respuesta 400 si se divide por cero)

Swagger: `http://localhost:8000/docs`

## Calidad en local

```bash
python3 -m pytest
python3 -m pytest --cov=app --cov-report=html
python3 -m flake8 app tests
python3 -m bandit -r app
```

> **Nota WSL**: en WSL los scripts de `venv/bin/` pueden fallar. Usar `python3 -m` evita ese problema.

La configuración de `pytest` y `flake8` vive en `setup.cfg`.

## Git Flow

- `main`
- `develop`
- `feature/*`
- `release/*`
- `hotfix/*`

Flujo habitual:

```bash
git checkout develop
git pull origin develop
git checkout -b feature/mi-cambio
git add .
git commit -m "feat: mi cambio"
git push -u origin feature/mi-cambio
```

Después abres PR hacia `develop`. Para publicar una entrega, haces merge de `develop` a `main`.

## Pipeline CI/CD

El workflow está en `.github/workflows/ci.yml`.

- `inner loop`: lint, tests, cobertura, SonarCloud y Snyk
- `outer loop`: build y push de imagen, actualización del manifiesto y despliegue con ArgoCD

Jobs:

1. **build-test** — lint, tests con cobertura, bandit
2. **sonarcloud** — análisis de calidad y seguridad
3. **snyk** — análisis de vulnerabilidades
4. **docker-build-push** — build y push de imagen Docker (solo en `main`)

El `lint` y los `tests` bloquean el pipeline. `bandit` y `snyk` son informativos.

Las GitHub Actions usan SHA completo en vez de tags de versión para evitar ataques de supply chain.

## Secretos necesarios

En `Settings → Secrets and variables → Actions`:

- `SONAR_TOKEN` — token de SonarCloud
- `SNYK_TOKEN` — token de Snyk

## Artefacto publicado

La imagen Docker se publica en GHCR:

```text
ghcr.io/toni-pl/practica-cicd
```

En `main`, el workflow genera tags de rama y de SHA. Para desplegar, se usa el tag SHA.

## Kubernetes y ArgoCD

Cluster local con Kind:

```bash
kind create cluster --name practica --config kind/cluster.yaml
```

Despliegue con ArgoCD:

```bash
kubectl apply -f argocd/application.yaml
```

ArgoCD sincroniza automáticamente los manifiestos de `k8s/` desde la rama `main`.

## Flujo GitOps

1. Merge a `main`
2. GitHub Actions publica la imagen en GHCR
3. Se actualiza `k8s/deployment.yaml` con el tag SHA publicado
4. Push a `main`
5. ArgoCD detecta el cambio y despliega

El paso 3 es manual a propósito para que el patrón GitOps quede visible: Git declara la imagen deseada y ArgoCD sincroniza ese estado.

## Evidencias

### App funcionando en local
![App local](evidencias/01-app-local.png)

### Tests y cobertura
![Tests y cobertura](evidencias/02-tests-cobertura.png)

### Pipeline CI en PR
![Pipeline CI](evidencias/03-pipeline-ci.png)

### Pipeline main en verde
![Pipeline main](evidencias/04-pipeline-main.png)

### SonarCloud
![SonarCloud](evidencias/05-sonarcloud.png)

### Snyk
![Snyk](evidencias/06-snyk.png)

### Imagen en GHCR
![GHCR](evidencias/07-ghcr.png)

### Pods en Kubernetes
![Kubernetes](evidencias/08-kubernetes.png)

### ArgoCD Synced/Healthy
![ArgoCD](evidencias/09-argocd-check.png)

### App desplegada
![App desplegada](evidencias/10-app-desplegada.png)

## Recursos

- [FastAPI](https://fastapi.tiangolo.com/)
- [GitHub Actions](https://docs.github.com/en/actions)
- [Docker](https://docs.docker.com/)
- [Kubernetes](https://kubernetes.io/docs/)
- [ArgoCD](https://argo-cd.readthedocs.io/)
- [SonarCloud](https://sonarcloud.io/)
- [Snyk](https://snyk.io/)
