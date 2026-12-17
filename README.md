# kontenerek

Konténerek (BMEVITMAC14) megajánlott jegy projekt

## Running the Python app locally

Install the dependencies into a virtual environment. Installing into the system Python fails with an `externally-managed-environment` error. The container uses Python 3.12, so use the same version locally if you can.

Linux / WSL / macOS:

```bash
cd python-app
python3 -m venv .venv          # Debian/Ubuntu may need: sudo apt install python3-venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py                  # http://localhost:5000
```

Windows (PowerShell):

```powershell
cd python-app
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Activate the venv again in every new terminal. To check that the server is running: `curl localhost:5000/api/info`.

To run the load generator instead of the server, set `APP_MODE=load-generator` and the variables it requires:

```bash
APP_MODE=load-generator BACKEND_URL=http://localhost:5000 REQUEST_INTERVAL=1 \
COMPUTE_DURATION=1 CONCURRENT_REQUESTS=2 python app.py
```

## Kubernetes deployment (plain manifests)

The manifests are in `k8s/`. Everything goes into the namespace `c05xz5` (the Neptun code C05XZ5; namespace names must be lowercase).

1. Build the image and make it available to the cluster. On a local k3s node, import it into k3s's containerd:

    ```bash
    docker build -t python-app python-app
    docker save python-app | sudo k3s ctr images import -
    ```

2. Apply the manifests:

    ```bash
    kubectl apply -f k8s/namespace.yaml
    kubectl apply -f k8s/
    kubectl get all -n c05xz5
    ```

3. Open the frontend at `http://<NODE-IP>:30033`. The backend is reachable inside the cluster at `http://python-backend:6767`.

`k8s/nginx-configmap.yaml` is generated from `nginx/nginx.conf` and `nginx/index.html`. After editing either file, run the command in its header, re-apply it, and restart nginx with `kubectl rollout restart deployment/nginx-frontend -n c05xz5`.

Remove everything with `kubectl delete namespace c05xz5`. Do this before installing the Helm chart, because Helm will not adopt resources it did not create.
