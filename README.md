# TodoApp project link - 
https://python-learning-lklm.onrender.com/auth/login-page 

# FastAPI Deployment – Render

This branch contains the configuration and preparation for deploying the FastAPI application to Render, a Platform as a Service (PaaS) platform.

## 1. Deployment Overview

- **Application:** FastAPI
- **Hosting Platform:** Render
- **Source Control:** GitHub
- **Deployment Type:** Web Service
- **Runtime:** Python 3

## 2. Prepare the Application

The app's `requirements.txt` lists its runtime dependencies. Avoid generating it
with `pip freeze`: that captures unrelated packages from your computer, including
macOS-only packages that cannot build on Render's Linux environment.

## 3. Push the Deployment Branch to GitHub

Create and switch to the deployment branch:

```bash
git checkout -b deployment
```

Commit and push the changes:

```bash
git add .
git commit -m "Prepare FastAPI application for deployment"
git push -u origin deployment
```

## 4. Configure Render

1. Visit [Render](https://render.com/).
2. Sign up using GitHub.
3. Connect your GitHub repository.
4. Select **New → Web Service**.
5. Choose the repository containing the FastAPI application.
6. Select the `deployment` branch.

## 5. Web Service Configuration

| Setting | Value |
|---|---|
| Name | FastAPI Todo Application |
| Branch | `deployment` |
| Runtime | Python 3 |
| Root Directory | `fastapifullstacktodos` |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn main:app --host 0.0.0.0 --port $PORT` |

The root directory is the folder containing both `main.py` and `requirements.txt`.
The same settings are recorded in [`render.yaml`](./render.yaml) for Blueprint deployments.

## 6. Deploy the Application

Click **Deploy Web Service**.

Render will:

1. Retrieve the code from GitHub.
2. Install dependencies.
3. Build the application.
4. Start the FastAPI server.
5. Provide a public application URL.

## 7. Test the Deployment

Open the Render application URL:

```text
https://your-app-name.onrender.com
```

FastAPI Swagger documentation:

```text
https://your-app-name.onrender.com/docs
```

## 8. Future Updates

When changes are pushed to the connected deployment branch, Render can automatically deploy the updated application.

```bash
git add .
git commit -m "Update application"
git push origin deployment
```

## Key Takeaway

The `deployment` branch contains the code we want Render to deploy. GitHub manages the source code, and Render builds and hosts the FastAPI application.