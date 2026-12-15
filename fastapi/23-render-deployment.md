# Deploying FastAPI Application using Render

## 1. What is Render?

[Render](https://render.com/) is a PaaS (Platform as a Service).

PaaS allows developers to build, deploy, run, and manage applications entirely in the cloud without managing the underlying infrastructure.

We can use Render to deploy our FastAPI application and make it accessible through a public URL.

## 2. Prepare the project for deployment

Before deploying, make sure the project is pushed to GitHub.

### Generate requirements.txt

Run the following command:

```bash
pip3 freeze > requirements.txt
```

This creates a `requirements.txt` file containing the installed Python packages and their versions.

Render uses this file to install the required dependencies.

## 3. Push the project to GitHub

```bash
git add .
git commit -m "Prepare FastAPI application for deployment"
git push origin main
```

Make sure your repository includes:

- `main.py`
- `requirements.txt`
- Application source files
- Other required project files

## 4. Create a Render account

1. Visit [Render](https://render.com/).
2. Create an account.
3. Choose **Sign up with GitHub**.
4. Authorize Render to access your GitHub repository.

## 5. Create a Web Service

1. Open the Render dashboard.
2. Select **New**.
3. Choose **Web Service**.
4. Connect your GitHub repository.
5. Select the repository containing your FastAPI application.

## 6. Configure the Web Service

Provide the following deployment details:

| Setting | Value |
|---|---|
| Name | Your application name |
| Region | Choose a region close to your users |
| Branch | `main` |
| Runtime | Python 3 |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `uvicorn main:app --host 0.0.0.0 --port $PORT` |

### Understanding the Start Command

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

- `uvicorn`: ASGI server that runs the FastAPI application.
- `main`: Python file name (`main.py`).
- `app`: FastAPI application instance (`app = FastAPI()`).
- `--host 0.0.0.0`: Makes the application accessible externally.
- `--port $PORT`: Uses the port provided by Render.

## 7. Deploy the application

1. Review the service configuration.
2. Click **Deploy Web Service**.
3. Render installs the dependencies from `requirements.txt`.
4. Render starts the FastAPI application.
5. Check the deployment logs for errors.
6. Once deployment succeeds, Render provides a public URL.

Example:

```text
https://your-app-name.onrender.com
```

### Access FastAPI Swagger documentation

Add `/docs` to your application URL:

```text
https://your-app-name.onrender.com/docs
```

This opens the FastAPI interactive API documentation.

## 8. Automatic Deployment

Once GitHub is connected, Render can automatically deploy the application whenever changes are pushed to the connected branch.

Typical workflow:

1. Make code changes locally.
2. Commit the changes.
3. Push them to GitHub.
4. Render detects the changes.
5. Render builds and deploys the updated application.

## 9. Important Deployment Considerations

- Keep passwords, database credentials, and secret keys out of GitHub.
- Configure sensitive values using Render environment variables.
- Make sure all required dependencies are listed in `requirements.txt`.
- Configure a production database rather than relying on a local SQLite database for persistent production data.
- Check deployment logs when the application fails to start.
- Free hosting services may have limitations, such as services going to sleep after inactivity.

## Key Takeaway

Render is a PaaS platform that simplifies deploying FastAPI applications.

**GitHub stores our code, Render builds and runs our application, and the public URL allows users to access it.**

### Official Documentation

- [Render Documentation](https://render.com/docs)
- [Deploy FastAPI on Render](https://render.com/docs/deploy-fastapi)