# Konténerek feladat megajánlott jegyért

# 2.2 Python Flask backend létrehozása

A python app a `./python-app` könyvtárban van elhelyezve. A specifikáció alapján 2 futtatási módja van, amit az `APP_MODE` env variable-lel lehet állítani.

### 2.2.1 `APP_MODE=server` tesztelése

Ez az alapértelmezett, ha nincs megadva semmi akkor ebben a módban fog elindulni az app. Ezt először leteszteltem lokálisan, curl-lel kipróbáltam az endpointokat.

#### Szerver elindítása linuxon

```console
$ python3 -m venv .venv

$ source .venv/bin/activate

$ python -m pip install -r requirements.txt
Collecting flask==3.1.2 (from -r requirements.txt (line 1))
  Downloading flask-3.1.2-py3-none-any.whl.metadata (3.2 kB)
Collecting requests==2.32.5 (from -r requirements.txt (line 2))
  Downloading requests-2.32.5-py3-none-any.whl.metadata (4.9 kB)
Collecting blinker>=1.9.0 (from flask==3.1.2->-r requirements.txt (line 1))
  Downloading blinker-1.9.0-py3-none-any.whl.metadata (1.6 kB)
Collecting click>=8.1.3 (from flask==3.1.2->-r requirements.txt (line 1))
  Downloading click-8.5.1-py3-none-any.whl.metadata (2.6 kB)
Collecting itsdangerous>=2.2.0 (from flask==3.1.2->-r requirements.txt (line 1))
  Downloading itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
Collecting jinja2>=3.1.2 (from flask==3.1.2->-r requirements.txt (line 1))
  Downloading jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
Collecting markupsafe>=2.1.1 (from flask==3.1.2->-r requirements.txt (line 1))
  Downloading markupsafe-3.0.4-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
Collecting werkzeug>=3.1.0 (from flask==3.1.2->-r requirements.txt (line 1))
  Downloading werkzeug-3.1.9-py3-none-any.whl.metadata (4.1 kB)
Collecting charset_normalizer<4,>=2 (from requests==2.32.5->-r requirements.txt (line 2))
  Downloading charset_normalizer-3.5.3-cp314-cp314-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl.metadata (43 kB)
Collecting idna<4,>=2.5 (from requests==2.32.5->-r requirements.txt (line 2))
  Downloading idna-3.22-py3-none-any.whl.metadata (7.2 kB)
Collecting urllib3<3,>=1.21.1 (from requests==2.32.5->-r requirements.txt (line 2))
  Downloading urllib3-2.8.1-py3-none-any.whl.metadata (6.9 kB)
Collecting certifi>=2017.4.17 (from requests==2.32.5->-r requirements.txt (line 2))
  Downloading certifi-2026.11.20-py3-none-any.whl.metadata (2.5 kB)
Downloading flask-3.1.2-py3-none-any.whl (103 kB)
Downloading requests-2.32.5-py3-none-any.whl (64 kB)
Downloading charset_normalizer-3.5.3-cp314-cp314-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl (257 kB)
Downloading idna-3.22-py3-none-any.whl (70 kB)
Downloading urllib3-2.8.1-py3-none-any.whl (137 kB)
Downloading blinker-1.9.0-py3-none-any.whl (8.5 kB)
Downloading certifi-2026.11.20-py3-none-any.whl (127 kB)
Downloading click-8.5.1-py3-none-any.whl (126 kB)
Downloading itsdangerous-2.2.0-py3-none-any.whl (16 kB)
Downloading jinja2-3.1.6-py3-none-any.whl (134 kB)
Downloading markupsafe-3.0.4-cp314-cp314-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (23 kB)
Downloading werkzeug-3.1.9-py3-none-any.whl (228 kB)
Installing collected packages: urllib3, markupsafe, itsdangerous, idna, click, charset_normalizer, certifi, blinker, werkzeug, requests, jinja2, flask
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 12/12 [flask]]s]ormalizer]
Successfully installed blinker-1.9.0 certifi-2026.11.20 charset_normalizer-3.5.3 click-8.5.1 flask-3.1.2 idna-3.22 itsdangerous-2.2.0 jinja2-3.1.6 markupsafe-3.0.4 requests-2.32.5 urllib3-2.8.1 werkzeug-3.1.9
```

Ezekkel a parancsokkal eddig csináltunk egy virtual environmentet a pythonnak, és telepítettük a függőségeket. Ugyanezeket a lépépseket fogjuk majd a Dockefile esetében végrehajtani. Nálam a `venv`-re azért van szükség, mert nélküle egy `externally-managed-environment` hibát kapnék archlinuxon, mivel az AUR csomagkezelőjében, a rendszercsomagokkal együtt vannak kezelve a python csomagok:

```console
$ pip install -r requirements.txt

error: externally-managed-environment

× This environment is externally managed
╰─> To install Python packages system-wide, try 'pacman -S
    python-xyz', where xyz is the package you are trying to
    install.

    If you wish to install a non-Arch-packaged Python package,
    create a virtual environment using 'python -m venv path/to/venv'.
    Then use path/to/venv/bin/python and path/to/venv/bin/pip.

    If you wish to install a non-Arch packaged Python application,
    it may be easiest to use 'pipx install xyz', which will manage a
    virtual environment for you. Make sure you have python-pipx
    installed via pacman.

note: If you believe this is a mistake, please contact your Python installation or OS distribution provider. You can override this, at the risk of breaking your Python installation or OS, by passing --break-system-packages.
hint: See PEP 668 for the detailed specification.
```

#### Szerver futtatása

```console
$ python app.py
 * Serving Flask app 'server'
 * Debug mode: off
2026-12-17 12:55:39,012 INFO WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://172.25.27.181:5000
2026-12-17 12:55:39,012 INFO Press CTRL+C to quit
```

Teszt `curl` parancsok:

```console
$ curl localhost:5000/api/info
{"hostname":"DESKTOP-7PUJMOS","version":"1.0"}

$ curl localhost:5000/api/message
{"application":"Kubernetes homework","message":"Epic Python flask server!"}

$ curl localhost:5000/api/compute
{"calculation":"prime numbers","execution_time":1.0,"hostname":"DESKTOP-7PUJMOS","result":37050}

$ curl -X GET "localhost:5000/api/compute?seconds=10"
{"calculation":"prime numbers","execution_time":10.0,"hostname":"DESKTOP-7PUJMOS","result":164238}

$ curl localhost:5000/health
{"status":"ok"}
```

A `?seconds=10`-es query esetén valóban ennyi ideig tartott mire választ adott a szerver. A visszaadott számon is látható hogy jóval tovább tudta számolni a prímeket. A hozzájuk tartozó logok a szerverről:

```console
2026-12-17 12:56:09,633 INFO 127.0.0.1 - - [17/Dec/2026 12:56:09] "GET /api/info HTTP/1.1" 200 -
2026-12-17 12:56:41,167 INFO 127.0.0.1 - - [17/Dec/2026 12:56:41] "GET /api/info HTTP/1.1" 200 -
2026-12-17 12:57:20,129 INFO 127.0.0.1 - - [17/Dec/2026 12:57:20] "GET /api/message HTTP/1.1" 200 -
2026-12-17 12:57:26,933 INFO 127.0.0.1 - - [17/Dec/2026 12:57:26] "GET /api/compute HTTP/1.1" 200 -
2026-12-17 12:58:10,363 INFO 127.0.0.1 - - [17/Dec/2026 12:58:10] "GET /api/compute?seconds=10 HTTP/1.1" 200 -
2026-12-17 12:58:36,591 INFO 127.0.0.1 - - [17/Dec/2026 12:58:36] "GET /api/health HTTP/1.1" 404 -
2026-12-17 12:58:42,201 INFO 127.0.0.1 - - [17/Dec/2026 12:58:42] "GET /health HTTP/1.1" 200 -
```

### 2.2.2 `APP_MODE=load-generator` tesztelése

A másik server instance még mindig fut. Nyitottam egy másik shellt és így indítottam el az applikációt.

```console
$ APP_MODE=load-generator BACKEND_URL=http://localhost:5000 REQUEST_INTERVAL=1 COMPUTE_DURATION=1 CONCURRENT_REQUESTS=10 python app.py

2026-12-17 13:06:50,648 INFO Started with Config(backend_url='http://localhost:5000', request_interval=1.0, compute_duration=1.0, concurrent_requests=10)
2026-12-17 13:06:51,716 INFO 200 {"calculation":"prime numbers","execution_time":1.0,"hostname":"DESKTOP-7PUJMOS","result":8767}
2026-12-17 13:06:51,732 INFO 200 {"calculation":"prime numbers","execution_time":1.02,"hostname":"DESKTOP-7PUJMOS","result":8729}
2026-12-17 13:06:51,743 INFO 200 {"calculation":"prime numbers","execution_time":1.02,"hostname":"DESKTOP-7PUJMOS","result":5518}
2026-12-17 13:06:51,775 INFO 200 {"calculation":"prime numbers","execution_time":1.0,"hostname":"DESKTOP-7PUJMOS","result":10036}
2026-12-17 13:06:51,775 INFO 200 {"calculation":"prime numbers","execution_time":1.01,"hostname":"DESKTOP-7PUJMOS","result":10619}
# ... levágtam hogy ne legyen túl nagy a log
2026-12-17 13:07:03,285 INFO 200 {"calculation":"prime numbers","execution_time":1.03,"hostname":"DESKTOP-7PUJMOS","result":7785}
2026-12-17 13:07:03,307 INFO 200 {"calculation":"prime numbers","execution_time":1.02,"hostname":"DESKTOP-7PUJMOS","result":9570}
2026-12-17 13:07:03,485 INFO 200 {"calculation":"prime numbers","execution_time":1.0,"hostname":"DESKTOP-7PUJMOS","result":8437}
2026-12-17 13:07:03,666 INFO 200 {"calculation":"prime numbers","execution_time":1.03,"hostname":"DESKTOP-7PUJMOS","result":10644}
2026-12-17 13:07:03,693 INFO 200 {"calculation":"prime numbers","execution_time":1.0,"hostname":"DESKTOP-7PUJMOS","result":14175}
2026-12-17 13:07:03,697 INFO 200 {"calculation":"prime numbers","execution_time":1.0,"hostname":"DESKTOP-7PUJMOS","result":14743}
```

A load balancernek 4 env variable-re van szüksége:

```env
# futtatási mód
APP_MODE=load-generator
# hova küldje a requesteket
BACKEND_URL=http://localhost:5000
# mennyi időnként küldjön egy szálon egy requestet
REQUEST_INTERVAL=1
# mennyire állítsa a seconds paramétert egy requestben (másodperc)
COMPUTE_DURATION=1
# egyidejűleg hány kérést küldjön a szervernek
CONCURRENT_REQUESTS=10
```

---

## 2.3 Docker image létrehozása

Deklaráció `python-app/Dockerfile`, teszt build lokálisan:

```console
$ docker build -t python-app ./python-app
[+] Building 0.0s (0/1)                                                                                                                                                         docker:default
[+] Building 0.2s (1/2)                                                                                                                                                         docker:default
 => [internal] load build definition from Dockerfile                                                                                                                                      0.0s
 => => transferring dockerfile: 277B                                                                                                                                                      0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                                       0.2s
[+] Building 0.3s (1/2)                                                                                                                                                         docker:default
 => [internal] load build definition from Dockerfile                                                                                                                                      0.0s
 => => transferring dockerfile: 277B                                                                                                                                                      0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                                       0.3s
[+] Building 0.5s (1/2)                                                                                                                                                         docker:default
 => [internal] load build definition from Dockerfile                                                                                                                                      0.0s
 => => transferring dockerfile: 277B                                                                                                                                                      0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                                       0.5s
[+] Building 0.6s (1/2)                                                                                                                                                         docker:default
 => [internal] load build definition from Dockerfile                                                                                                                                      0.0s
 => => transferring dockerfile: 277B                                                                                                                                                      0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                                       0.6s
[+] Building 0.8s (1/2)                                                                                                                                                         docker:default
 => [internal] load build definition from Dockerfile                                                                                                                                      0.0s
 => => transferring dockerfile: 277B                                                                                                                                                      0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                                       0.8s
[+] Building 0.9s (2/2)                                                                                                                                                         docker:default
 => [internal] load build definition from Dockerfile                                                                                                                                      0.0s
 => => transferring dockerfile: 277B                                                                                                                                                      0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                                       0.9s
[+] Building 1.0s (4/9)                                                                                                                                                         docker:default
 => [internal] load build definition from Dockerfile                                                                                                                                      0.0s
 => => transferring dockerfile: 277B                                                                                                                                                      0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                                       0.9s
 => [internal] load .dockerignore                                                                                                                                                         0.0s
 => => transferring context: 4.99kB                                                                                                                                                       0.0s
 => [1/5] FROM docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                                                                 0.0s
 => => resolve docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                                                                 0.0s
 => [internal] load build context                                                                                                                                                         0.1s
 => => transferring context: 26B                                                                                                                                                          0.1s
[+] Building 1.1s (10/10)                                                                                                                                                       docker:default
 => [internal] load build definition from Dockerfile                                                                                                                                      0.0s
 => => transferring dockerfile: 277B                                                                                                                                                      0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                                       0.9s
 => [internal] load .dockerignore                                                                                                                                                         0.0s
 => => transferring context: 4.99kB                                                                                                                                                       0.0s
 => [1/5] FROM docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                                                                 0.0s
 => => resolve docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                                                                 0.0s
 => [internal] load build context                                                                                                                                                         0.1s
 => => transferring context: 158B                                                                                                                                                         0.1s
 => CACHED [2/5] WORKDIR /app                                                                                                                                                             0.0s
 => CACHED [3/5] COPY requirements.txt .                                                                                                                                                  0.0s
 => CACHED [4/5] RUN pip install --no-cache-dir -r requirements.txt                                                                                                                       0.0s
 => CACHED [5/5] COPY *.py .                                                                                                                                                              0.0s
 => exporting to image                                                                                                                                                                    0.1s
 => => exporting layers                                                                                                                                                                   0.0s
 => => exporting manifest sha256:9f238d2a2f5dfd05a2a8d9cc98db01e7a003e4913c303b0f7e6a477ed9c9b046                                                                                         0.0s
 => => exporting config sha256:a3e8d61964f629295dd5beace357cbaeb65ff39367ed83faae5eeec475bf077a                                                                                           0.0s
 => => exporting attestation manifest sha256:c32b3f3d18c4407f9b855e280cd1b0139d65e9b3f5d76368342124f70e81f88d                                                                             0.0s
 => => exporting manifest list sha256:a6db87db19b099c13bd856e18897a23553ca053443ca431aab7726382cd3e313                                                                                    0.0s
 => => naming to docker.io/library/python-app:latest                                                                                                                                      0.0s
 => => unpacking to docker.io/library/python-app:latest                                                                                                                                   0.0s
[+] Building 1.2s (10/10) FINISHED                                                                                                                                              docker:default
 => [internal] load build definition from Dockerfile                                                                                                                                      0.0s
 => => transferring dockerfile: 277B                                                                                                                                                      0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                                                                                                       0.9s
 => [internal] load .dockerignore                                                                                                                                                         0.0s
 => => transferring context: 4.99kB                                                                                                                                                       0.0s
 => [1/5] FROM docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                                                                 0.0s
 => => resolve docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016                                                                 0.0s
 => [internal] load build context                                                                                                                                                         0.1s
 => => transferring context: 158B                                                                                                                                                         0.1s
 => CACHED [2/5] WORKDIR /app                                                                                                                                                             0.0s
 => CACHED [3/5] COPY requirements.txt .                                                                                                                                                  0.0s
 => CACHED [4/5] RUN pip install --no-cache-dir -r requirements.txt                                                                                                                       0.0s
 => CACHED [5/5] COPY *.py .                                                                                                                                                              0.0s
 => exporting to image                                                                                                                                                                    0.1s
 => => exporting layers                                                                                                                                                                   0.0s
 => => exporting manifest sha256:9f238d2a2f5dfd05a2a8d9cc98db01e7a003e4913c303b0f7e6a477ed9c9b046                                                                                         0.0s
 => => exporting config sha256:a3e8d61964f629295dd5beace357cbaeb65ff39367ed83faae5eeec475bf077a                                                                                           0.0s
 => => exporting attestation manifest sha256:c32b3f3d18c4407f9b855e280cd1b0139d65e9b3f5d76368342124f70e81f88d                                                                             0.0s
 => => exporting manifest list sha256:a6db87db19b099c13bd856e18897a23553ca053443ca431aab7726382cd3e313                                                                                    0.0s
 => => naming to docker.io/library/python-app:latest                                                                                                                                      0.0s
 => => unpacking to docker.io/library/python-app:latest                                                                                                                                   0.0s
```

Futtatás, néhány request, minden működik.

```console
$ docker run --rm -p 5000:5000 python-app
 * Serving Flask app 'server'
 * Debug mode: off
2026-12-17 12:48:05,903 INFO WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://172.17.0.2:5000
2026-12-17 12:48:05,903 INFO Press CTRL+C to quit
2026-12-17 12:48:16,736 INFO 172.17.0.1 - - [17/Dec/2026 12:48:16] "GET /health HTTP/1.1" 200 -
2026-12-17 12:48:24,582 INFO 172.17.0.1 - - [17/Dec/2026 12:48:24] "GET /api/info HTTP/1.1" 200 -
2026-12-17 12:48:26,591 INFO 172.17.0.1 - - [17/Dec/2026 12:48:26] "GET /api/message HTTP/1.1" 200 -
2026-12-17 12:48:54,898 INFO 172.17.0.1 - - [17/Dec/2026 12:48:54] "GET /api/compute?seconds=10 HTTP/1.1" 200 -
```

## 2.4 Nginx frontend

A konfiguráció és sample index.html az `nginx/` mappában található.

Közös network létrehozása az nginx és python app számára:

```console
$ docker network create testbench
aa229608549ffd58ca6bf8d05642b24222570e841c03be7aa1f18ef123ee9b40
```

Mindkét konténer elindítása. Az nginx configban az upstream port megegyezik a Dockerfile által expose-olt 5000-rel.

```console
$ docker run -d --name python-backend --network testbench python-app
9eacacbb9d54d1790dab97dab37ceba2ceb1b5a4a5ecc8eae1916bbaefdf19c2

$ docker run -d --name nginx-frontend --network testbench -p 8080:80 -v "$PWD/nginx/nginx.conf:/etc/nginx/conf.d/default.conf:ro" -v "$PWD/nginx/index.html:/usr/share/nginx/html/index.html:ro" nginx:alpine
fe7830bc475ab9009a882ffaa966d724d91e3ad208bd4412f532a9ee0d2c9a50
```

Tesztelés:

```console
$ curl -i http://localhost:8080/api/info
HTTP/1.1 200 OK
Server: nginx/1.31.10
Date: Thu, 17 Dec 2026 13:14:55 GMT
Content-Type: application/json
Content-Length: 44
Connection: keep-alive

{"hostname":"9eacacbb9d54","version":"1.0"}

$ curl  http://localhost:8080/health
{"status":"ok"}

$ curl http://localhost:8080/api/message
{"application":"Kubernetes homework","message":"Epic Python flask server!"}

$ curl "localhost:8080/api/compute?seconds=10"
{"calculation":"prime numbers","execution_time":10.0,"hostname":"9eacacbb9d54","result":121615}
```

# 3.1 Kubernetes deployment

> A labor elkészítéséhez csináltam egy kis terminál utility-t. A lényege, hogy fel tudja venni a parancsokat és kimeneteiket amiket lefuttatok, majd kilépéskor ki tudom választani, hogy mely parancsokat exportáljam a jegyzőkönybe. Ennek használatához egy kis lokális k3s telepítményt használok WSL-en belül, így még az éles klaszterre telepítés előtt ki tudok próbálni minden konfigurációt. Ha minden jól megy a labor végére csak átmásolom a repo fájljait a klaszterre és ugyanúgy működni fog, mint itt. Remélem ez a megközelítés nem okoz problémát az értékelésben.

Először bemásolom a `python-app` image-t a k3s store-jába.

```console
$ docker save python-app | sudo k3s ctr images import -
docker.io/library/python app:latest     	saved
application/vnd.oci.image.index.v1+json sha256:5b4112d70a2129104a53cae6cb7b888d61ad4c4074d5c13c018a059166a4d71c
Importing	elapsed: 6.5 s	total:   0.0 B	(0.0 B/s)
```

Az nginx configban és a deploymentben megváltoztattam a backend portját `6767`-re (RandomPort-1 helyett).
Namespace létrehozása:

```console
$ kubectl apply -f k8s/namespace.yaml
namespace/c05xz5 created
```

Deployment indítása:

```console
$ kubectl apply -f k8s/
namespace/c05xz5 unchanged
configmap/nginx-config created
deployment.apps/nginx-frontend created
service/nginx-frontend created
deployment.apps/python-backend created
service/python-backend created
```

Ezután egy fél percem belül szépen felállt minden:

```console
$ kubectl rollout status deployment/nginx-frontend -n c05xz5
deployment "nginx-frontend" successfully rolled out

$ kubectl rollout status deployment/python-backend -n c05xz5
deployment "python-backend" successfully rolled out

$ kubectl get all,configmap -n c05xz5
NAME                                  READY   STATUS    RESTARTS   AGE
pod/nginx-frontend-76c6598fcb-qhjfq   1/1     Running   0          2m44s
pod/python-backend-b95957759-dw7gj    1/1     Running   0          24s
pod/python-backend-b95957759-nbsng    1/1     Running   0          18s

NAME                     TYPE        CLUSTER-IP     EXTERNAL-IP   PORT(S)        AGE
service/nginx-frontend   NodePort    10.43.71.195   <none>        80:30033/TCP   2m44s
service/python-backend   ClusterIP   10.43.2.222    <none>        6767/TCP       2m44s

NAME                             READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/nginx-frontend   1/1     1            1           2m44s
deployment.apps/python-backend   2/2     2            2           2m44s

NAME                                        DESIRED   CURRENT   READY   AGE
replicaset.apps/nginx-frontend-76c6598fcb   1         1         1       2m44s
replicaset.apps/python-backend-6b87849675   0         0         0       2m44s
replicaset.apps/python-backend-b95957759    2         2         2       24s

NAME                              DATA   AGE
configmap/kube-root-ca.crt        1      2m49s
configmap/load-generator-config   4      2m44s
configmap/nginx-config            2      2m44s
```

A NodePortnak a `30033`-at választottam (kubernetes dokumentáció alapján 30000 és 32767 között kell lennie).

```console
$ curl localhost:30033/health
{"status":"ok"}

$ curl localhost:30033/api/message
{"application":"Kubernetes homework","message":"Epic Python flask server!"}

$ curl localhost:30033/api/info
{"hostname":"python-backend-b95957759-nbsng","version":"1.0"}

$ curl "localhost:30033/api/compute?seconds=5"
{"calculation":"prime numbers","execution_time":5.0,"hostname":"python-backend-b95957759-dw7gj","result":48818}

$ kubectl top pods -n c05xz5

NAME                              CPU(cores)   MEMORY(bytes)
nginx-frontend-76c6598fcb-qhjfq   1m           13Mi
python-backend-b95957759-dw7gj    147m         27Mi
python-backend-b95957759-nbsng    1m           27Mi
```

---

# 4.1 Load generator deployment

Létrehoztam a load generator deploymentet a specifikáció alapján (`k8s/load-generator-deployment.yaml` valamint `k8s/load-generator-configmap.yaml`), majd apply-oltam a changeket:

```console
$ kubectl apply -f k8s/
configmap/load-generator-config created
deployment.apps/python-load-generator created
namespace/c05xz5 unchanged
configmap/nginx-config unchanged
deployment.apps/nginx-frontend unchanged
service/nginx-frontend unchanged
deployment.apps/python-backend unchanged
horizontalpodautoscaler.autoscaling/python-hpa created
service/python-backend unchanged

$ kubectl get deployment python-load-generator -n c05xz5
NAME                    READY   UP-TO-DATE   AVAILABLE   AGE
python-load-generator   1/1     1            1           10s
```

<!--
A load generator jelenleg ezeken a beállításokon fut:

```yaml
data:
    BACKEND_URL: "http://python-backend:6767"
    REQUEST_INTERVAL: "1"
    COMPUTE_DURATION: "5"
    CONCURRENT_REQUESTS: "3"
```

Az apply után elindul egy darab load generator pod replica (`python-load-generator-64bdc67bcb-g8vbn`), amely elkezdi requestekkel bombázni a server deploymentet. Ezt kézzel is lecsekkeltem, és az alábbi eredményeket kaptam.

```console
$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS       MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 1%/50%   2         5         2          15s

$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 163%/50%   2         5         2          38s

$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 358%/50%   2         5         4          46s

$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 358%/50%   2         5         4          59s

$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 299%/50%   2         5         5          68s

$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 213%/50%   2         5         5          84s

$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 236%/50%   2         5         5          111s
```

A logokból látható, hogy ~2 perc alatt felscalel 2-ről 5 darab replica-ra, illetve a használt cpu idő még így is meghaladja a target CPU limitet a server deploymenten, majdnem ötszöröse. Így kb 25 replicara lenne szükség ahhoz hogy a podokon az 50%-os target teljesíthető legyen. Egyelőre ez csak egy rövid teszt. -->

---

# 4.4 Load generator experiments

## 4.4.A Low load

Az alacsony terheléshez az alábbi env változókat használtam, 10 másodercenként, egy darab 1 másodperces request.

```yaml
REQUEST_INTERVAL: "20"
COMPUTE_DURATION: "1"
CONCURRENT_REQUESTS: "1"
```

Applyoltam a változtatásokat és ellenőriztem, hogy minden rednben működik:

```console
$ kubectl apply -f k8s/load-generator-configmap.yaml
configmap/load-generator-config configured

$ kubectl rollout restart deployment/python-load-generator -n c05xz5
deployment.apps/python-load-generator restarted

$ kubectl rollout status deployment/python-load-generator -n c05xz5
deployment "python-load-generator" successfully rolled out

$ kubectl get pods -n c05xz5 -l app=python-load-generator
NAME                                     READY   STATUS    RESTARTS   AGE
python-load-generator-69947f5ccf-jddml   1/1     Running   0          7s
```

Beállított .env változók csekkolása:

```console
$ kubectl exec deployment/python-load-generator -n c05xz5 -- env | grep -E 'REQUEST_INTERVAL|COMPUTE_DURATION|CONCURRENT_REQUESTS'
COMPUTE_DURATION=1
CONCURRENT_REQUESTS=1
REQUEST_INTERVAL=20
```

Vártam pontosan 1 percet reprodukálhatóság érdekében, és megnéztem a logokat.

```console
$ sleep 60

$ kubectl logs deployment/python-load-generator -n c05xz5 --since=60s
2026-12-17 18:41:15,454 INFO 200 {"calculation":"prime numbers","execution_time":1.0,"hostname":"python-backend-b95957759-dw7gj","result":16372}
2026-12-17 18:41:36,457 INFO 200 {"calculation":"prime numbers","execution_time":1.0,"hostname":"python-backend-b95957759-nbsng","result":16379}
2026-12-17 18:41:57,461 INFO 200 {"calculation":"prime numbers","execution_time":1.0,"hostname":"python-backend-b95957759-dw7gj","result":16252}
```

Látható, hogy 1 perc alatt 3 darab request jött, ami megfelel a beállított paramétereknek.

```console
$ kubectl top pods -n c05xz5

NAME                                     CPU(cores)   MEMORY(bytes)
nginx-frontend-76c6598fcb-qhjfq          0m           13Mi
python-backend-b95957759-dw7gj           38m          26Mi
python-backend-b95957759-nbsng           1m           26Mi
python-load-generator-69947f5ccf-jddml   1m           26Mi
```

A top parancs kimenetében látszik, hogy a load balancer a `dw7gj` replikára küldött 2 requestet (beleértve az utolsót) is, így ennek még 38m CPU időt reportolt a top.

## 4.4.B Medium load

Az eljárás ugyanaz, egyetlen különbség hogy átírtam a 3 környezeti változót. Most már 10 másodpercenként küld 2 darab 2 másodperc hosszú requestet.

```console
$ kubectl apply -f k8s/load-generator-configmap.yaml
configmap/load-generator-config configured

$ kubectl rollout restart deployment/python-load-generator -n c05xz5
deployment.apps/python-load-generator restarted

$ kubectl rollout status deployment/python-load-generator -n c05xz5
deployment "python-load-generator" successfully rolled out

$ kubectl exec deployment/python-load-generator -n c05xz5 -- env | grep -E 'REQUEST_INTERVAL|COMPUTE_DURATION|CONCURRENT_REQUESTS'
COMPUTE_DURATION=2
CONCURRENT_REQUESTS=2
REQUEST_INTERVAL=10
```

Egy perc várakozás:

```console
$ sleep 60

$ kubectl logs deployment/python-load-generator -n c05xz5 --since=60s
2026-12-17 18:44:01,983 INFO 200 {"calculation":"prime numbers","execution_time":2.0,"hostname":"python-backend-b95957759-nbsng","result":15973}
2026-12-17 18:44:01,983 INFO 200 {"calculation":"prime numbers","execution_time":2.0,"hostname":"python-backend-b95957759-nbsng","result":16299}
2026-12-17 18:44:13,997 INFO 200 {"calculation":"prime numbers","execution_time":2.0,"hostname":"python-backend-b95957759-nbsng","result":16313}
2026-12-17 18:44:13,997 INFO 200 {"calculation":"prime numbers","execution_time":2.0,"hostname":"python-backend-b95957759-nbsng","result":16123}
2026-12-17 18:44:26,038 INFO 200 {"calculation":"prime numbers","execution_time":2.04,"hostname":"python-backend-b95957759-dw7gj","result":26301}
2026-12-17 18:44:26,047 INFO 200 {"calculation":"prime numbers","execution_time":2.05,"hostname":"python-backend-b95957759-nbsng","result":26494}
2026-12-17 18:44:38,062 INFO 200 {"calculation":"prime numbers","execution_time":2.0,"hostname":"python-backend-b95957759-nbsng","result":15163}
2026-12-17 18:44:38,062 INFO 200 {"calculation":"prime numbers","execution_time":2.0,"hostname":"python-backend-b95957759-nbsng","result":15908}
2026-12-17 18:44:50,066 INFO 200 {"calculation":"prime numbers","execution_time":2.0,"hostname":"python-backend-b95957759-dw7gj","result":25418}
2026-12-17 18:44:50,066 INFO 200 {"calculation":"prime numbers","execution_time":2.0,"hostname":"python-backend-b95957759-nbsng","result":26014}
```

Látható a timestampekből, hogy kettessével jönnek a requestek, és összesen 10 darab jött át egy perc alatt. Az is látszik, hogy néhány request 2.04/2.05 másodperc után ért véget, ami throttlingra utal. A load balancer a `nbsng` replikára küldte a requestek nagy részét. Sajnos mivel a top `-w` módban folyamatosan változik, ezért elég nehéz beletenni a jegyzőkönybe, illetve 2 shell kéne hozzá hogy menet közben láthassam az eredményeket. Jelen esetben csak az 1 perces megfigyelés után adtam ki egy-egy top parancsot, amivel csak az éppen aktuális állapot látható. Ez különbözhet a múltbeli logok közbeni állapotával.

Top kimenet:

```console
$ kubectl top pods -n c05xz5

NAME                                     CPU(cores)   MEMORY(bytes)
nginx-frontend-76c6598fcb-qhjfq          0m           13Mi
python-backend-b95957759-dw7gj           138m         26Mi
python-backend-b95957759-nbsng           125m         26Mi
python-load-generator-69947f5ccf-jddml   2m           26Mi
```

Látható, hogy a CPU idő nőtt és több, mint az 500m-es limit, illetve a 2 backend replika nagyjából azonos CPU időt fogyaszt pillanatnyilag.

## 4.4.C High load

Eljárás ugyanaz. Ezúttal 1 másodpercenként küld 10 darab 10 sec hosszú requestet.

```console
$ kubectl apply -f k8s/load-generator-configmap.yaml
configmap/load-generator-config configured

$ kubectl rollout restart deployment/python-load-generator -n c05xz5
deployment.apps/python-load-generator restarted

$ kubectl exec deployment/python-load-generator -n c05xz5 -- env | grep -E 'REQUEST_INTERVAL|COMPUTE_DURATION|CONCURRENT_REQUESTS'
COMPUTE_DURATION=10
CONCURRENT_REQUESTS=10
REQUEST_INTERVAL=1
```

```console
$ sleep 60

$ kubectl logs deployment/python-load-generator -n c05xz5 --since=60s
2026-12-17 18:45:48,863 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-nbsng","result":24953}
2026-12-17 18:45:48,884 INFO 200 {"calculation":"prime numbers","execution_time":10.03,"hostname":"python-backend-b95957759-nbsng","result":24908}
2026-12-17 18:45:48,886 INFO 200 {"calculation":"prime numbers","execution_time":10.02,"hostname":"python-backend-b95957759-dw7gj","result":25953}
2026-12-17 18:45:48,891 INFO 200 {"calculation":"prime numbers","execution_time":10.02,"hostname":"python-backend-b95957759-dw7gj","result":25480}
2026-12-17 18:45:48,948 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-nbsng","result":24278}
2026-12-17 18:45:48,964 INFO 200 {"calculation":"prime numbers","execution_time":10.07,"hostname":"python-backend-b95957759-nbsng","result":24179}
2026-12-17 18:45:48,966 INFO 200 {"calculation":"prime numbers","execution_time":10.01,"hostname":"python-backend-b95957759-dw7gj","result":23688}
2026-12-17 18:45:48,969 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-nbsng","result":26756}
2026-12-17 18:45:48,977 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-dw7gj","result":24932}
2026-12-17 18:45:48,977 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-dw7gj","result":24712}
2026-12-17 18:46:00,045 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-dw7gj","result":27980}
2026-12-17 18:46:00,045 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-dw7gj","result":28984}
2026-12-17 18:46:00,046 INFO 200 {"calculation":"prime numbers","execution_time":10.01,"hostname":"python-backend-b95957759-dw7gj","result":29816}
2026-12-17 18:46:00,046 INFO 200 {"calculation":"prime numbers","execution_time":10.04,"hostname":"python-backend-b95957759-dw7gj","result":29355}
2026-12-17 18:46:00,063 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-nbsng","result":20614}
2026-12-17 18:46:00,089 INFO 200 {"calculation":"prime numbers","execution_time":10.04,"hostname":"python-backend-b95957759-nbsng","result":20454}
2026-12-17 18:46:00,155 INFO 200 {"calculation":"prime numbers","execution_time":10.06,"hostname":"python-backend-b95957759-nbsng","result":22298}
2026-12-17 18:46:00,167 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-nbsng","result":23591}
2026-12-17 18:46:00,272 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-nbsng","result":22048}
2026-12-17 18:46:00,272 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-nbsng","result":24568}
2026-12-17 18:46:11,351 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-dw7gj","result":21270}
2026-12-17 18:46:11,351 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-nbsng","result":29324}
2026-12-17 18:46:11,352 INFO 200 {"calculation":"prime numbers","execution_time":10.03,"hostname":"python-backend-b95957759-nbsng","result":31389}
2026-12-17 18:46:11,352 INFO 200 {"calculation":"prime numbers","execution_time":10.06,"hostname":"python-backend-b95957759-nbsng","result":27722}
2026-12-17 18:46:11,352 INFO 200 {"calculation":"prime numbers","execution_time":10.01,"hostname":"python-backend-b95957759-dw7gj","result":21790}
2026-12-17 18:46:11,353 INFO 200 {"calculation":"prime numbers","execution_time":10.02,"hostname":"python-backend-b95957759-nbsng","result":27393}
2026-12-17 18:46:11,361 INFO 200 {"calculation":"prime numbers","execution_time":10.04,"hostname":"python-backend-b95957759-dw7gj","result":18232}
2026-12-17 18:46:11,361 INFO 200 {"calculation":"prime numbers","execution_time":10.04,"hostname":"python-backend-b95957759-dw7gj","result":21916}
2026-12-17 18:46:11,377 INFO 200 {"calculation":"prime numbers","execution_time":10.02,"hostname":"python-backend-b95957759-dw7gj","result":23927}
2026-12-17 18:46:11,672 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-dw7gj","result":25637}
2026-12-17 18:46:22,690 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-dw7gj","result":20440}
2026-12-17 18:46:22,750 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-nbsng","result":35109}
2026-12-17 18:46:22,751 INFO 200 {"calculation":"prime numbers","execution_time":10.07,"hostname":"python-backend-b95957759-nbsng","result":35055}
2026-12-17 18:46:22,751 INFO 200 {"calculation":"prime numbers","execution_time":10.04,"hostname":"python-backend-b95957759-nbsng","result":36524}
2026-12-17 18:46:22,762 INFO 200 {"calculation":"prime numbers","execution_time":10.04,"hostname":"python-backend-b95957759-dw7gj","result":20952}
2026-12-17 18:46:22,850 INFO 200 {"calculation":"prime numbers","execution_time":10.06,"hostname":"python-backend-b95957759-dw7gj","result":19834}
2026-12-17 18:46:22,856 INFO 200 {"calculation":"prime numbers","execution_time":10.05,"hostname":"python-backend-b95957759-dw7gj","result":21077}
2026-12-17 18:46:22,866 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-dw7gj","result":19190}
2026-12-17 18:46:22,883 INFO 200 {"calculation":"prime numbers","execution_time":10.04,"hostname":"python-backend-b95957759-dw7gj","result":17524}
2026-12-17 18:46:23,061 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-dw7gj","result":20648}
2026-12-17 18:46:34,081 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-nbsng","result":29665}
2026-12-17 18:46:34,091 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-nbsng","result":30595}
2026-12-17 18:46:34,145 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-dw7gj","result":23875}
2026-12-17 18:46:34,145 INFO 200 {"calculation":"prime numbers","execution_time":10.0,"hostname":"python-backend-b95957759-dw7gj","result":21308}
2026-12-17 18:46:34,146 INFO 200 {"calculation":"prime numbers","execution_time":10.07,"hostname":"python-backend-b95957759-dw7gj","result":22801}
2026-12-17 18:46:34,147 INFO 200 {"calculation":"prime numbers","execution_time":10.05,"hostname":"python-backend-b95957759-dw7gj","result":21216}
2026-12-17 18:46:34,148 INFO 200 {"calculation":"prime numbers","execution_time":10.04,"hostname":"python-backend-b95957759-dw7gj","result":21049}
2026-12-17 18:46:34,148 INFO 200 {"calculation":"prime numbers","execution_time":10.04,"hostname":"python-backend-b95957759-dw7gj","result":21447}
2026-12-17 18:46:34,151 INFO 200 {"calculation":"prime numbers","execution_time":10.05,"hostname":"python-backend-b95957759-nbsng","result":28621}
2026-12-17 18:46:34,151 INFO 200 {"calculation":"prime numbers","execution_time":10.03,"hostname":"python-backend-b95957759-nbsng","result":27959}
```

Innen látszik, hogy a load balancer több request alatt egy fokkal jobban oszlatta el a terhelést, a `dw7gj` 28/50 requestet kapott meg egy perc alatt. Itt is látszik, hogy az execution time néhol 10.0 felett van, mivel a podok jóval a limit felett operálnak. Az 500m limit jelen esetben azt jelenti, hogy egy a konténer ennyi processzoridőt használhat egyhuzamban. Amikor a konténer ezt elhasználja, akkor a kernel megállítja a következő periódusig. Ilyenkor megszakad a végrehajtás egy időre, és így alakul ki a throttling.

```console
$ kubectl top pods -n c05xz5
NAME                                     CPU(cores)   MEMORY(bytes)
nginx-frontend-76c6598fcb-qhjfq          0m           13Mi
python-backend-b95957759-dw7gj           451m         27Mi
python-backend-b95957759-nbsng           452m         26Mi
python-load-generator-7b4947fcf4-84dgt   3m           28Mi
```

A `cpu.stat` fájlban meg is tudjuk nézni a throttling statisztikákat:

```console
$ kubectl exec deployment/python-backend -n c05xz5 -- cat /sys/fs/cgroup/cpu.stat

usage_usec 1375755456
user_usec 1369913123
system_usec 5842332
nice_usec 0
nr_periods 33104
nr_throttled 25403
throttled_usec 1259708841
nr_bursts 0
burst_usec 0
```

`nr_throttled`: number of throttled, ennyi megszakítás történt. `throttled_usec`: kumulatív throttle idő, micro-másodpercben. Ezeknél viszonylag nagy számokat láthatunk, aminek a fő oka, hogy indítás óta van számolva a statisztika, és nem sikerült elsőre jól lefuttatnom a tesztet, így azok is benne vannak valószínűleg.

---

# 6.1

`k8s/python-hpa.yaml` deployolása:

```console
$ kubectl apply -f k8s/python-hpa.yaml
horizontalpodautoscaler.autoscaling/python-hpa created

$ kubectl top pods -n c05xz5
NAME                                    CPU(cores)   MEMORY(bytes)
nginx-frontend-76c6598fcb-qhjfq         0m           13Mi
python-backend-b95957759-6qhd8          18m          27Mi
python-backend-b95957759-dw7gj          1m           26Mi
python-backend-b95957759-jl4s4          1m           27Mi
python-backend-b95957759-nbsng          1m           27Mi
python-backend-b95957759-nzzds          1m           27Mi
python-load-generator-75957898c-tmp2w   1m           26Mi
```

Itt az látható, hogy a maximális 5 replika került létrehozásra a HPA deploy után nagyjából 3 perccel. Ez azért történt, mert korábban még a high load lodad balancer futott, és nem applyoltam az arra vonatkozó configot még, és ezért egyből felscalelte maxra. Ezt gyorsan orvosoltam azzal, hogy visszavettem a configot a low load variánsra, és manuálisan lescaleltem az immár idle replikákat.

```console
$ kubectl scale deployment/python-backend --replicas=2 -n c05xz5
deployment.apps/python-backend scaled
```

Majd ellenőriztem a feladatnak megfelelő resource beállításokat:

```console
$ kubectl get deployment python-backend -n c05xz5 -o jsonpath='{.spec.template.spec.containers[0].resources}'
 "limits":{"cpu":"500m","memory":"256Mi"},"requests":{"cpu":"100m","memory":"128Mi"}}%

$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS       MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 6%/50%   2         5         2          4m36s
```

# 6.2

Az eljárás nagyjából ugyanaz, mint a 4.4 feladat esetén. Itt a feladat nem folyamatosan növekvő terhelést kér, hanem alacsony -> magas -> alacsony terhelést.

## 6.2.A

Az alacsony loaddal kezdve, látható hogy stabilan 2 pod van csak.

```console
$ kubectl exec deployment/python-load-generator -n c05xz5 -- env | grep -E 'REQUEST_INTERVAL|COMPUTE_DURATION|CONCURRENT_REQUESTS'
COMPUTE_DURATION=1
CONCURRENT_REQUESTS=1
REQUEST_INTERVAL=20

$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS        MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 23%/50%   2         5         2          21m

$ kubectl top pods -n c05xz5
NAME                                    CPU(cores)   MEMORY(bytes)
nginx-frontend-76c6598fcb-qhjfq         0m           13Mi
python-backend-b95957759-dw7gj          1m           27Mi
python-backend-b95957759-nbsng          30m          27Mi
python-load-generator-75957898c-tmp2w   1m           26Mi

$ kubectl describe hpa python-hpa -n c05xz5
Name:                                                  python-hpa
Namespace:                                             c05xz5
Labels:                                                <none>
Annotations:                                           <none>
CreationTimestamp:                                     Thu, 17 Dec 2026 21:00:36 +0100
Reference:                                             Deployment/python-backend
Metrics:                                               ( current / target )
  resource cpu on pods  (as a percentage of request):  23% (23m) / 50%
Min replicas:                                          2
Max replicas:                                          5
Deployment pods:                                       2 current / 2 desired
Conditions:
  Type            Status  Reason            Message
  ----            ------  ------            -------
  AbleToScale     True    ReadyForNewScale  recommended size matches current size
  ScalingActive   True    ValidMetricFound  the HPA was able to successfully calculate a replica count from cpu resource utilization (percentage of request)
  ScalingLimited  True    TooFewReplicas    the desired replica count is less than the minimum replica count
  ScaledToZero    False   NotScaledToZero   the HPA controller did not scale the workload to zero
Events:
  Type    Reason             Age                From                       Message
  ----    ------             ----               ----                       -------
  Normal  SuccessfulRescale  21m                horizontal-pod-autoscaler  New size: 4; reason: cpu resource utilization (percentage of request) above target
  Normal  SuccessfulRescale  21m                horizontal-pod-autoscaler  New size: 5; reason: cpu resource utilization (percentage of request) above target
  Normal  SuccessfulRescale  18m                horizontal-pod-autoscaler  New size: 5; reason:
  Normal  SuccessfulRescale  14m (x2 over 18m)  horizontal-pod-autoscaler  New size: 4; reason: All metrics below target
  Normal  SuccessfulRescale  13m                horizontal-pod-autoscaler  New size: 3; reason: All metrics below target
  Normal  SuccessfulRescale  13m                horizontal-pod-autoscaler  New size: 2; reason: All metrics below target
```

Az utóbbi parancsból a `Conditions` szakaszt érdemes nézni (az eventsnél egy korábbi probálkozásom nyomai vanna, irreleváns). Látható, hogy "recommended size matches current size".

```console
$ kubectl get hpa python-hpa -n c05xz5 -w
NAME         REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 16%/50%    2         5         2          33m
python-hpa   Deployment/python-backend   cpu: 1%/50%     2         5         2          34m
python-hpa   Deployment/python-backend   cpu: 20%/50%    2         5         2          34m
python-hpa   Deployment/python-backend   cpu: 1%/50%     2         5         2          34m
python-hpa   Deployment/python-backend   cpu: 23%/50%    2         5         2          34m
python-hpa   Deployment/python-backend   cpu: 13%/50%    2         5         2          35m
```

## 6.2.B High load

High load config: másodpercenként 10 darab 10 másodperc hosszú request.

```console
$ kubectl apply -f k8s/load-generator-configmap.yaml
configmap/load-generator-config configured

$ kubectl rollout restart deployment/python-load-generator -n c05xz5
deployment.apps/python-load-generator restarted

$ kubectl rollout status deployment/python-load-generator -n c05xz5
deployment "python-load-generator" successfully rolled out

$ kubectl exec deployment/python-load-generator -n c05xz5 -- env | grep -E 'REQUEST_INTERVAL|COMPUTE_DURATION|CONCURRENT_REQUESTS'
COMPUTE_DURATION=10
CONCURRENT_REQUESTS=10
REQUEST_INTERVAL=1
```

Kis várakozás után látható, hogy a HPA 5-re scalelte a replikák számát. Ezt a gépem ventillátorán is hallani lehetet :D.

```console
$ sleep 120

$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 367%/50%   2         5         5          26m

$ kubectl describe hpa python-hpa -n c05xz5
Name:                                                  python-hpa
Namespace:                                             c05xz5
Labels:                                                <none>
Annotations:                                           <none>
CreationTimestamp:                                     Thu, 17 Dec 2026 21:00:36 +0100
Reference:                                             Deployment/python-backend
Metrics:                                               ( current / target )
  resource cpu on pods  (as a percentage of request):  431% (431m) / 50%
Min replicas:                                          2
Max replicas:                                          5
Deployment pods:                                       5 current / 5 desired
Conditions:
  Type            Status  Reason               Message
  ----            ------  ------               -------
  AbleToScale     True    ScaleDownStabilized  recent recommendations were higher than current one, applying the highest recent recommendation
  ScalingActive   True    ValidMetricFound     the HPA was able to successfully calculate a replica count from cpu resource utilization (percentage of request)
  ScalingLimited  True    TooManyReplicas      the desired replica count is more than the maximum replica count
  ScaledToZero    False   NotScaledToZero      the HPA controller did not scale the workload to zero
Events:
  Type    Reason             Age                  From                       Message
  ----    ------             ----                 ----                       -------
  Normal  SuccessfulRescale  23m                  horizontal-pod-autoscaler  New size: 5; reason:
  Normal  SuccessfulRescale  19m (x2 over 23m)    horizontal-pod-autoscaler  New size: 4; reason: All metrics below target
  Normal  SuccessfulRescale  18m                  horizontal-pod-autoscaler  New size: 3; reason: All metrics below target
  Normal  SuccessfulRescale  18m                  horizontal-pod-autoscaler  New size: 2; reason: All metrics below target
  Normal  SuccessfulRescale  2m33s (x2 over 26m)  horizontal-pod-autoscaler  New size: 4; reason: cpu resource utilization (percentage of request) above target
  Normal  SuccessfulRescale  2m18s (x2 over 26m)  horizontal-pod-autoscaler  New size: 5; reason: cpu resource utilization (percentage of request) above target
```

```console
$ kubectl get pods -n c05xz5 -l app=python-backend -w
NAME                             READY   STATUS    RESTARTS   AGE
python-backend-b95957759-br6d5   1/1     Running   0          2m18s
python-backend-b95957759-dw7gj   1/1     Running   0          6h56m
python-backend-b95957759-kl7bk   1/1     Running   0          2m33s
python-backend-b95957759-nbsng   1/1     Running   0          6h55m
python-backend-b95957759-pbk6b   1/1     Running   0          2m33s
```

A `dw7gj` és `nbsng` az eredeti 2 replika, amik legelőször jöttek létre, a másik 3-at az HPA hozta létre.

```console
$ kubectl top pods -n c05xz5
NAME                                     CPU(cores)   MEMORY(bytes)
nginx-frontend-76c6598fcb-qhjfq          0m           13Mi
python-backend-b95957759-br6d5           445m         28Mi
python-backend-b95957759-dw7gj           458m         27Mi
python-backend-b95957759-kl7bk           314m         27Mi
python-backend-b95957759-nbsng           464m         26Mi
python-backend-b95957759-pbk6b           470m         26Mi
python-load-generator-55569d5f5f-mqqdb   3m           28Mi
```

```console
$ kubectl get hpa python-hpa -n c05xz5 -w
NAME         REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 429%/50%   2         5         4          24m
python-hpa   Deployment/python-backend   cpu: 461%/50%   2         5         5          24m
python-hpa   Deployment/python-backend   cpu: 452%/50%   2         5         5          24m
python-hpa   Deployment/python-backend   cpu: 375%/50%   2         5         5          24m
python-hpa   Deployment/python-backend   cpu: 243%/50%   2         5         5          25m
python-hpa   Deployment/python-backend   cpu: 406%/50%   2         5         5          25m
python-hpa   Deployment/python-backend   cpu: 456%/50%   2         5         5          25m
python-hpa   Deployment/python-backend   cpu: 420%/50%   2         5         5          25m
python-hpa   Deployment/python-backend   cpu: 367%/50%   2         5         5          26m
python-hpa   Deployment/python-backend   cpu: 431%/50%   2         5         5          26m
python-hpa   Deployment/python-backend   cpu: 430%/50%   2         5         5          26m
python-hpa   Deployment/python-backend   cpu: 420%/50%   2         5         5          26m
python-hpa   Deployment/python-backend   cpu: 409%/50%   2         5         5          27m
python-hpa   Deployment/python-backend   cpu: 387%/50%   2         5         5          27m
python-hpa   Deployment/python-backend   cpu: 377%/50%   2         5         5          27m
python-hpa   Deployment/python-backend   cpu: 431%/50%   2         5         5          27m
python-hpa   Deployment/python-backend   cpu: 280%/50%   2         5         5          28m
```

Minden replikán is 370-460% a CPU, minden pod közel van az 500m limithez, így nem scalel vissza a HPA. A replika szám nem megy 5 fölé.

---

## 6.2.C Downscaling

Visszaállítottam az alacsony loadot.

```console
#...

$ kubectl exec deployment/python-load-generator -n c05xz5 -- env | grep -E 'REQUEST_INTERVAL|COMPUTE_DURATION|CONCURRENT_REQUESTS'
COMPUTE_DURATION=1
CONCURRENT_REQUESTS=1
REQUEST_INTERVAL=20
```

... majd vártam arra, hogy a replica count csökkenjen. Itt nem akart 2 perc alatt lescalelni a HPA. Kb. 3 perccel később is még 5 replica volt.

```console
$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS       MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 9%/50%   2         5         5          30m
```

Ehhez képest a load nagyon alacsony volt, 4 pod gyakorlatilag teljesen kihasználatlan maradt.

```console
$ kubectl top pods -n c05xz5
NAME                                    CPU(cores)   MEMORY(bytes)
nginx-frontend-76c6598fcb-qhjfq         0m           13Mi
python-backend-b95957759-br6d5          33m          27Mi
python-backend-b95957759-dw7gj          1m           26Mi
python-backend-b95957759-kl7bk          1m           27Mi
python-backend-b95957759-nbsng          1m           26Mi
python-backend-b95957759-pbk6b          1m           27Mi
python-load-generator-cdfd444c9-t9krg   0m           26Mi

$ kubectl describe hpa python-hpa -n c05xz5
Name:                                                  python-hpa
Namespace:                                             c05xz5
Labels:                                                <none>
Annotations:                                           <none>
CreationTimestamp:                                     Thu, 17 Dec 2026 21:00:36 +0100
Reference:                                             Deployment/python-backend
Metrics:                                               ( current / target )
  resource cpu on pods  (as a percentage of request):  6% (6m) / 50%
Min replicas:                                          2
Max replicas:                                          5
Deployment pods:                                       5 current / 5 desired
Conditions:
  Type            Status  Reason               Message
  ----            ------  ------               -------
  AbleToScale     True    ScaleDownStabilized  recent recommendations were higher than current one, applying the highest recent recommendation
  ScalingActive   True    ValidMetricFound     the HPA was able to successfully calculate a replica count from cpu resource utilization (percentage of request)
  ScalingLimited  True    TooManyReplicas      the desired replica count is more than the maximum replica count
  ScaledToZero    False   NotScaledToZero      the HPA controller did not scale the workload to zero
Events:
  Type    Reason             Age                  From                       Message
  ----    ------             ----                 ----                       -------
  Normal  SuccessfulRescale  27m                  horizontal-pod-autoscaler  New size: 5; reason:
  Normal  SuccessfulRescale  23m (x2 over 27m)    horizontal-pod-autoscaler  New size: 4; reason: All metrics below target
  Normal  SuccessfulRescale  22m                  horizontal-pod-autoscaler  New size: 3; reason: All metrics below target
  Normal  SuccessfulRescale  22m                  horizontal-pod-autoscaler  New size: 2; reason: All metrics below target
  Normal  SuccessfulRescale  6m40s (x2 over 30m)  horizontal-pod-autoscaler  New size: 4; reason: cpu resource utilization (percentage of request) above target
  Normal  SuccessfulRescale  6m25s (x2 over 30m)  horizontal-pod-autoscaler  New size: 5; reason: cpu resource utilization (percentage of request) above target
```

Ennek az az oka, hogy Kubernetesben a `stabilizationWindowSeconds` default értéke 300 másodperc. Így még pár percet vártam arra, hogy megtörténjen a varázslat.

Nagyjából 3 perccel később ez meglett, itt látható:

```console
$ kubectl get hpa python-hpa -n c05xz5 -w
python-hpa   Deployment/python-backend   cpu: 9%/50%     2         5         5          30m
python-hpa   Deployment/python-backend   cpu: 6%/50%     2         5         5          30m
python-hpa   Deployment/python-backend   cpu: 1%/50%     2         5         5          30m
python-hpa   Deployment/python-backend   cpu: 11%/50%    2         5         5          30m
python-hpa   Deployment/python-backend   cpu: 1%/50%     2         5         5          31m
python-hpa   Deployment/python-backend   cpu: 8%/50%     2         5         5          31m
python-hpa   Deployment/python-backend   cpu: 1%/50%     2         5         5          31m
python-hpa   Deployment/python-backend   cpu: 6%/50%     2         5         5          31m
python-hpa   Deployment/python-backend   cpu: 7%/50%     2         5         5          32m
python-hpa   Deployment/python-backend   cpu: 6%/50%     2         5         5          32m
python-hpa   Deployment/python-backend   cpu: 1%/50%     2         5         5          32m
python-hpa   Deployment/python-backend   cpu: 6%/50%     2         5         5          32m
python-hpa   Deployment/python-backend   cpu: 7%/50%     2         5         5          33m
python-hpa   Deployment/python-backend   cpu: 17%/50%    2         5         2          33m
python-hpa   Deployment/python-backend   cpu: 16%/50%    2         5         2          33m
python-hpa   Deployment/python-backend   cpu: 1%/50%     2         5         2          34m
python-hpa   Deployment/python-backend   cpu: 20%/50%    2         5         2          34m
python-hpa   Deployment/python-backend   cpu: 1%/50%     2         5         2          34m
python-hpa   Deployment/python-backend   cpu: 23%/50%    2         5         2          34m
python-hpa   Deployment/python-backend   cpu: 13%/50%    2         5         2          35m
python-hpa   Deployment/python-backend   cpu: 1%/50%     2         5         2          35m
python-hpa   Deployment/python-backend   cpu: 14%/50%    2         5         2          35m
python-hpa   Deployment/python-backend   cpu: 1%/50%     2         5         2          35m
python-hpa   Deployment/python-backend   cpu: 22%/50%    2         5         2          36m
python-hpa   Deployment/python-backend   cpu: 1%/50%     2         5         2          36m
python-hpa   Deployment/python-backend   cpu: 35%/50%    2         5         2          36m
```

A scale down a podok szintjén (a duplikált sorokat töröltem):

```console
$ kubectl get pods -n c05xz5 -l app=python-backend -w
python-backend-b95957759-kl7bk   1/1     Terminating   0          9m15s
python-backend-b95957759-br6d5   1/1     Terminating   0          9m
python-backend-b95957759-pbk6b   1/1     Terminating   0          9m15s
python-backend-b95957759-pbk6b   0/1     Completed     0          9m15s
python-backend-b95957759-br6d5   0/1     Completed     0          9m
python-backend-b95957759-kl7bk   0/1     Completed     0          9m15s
```

---

# 7.1 Pyhton backend recovery

2 futó python backend instance:

````console
$ kubectl get pods -n c05xz5 -l app=python-backend -o wide
NAME                             READY   STATUS    RESTARTS   AGE   IP           NODE              NOMINATED NODE   READINESS GATES
python-backend-b95957759-dw7gj   1/1     Running   0          8h    10.42.0.14   desktop-7pujmos   <none>           <none>
python-backend-b95957759-nbsng   1/1     Running   0          8h    10.42.0.15   desktop-7pujmos   <none>           <none>
```

Egyet kilövök:

```console
$ kubectl delete pod python-backend-b95957759-dw7gj -n c05xz5
pod "python-backend-b95957759-dw7gj" deleted from c05xz5 namespace
````

```console
$ kubectl get pods -n c05xz5 -w
NAME                              READY   STATUS    RESTARTS   AGE
nginx-frontend-76c6598fcb-qhjfq   1/1     Running   0          8h
python-backend-b95957759-dw7gj    1/1     Running   0          8h
python-backend-b95957759-nbsng    1/1     Running   0          8h
python-backend-b95957759-dw7gj    1/1     Terminating   0          8h
python-backend-b95957759-dw7gj    1/1     Terminating   0          8h
python-backend-b95957759-wptxj    0/1     Pending       0          0s
python-backend-b95957759-wptxj    0/1     Pending       0          0s
python-backend-b95957759-wptxj    0/1     ContainerCreating   0          0s
python-backend-b95957759-dw7gj    0/1     Completed           0          8h
python-backend-b95957759-wptxj    0/1     ContainerCreating   0          0s
python-backend-b95957759-wptxj    0/1     Running             0          1s
python-backend-b95957759-dw7gj    0/1     Completed           0          8h
python-backend-b95957759-dw7gj    0/1     Completed           0          8h
python-backend-b95957759-wptxj    1/1     Running             0          6s
python-backend-b95957759-wptxj    1/1     Running             0          6s
```

Látszik, hogy a korábbi pod (`dw7gj`) terminating státuszba kerül a törlés hatására, de mivel a replicasetben muszáj 2 darabnak lennie, ezért a Kubernetes egyből létrehoz egy másik példányt (`wptxj`).

```console
$ kubectl get pods -n c05xz5 -l app=python-backend -o wide
NAME                             READY   STATUS    RESTARTS   AGE   IP           NODE              NOMINATED NODE   READINESS GATES
python-backend-b95957759-nbsng   1/1     Running   0          8h    10.42.0.15   desktop-7pujmos   <none>           <none>
python-backend-b95957759-wptxj   1/1     Running   0          17s   10.42.0.36   desktop-7pujmos   <none>           <none>
```

A konténer sikeresen létrejött. Honnan tudjuk megállapítani, hogy nem volt kiesés az nginx szolgálatatásban? Csináltam egy kis shell scriptet, amely másodpercenként lekérdezi a /api/info endpointot. Ez odaadja azt a konténert, amely válaszol az adott requestre. Ha kimaradás van, akkor várhatóan 404-et fog adni az nginx, mert a proxyzott konténer nem válaszol.

```console
$ while true; do echo "$(date +%T) $(curl -s --max-time 2 -w ' %{http_code}' localhost:30033/api/info)"; sleep 1; done

...
23:21:03 {"hostname":"python-backend-b95957759-dw7gj","version":"1.0"}
 200
23:21:04 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:05 {"hostname":"python-backend-b95957759-dw7gj","version":"1.0"}
 200
23:21:06 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:07 {"hostname":"python-backend-b95957759-dw7gj","version":"1.0"}
 200
23:21:08 {"hostname":"python-backend-b95957759-dw7gj","version":"1.0"}
 200
23:21:09 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:10 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:11 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:12 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:13 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:14 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:15 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:16 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:17 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:18 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:19 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:20 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:21:21 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:21:22 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:23 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:21:24 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
...
```

A logok alapján szépen látszik, hogy nem történt kimaradás. Ellenben amíg a másik konténer rekreálódott, a megmaradt `nbsng` konténer kezelte az összes requestet.

# 7.2 Nginx backend recovery

2 futó python backend instance:

````console
$ kubectl get pods -n c05xz5 -l app=python-backend -o wide
NAME                             READY   STATUS    RESTARTS   AGE   IP           NODE              NOMINATED NODE   READINESS GATES
python-backend-b95957759-dw7gj   1/1     Running   0          8h    10.42.0.14   desktop-7pujmos   <none>           <none>
python-backend-b95957759-nbsng   1/1     Running   0          8h    10.42.0.15   desktop-7pujmos   <none>           <none>
```

Egyet kilövök:

```console
$ kubectl delete pod python-backend-b95957759-dw7gj -n c05xz5
pod "python-backend-b95957759-dw7gj" deleted from c05xz5 namespace
````

```console
$ kubectl get pods -n c05xz5 -w
NAME                              READY   STATUS    RESTARTS   AGE
nginx-frontend-76c6598fcb-qhjfq   1/1     Running   0          8h
python-backend-b95957759-dw7gj    1/1     Running   0          8h
python-backend-b95957759-nbsng    1/1     Running   0          8h
python-backend-b95957759-dw7gj    1/1     Terminating   0          8h
python-backend-b95957759-dw7gj    1/1     Terminating   0          8h
python-backend-b95957759-wptxj    0/1     Pending       0          0s
python-backend-b95957759-wptxj    0/1     Pending       0          0s
python-backend-b95957759-wptxj    0/1     ContainerCreating   0          0s
python-backend-b95957759-dw7gj    0/1     Completed           0          8h
python-backend-b95957759-wptxj    0/1     ContainerCreating   0          0s
python-backend-b95957759-wptxj    0/1     Running             0          1s
python-backend-b95957759-dw7gj    0/1     Completed           0          8h
python-backend-b95957759-dw7gj    0/1     Completed           0          8h
python-backend-b95957759-wptxj    1/1     Running             0          6s
python-backend-b95957759-wptxj    1/1     Running             0          6s
```

Látszik, hogy a korábbi pod (`dw7gj`) terminating státuszba kerül a törlés hatására, de mivel a replicasetben muszáj 2 darabnak lennie, ezért a Kubernetes egyből létrehoz egy másik példányt (`wptxj`).

```console
$ kubectl get pods -n c05xz5 -l app=python-backend -o wide
NAME                             READY   STATUS    RESTARTS   AGE   IP           NODE              NOMINATED NODE   READINESS GATES
python-backend-b95957759-nbsng   1/1     Running   0          8h    10.42.0.15   desktop-7pujmos   <none>           <none>
python-backend-b95957759-wptxj   1/1     Running   0          17s   10.42.0.36   desktop-7pujmos   <none>           <none>
```

A konténer sikeresen létrejött. Honnan tudjuk megállapítani, hogy nem volt kiesés az nginx szolgálatatásban? Csináltam egy kis shell scriptet, amely másodpercenként lekérdezi a /api/info endpointot. Ez odaadja azt a konténert, amely válaszol az adott requestre. Ha kimaradás van, akkor várhatóan 404-et fog adni az nginx, mert a proxyzott konténer nem válaszol.

```console
$ while true; do echo "$(date +%T) $(curl -s --max-time 2 -w ' %{http_code}' localhost:30033/api/info)"; sleep 1; done

...
23:21:03 {"hostname":"python-backend-b95957759-dw7gj","version":"1.0"}
 200
23:21:04 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:05 {"hostname":"python-backend-b95957759-dw7gj","version":"1.0"}
 200
23:21:06 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:07 {"hostname":"python-backend-b95957759-dw7gj","version":"1.0"}
 200
23:21:08 {"hostname":"python-backend-b95957759-dw7gj","version":"1.0"}
 200
23:21:09 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:10 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:11 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:12 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:13 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:14 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:15 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:16 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:17 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:18 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:19 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:20 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:21:21 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:21:22 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:21:23 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:21:24 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
...
```

A logok alapján szépen látszik, hogy nem történt kimaradás. Ellenben amíg a másik konténer rekreálódott, a megmaradt `nbsng` konténer kezelte az összes requestet.

---

Ebben a feladatban a különbség az, hogy az nginx-ből csak 1 replica van, és egy single point of failure = ha meghal akkor a bejövő request nem fogja tudni elérni a python backend podjait.

```console
$ kubectl get pods -n c05xz5 -l app=nginx-frontend -o wide
NAME                              READY   STATUS    RESTARTS   AGE   IP           NODE              NOMINATED NODE   READINESS GATES
nginx-frontend-76c6598fcb-qhjfq   1/1     Running   0          8h    10.42.0.11   desktop-7pujmos   <none>           <none>

$ kubectl delete pod nginx-frontend-76c6598fcb-qhjfq -n c05xz5
pod "nginx-frontend-76c6598fcb-qhjfq" deleted from c05xz5 namespace
```

A logokból látszik a termination (régi pod `qhjfq`), és az új létrehozása (`9pj8p`).

```console
$ kubectl get pods -n c05xz5 -w
NAME                              READY   STATUS    RESTARTS   AGE
nginx-frontend-76c6598fcb-qhjfq   1/1     Running   0          8h
python-backend-b95957759-dw7gj    1/1     Running   0          8h
python-backend-b95957759-nbsng    1/1     Running   0          8h
# ...
nginx-frontend-76c6598fcb-qhjfq   1/1     Terminating         0          8h
nginx-frontend-76c6598fcb-qhjfq   1/1     Terminating         0          8h
nginx-frontend-76c6598fcb-9pj8p   0/1     Pending             0          0s
nginx-frontend-76c6598fcb-9pj8p   0/1     Pending             0          0s
nginx-frontend-76c6598fcb-9pj8p   0/1     ContainerCreating   0          0s
nginx-frontend-76c6598fcb-qhjfq   0/1     Completed           0          8h
nginx-frontend-76c6598fcb-9pj8p   0/1     ContainerCreating   0          0s
nginx-frontend-76c6598fcb-9pj8p   1/1     Running             0          1s
nginx-frontend-76c6598fcb-qhjfq   0/1     Completed           0          8h
nginx-frontend-76c6598fcb-qhjfq   0/1     Completed           0          8h
nginx-frontend-76c6598fcb-qhjfq   0/1     Completed           0          8h
nginx-frontend-76c6598fcb-9pj8p   1/1     Running             0          62s
```

Az új konténer az elvártnak megfelelően működik.

```console
$ kubectl get pods -n c05xz5 -l app=nginx-frontend
NAME                              READY   STATUS    RESTARTS   AGE
nginx-frontend-76c6598fcb-9pj8p   1/1     Running   0          13s

$ curl -s localhost:30033/api/message
{"application":"Kubernetes homework","message":"Epic Python flask server!"}

$ curl -s localhost:30033/api/info
{"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
```

A másodpercenkénti logokból azonban látszik, hogy volt egy darab request, ami failelt emiatt:

```console
$ while true; do echo "$(date +%T) $(curl -s --max-time 2 -w ' %{http_code}' localhost:30033/api/info)"; sleep 1; done
# ...
23:22:23 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:22:24 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:22:25 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:22:26 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:22:27 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:22:28 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:22:29 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:22:30 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:22:31  000
23:22:32 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:22:33 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:22:34 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:22:35 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:22:36 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"}
 200
23:22:37 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:22:38 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:22:39 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
23:22:40 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"}
 200
```

A másodpercenként futtatott command 2 dolgot ad vissza: a response payloadot és a request status codeját. 23:22:31-kor nem volt payload és a status code 000 volt. Itt történt az nginx konténer leállítása. Ha az nginx vagy valamilyen szerver adott volna hibát, akkor ez a status code az valami értelmes érték lenne. Jelen esetben 000, ami arra utal, hogy a request nem ért el semmilyen szervert, és nem érkezett status code, mivel a NodePort servicenek nem volt endpointja. Nyilván vannak hiányosságai a shell commandnak, amivel teszteltem, így a pontos ok nem ismert, ez csak egy erős tipp.

---

# 8 Configuration and application updates

Eddig az image neve `python-app` volt tag nélkül, ami valójában `python-app:latest`. A feladat szerint a frissítéshez nem lehet csak a `latest` taget használni, ezért először lebuildeltem ugyanazt `python-homework:1.0` néven.

```console
$ docker build -t python-homework:1.0 python-app
[+] Building 1.4s (10/10) FINISHED                                                         docker:default
 => [internal] load build definition from Dockerfile                                                0.0s
 => => transferring dockerfile: 277B                                                                0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                 1.0s
 => [internal] load .dockerignore                                                                   0.0s
 => => transferring context: 4.99kB                                                                 0.0s
 => [1/5] FROM docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016  0.0s
 => [internal] load build context                                                                   0.1s
 => => transferring context: 158B                                                                   0.1s
 => CACHED [2/5] WORKDIR /app                                                                       0.0s
 => CACHED [3/5] COPY requirements.txt .                                                            0.0s
 => CACHED [4/5] RUN pip install --no-cache-dir -r requirements.txt                                 0.0s
 => CACHED [5/5] COPY *.py .                                                                        0.0s
 => exporting to image                                                                              0.1s
 => => naming to docker.io/library/python-homework:1.0                                              0.0s
 => => unpacking to docker.io/library/python-homework:1.0                                           0.0s
```

```console
$ kubectl apply -f k8s/python-deployment.yaml -f k8s/load-generator-deployment.yaml
deployment.apps/python-backend configured
deployment.apps/python-load-generator configured

$ kubectl rollout status deployment/python-backend -n c05xz5
Waiting for deployment "python-backend" rollout to finish: 1 old replicas are pending termination...
Waiting for deployment "python-backend" rollout to finish: 1 old replicas are pending termination...
deployment "python-backend" successfully rolled out
```

Bár a kód ugyanaz maradt, az image neve a pod template része, ezért a változtatás egy rolling update-et indított. Ez a pod watch-ban is látszik: a régi `b95957759` podok helyett `6b87849675` podok jöttek létre, egyesével.

```console
$ kubectl get pods -n c05xz5 -w
NAME                              READY   STATUS    RESTARTS   AGE
nginx-frontend-76c6598fcb-9pj8p   1/1     Running   0          64m
python-backend-b95957759-nbsng    1/1     Running   0          9h
python-backend-b95957759-wptxj    1/1     Running   0          66m
python-backend-6b87849675-cc8pp   0/1     Pending   0          0s
python-backend-6b87849675-cc8pp   0/1     Pending   0          0s
python-load-generator-7797b8bcdf-gjh2f   0/1     Pending   0          0s
python-load-generator-7797b8bcdf-gjh2f   0/1     Pending   0          0s
python-backend-6b87849675-cc8pp          0/1     ContainerCreating   0          0s
python-load-generator-7797b8bcdf-gjh2f   0/1     ContainerCreating   0          0s
python-backend-6b87849675-cc8pp          0/1     ContainerCreating   0          1s
python-backend-6b87849675-cc8pp          0/1     Running             0          1s
python-load-generator-7797b8bcdf-gjh2f   0/1     ContainerCreating   0          1s
python-load-generator-7797b8bcdf-gjh2f   1/1     Running             0          1s
python-backend-6b87849675-cc8pp          1/1     Running             0          6s
python-backend-6b87849675-cc8pp          1/1     Running             0          6s
python-backend-b95957759-wptxj           1/1     Terminating         0          68m
python-backend-b95957759-wptxj           1/1     Terminating         0          68m
python-backend-6b87849675-slxc9          0/1     Pending             0          0s
python-backend-6b87849675-slxc9          0/1     Pending             0          0s
python-backend-6b87849675-slxc9          0/1     ContainerCreating   0          0s
python-backend-b95957759-wptxj           0/1     Completed           0          68m
python-backend-6b87849675-slxc9          0/1     ContainerCreating   0          0s
python-backend-6b87849675-slxc9          0/1     Running             0          0s
python-backend-b95957759-wptxj           0/1     Completed           0          68m
python-backend-b95957759-wptxj           0/1     Completed           0          68m
python-backend-6b87849675-slxc9          1/1     Running             0          6s
python-backend-6b87849675-slxc9          1/1     Running             0          6s
python-backend-b95957759-nbsng           1/1     Terminating         0          10h
python-backend-b95957759-nbsng           1/1     Terminating         0          10h
python-backend-b95957759-nbsng           0/1     Completed           0          10h
python-backend-b95957759-nbsng           0/1     Completed           0          10h
python-backend-b95957759-nbsng           0/1     Completed           0          10h
```

A sorrend a rolling update alapértelmezett beállításait mutatja. Létrejön 1 új pod (`cc8pp`). Amikor a readiness probe sikeres, leáll egy régi pod (`wptxj`), és létrejön a következő új pod (`slxc9`). Amikor az is ready, leáll az utolsó régi pod (`nbsng`).

A curl loop szerint ez alatt nem volt kiesés, minden válasz `200`:

```console
$ while true; do echo "$(date +%T) $(curl -s --max-time 2 -w ' %{http_code} exit=%{exitcode}' localhost:30033/api/info | tr -d '\n')"; sleep 1; done
...
00:29:21 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"} 200 exit=0
00:29:22 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"} 200 exit=0
00:29:23 {"hostname":"python-backend-b95957759-wptxj","version":"1.0"} 200 exit=0
00:29:24 {"hostname":"python-backend-6b87849675-cc8pp","version":"1.0"} 200 exit=0
00:29:25 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"} 200 exit=0
00:29:26 {"hostname":"python-backend-6b87849675-cc8pp","version":"1.0"} 200 exit=0
00:29:27 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"} 200 exit=0
00:29:28 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"} 200 exit=0
00:29:29 {"hostname":"python-backend-b95957759-nbsng","version":"1.0"} 200 exit=0
00:29:30 {"hostname":"python-backend-6b87849675-slxc9","version":"1.0"} 200 exit=0
00:29:31 {"hostname":"python-backend-6b87849675-cc8pp","version":"1.0"} 200 exit=0
00:29:32 {"hostname":"python-backend-6b87849675-slxc9","version":"1.0"} 200 exit=0
...
```

---

# 8.1 Nginx konfiguráció frissítése

A `nginx/index.html` és a `k8s/nginx-configmap.yaml` fájlban az `index.html` részhez hozzáadtam egy lorem ipsum bekezdést, majd applyoltam a ConfigMapot:

```console
$ kubectl apply -f k8s/nginx-configmap.yaml
configmap/nginx-config configured

$ date
Fri Dec 18 00:31:02 CET 2026

$ curl -s localhost:30033/ | grep -i lorem
$ curl -s localhost:30033/ | grep -i lorem
$ curl -s localhost:30033/ | grep -i lorem
$ curl -s localhost:30033/ | grep -i lorem
  <p>Lorem ipsum dolor sit amet consectetur adipisicing elit. Aliquid distinctio et magni sunt saepe id a, voluptatibus
    Eos, delectus doloremque hic ab omnis exercitationem corrupti provident, asperiores illum fugiat aut inventore

$ date
Fri Dec 18 00:32:23 CET 2026
```

A ConfigMap `subPath` nélkül van mountolva, ezért a kubelet a pod újraindítása nélkül is kicseréli a fájlokat a podban. A csere egy symlink átírásával történik, így az nginx nem tud félig megírt fájlt olvasni. Az nginx minden requestnél a diskről olvassa az `index.html`-t, ezért az új oldal restart nélkül megjelenik.

Az `nginx.conf` más eset: azt az nginx csak induláskor vagy reloadkor olvassa be, ezért egy konfiguráció változáshoz restart is kell:

```console
$ kubectl rollout restart deployment/nginx-frontend -n c05xz5
```

Ez 1 replika esetén sem okoz kiesést, mert a rolling update előbb elindítja az új podot, és csak utána állítja le a régit.

---

# 8.2 Python alkalmazás frissítése

A `python-app/server.py`-ban átírtam az üzenetet és a verziót:

```python
VERSION = "2.0"
MESSAGE = "Giga Python flask server!"
```

Lebuildeltem, 2.0 image taggel

```console
$ docker build -t python-homework:2.0 python-app
[+] Building 1.3s (10/10) FINISHED                                                         docker:default
 => [internal] load build definition from Dockerfile                                                0.0s
 => => transferring dockerfile: 277B                                                                0.0s
 => [internal] load metadata for docker.io/library/python:3.12-slim                                 0.7s
 => [internal] load .dockerignore                                                                   0.0s
 => => transferring context: 4.99kB                                                                 0.0s
 => [1/5] FROM docker.io/library/python:3.12-slim@sha256:5b5fe805d367f8f5a359ded6ab2652b7f9a206453ee6ee789c0045ba6ec15016  0.0s
 => [internal] load build context                                                                   0.1s
 => => transferring context: 1.34kB                                                                 0.1s
 => CACHED [2/5] WORKDIR /app                                                                       0.0s
 => CACHED [3/5] COPY requirements.txt .                                                            0.0s
 => CACHED [4/5] RUN pip install --no-cache-dir -r requirements.txt                                 0.0s
 => [5/5] COPY *.py .                                                                               0.0s
 => exporting to image                                                                              0.2s
 => => naming to docker.io/library/python-homework:2.0                                              0.0s
 => => unpacking to docker.io/library/python-homework:2.0                                           0.0s
```

Ezután a `k8s/python-deployment.yaml`-ban átírtam az image-et `python-homework:2.0`-ra:

```console
$ kubectl apply -f k8s/python-deployment.yaml
deployment.apps/python-backend configured

$ kubectl rollout status deployment/python-backend -n c05xz5
Waiting for deployment "python-backend" rollout to finish: 1 old replicas are pending termination...
Waiting for deployment "python-backend" rollout to finish: 1 old replicas are pending termination...
deployment "python-backend" successfully rolled out
```

A rolling update ugyanúgy zajlott, mint az előbb: az új podok: `nps8f` és `qchds`.

```console
$ kubectl get pods -n c05xz5 -w
...
python-backend-654d6dbc68-nps8f          0/1     Pending             0          0s
python-backend-654d6dbc68-nps8f          0/1     Pending             0          0s
python-backend-654d6dbc68-nps8f          0/1     ContainerCreating   0          0s
python-backend-654d6dbc68-nps8f          0/1     ContainerCreating   0          0s
python-backend-654d6dbc68-nps8f          0/1     Running             0          0s
python-backend-654d6dbc68-nps8f          1/1     Running             0          5s
python-backend-654d6dbc68-nps8f          1/1     Running             0          5s
python-backend-6b87849675-cc8pp          1/1     Terminating         0          4m33s
python-backend-6b87849675-cc8pp          1/1     Terminating         0          4m33s
python-backend-654d6dbc68-qchds          0/1     Pending             0          0s
python-backend-654d6dbc68-qchds          0/1     Pending             0          0s
python-backend-654d6dbc68-qchds          0/1     ContainerCreating   0          0s
python-backend-6b87849675-cc8pp          0/1     Completed           0          4m34s
python-backend-654d6dbc68-qchds          0/1     ContainerCreating   0          1s
python-backend-654d6dbc68-qchds          0/1     Running             0          1s
python-backend-6b87849675-cc8pp          0/1     Completed           0          4m34s
python-backend-6b87849675-cc8pp          0/1     Completed           0          4m34s
python-backend-654d6dbc68-qchds          1/1     Running             0          6s
python-backend-654d6dbc68-qchds          1/1     Running             0          6s
python-backend-6b87849675-slxc9          1/1     Terminating         0          4m33s
python-backend-6b87849675-slxc9          1/1     Terminating         0          4m33s
python-backend-6b87849675-slxc9          0/1     Completed           0          4m34s
python-backend-6b87849675-slxc9          0/1     Completed           0          4m34s
python-backend-6b87849675-slxc9          0/1     Completed           0          4m34s
...
```

A curl loopban viszont ezúttal 2 request elbukott:

```console
$ while true; do echo "$(date +%T) $(curl -s --max-time 2 -w ' %{http_code} exit=%{exitcode}' localhost:30033/api/info | tr -d '\n')"; sleep 1; done
...
00:33:48 {"hostname":"python-backend-6b87849675-cc8pp","version":"1.0"} 200 exit=0
00:33:49 {"hostname":"python-backend-6b87849675-slxc9","version":"1.0"} 200 exit=0
00:33:50 {"hostname":"python-backend-6b87849675-cc8pp","version":"1.0"} 200 exit=0
00:33:51  000 exit=28
00:33:54 {"hostname":"python-backend-654d6dbc68-nps8f","version":"2.0"} 200 exit=0
00:33:55 {"hostname":"python-backend-654d6dbc68-nps8f","version":"2.0"} 200 exit=0
00:33:56 {"hostname":"python-backend-654d6dbc68-qchds","version":"2.0"} 200 exit=0
00:33:58  000 exit=28
00:34:01 {"hostname":"python-backend-654d6dbc68-qchds","version":"2.0"} 200 exit=0
00:34:02 {"hostname":"python-backend-654d6dbc68-nps8f","version":"2.0"} 200 exit=0
00:34:03 {"hostname":"python-backend-654d6dbc68-qchds","version":"2.0"} 200 exit=0
...
```

Az `exit=28` a curl timeout hibakódja: 2 másodpercig (`--max-time 2`) nem jött válasz, ezért a `000` (nem kaptunk HTTP választ). Emiatt hiányoznak a `00:33:52-53` és `00:33:59-00` sorok is. A 2 hiba kb. 7 másodperc különbséggel jött, ami megegyezik a 2 régi pod (`cc8pp`, `slxc9`) leállásának idejével.

A ReplicaSetek és a rollout history:

```console
$ kubectl get replicasets -n c05xz5 -l app=python-backend
NAME                        DESIRED   CURRENT   READY   AGE
python-backend-654d6dbc68   2         2         2       35s
python-backend-6b87849675   0         0         0       10h
python-backend-b95957759    0         0         0       10h

$ kubectl rollout history deployment/python-backend -n c05xz5
deployment.apps/python-backend
REVISION  CHANGE-CAUSE
2         <none>
3         <none>
4         <none>
```

Az új ReplicaSet (`654d6dbc68`) futtatja a 2 podot. A régiek 0 poddal megmaradtak. Az alkalmazás az új verzióval is működik:

```console
$ curl -s localhost:30033/api/message
{"application":"Kubernetes homework","message":"Giga Python flask server!"}

$ curl -s localhost:30033/api/info
{"hostname":"python-backend-654d6dbc68-nps8f","version":"2.0"}

$ curl -s "localhost:30033/api/compute?seconds=2"
{"calculation":"prime numbers","execution_time":2.02,"hostname":"python-backend-654d6dbc68-qchds","result":25438}
```

---

# 8.3 Load generator konfiguráció frissítése

A `k8s/load-generator-configmap.yaml`-ban visszaállítottam a high load értékeket (1 másodpercenként 10 darab 10 másodperces request), majd applyoltam és újraindítottam a load generatort. Erre azért van szükség, mert a ConfigMapból jövő env változókat a futó konténer nem látja, csak induláskor olvassa be őket.

```console
$ kubectl apply -f k8s/load-generator-configmap.yaml
configmap/load-generator-config configured

$ kubectl rollout restart deployment/python-load-generator -n c05xz5
deployment.apps/python-load-generator restarted

$ kubectl rollout status deployment/python-load-generator -n c05xz5
deployment "python-load-generator" successfully rolled out

$ kubectl exec deployment/python-load-generator -n c05xz5 -- env | grep -E 'REQUEST_INTERVAL|COMPUTE_DURATION|CONCURRENT_REQUESTS'
COMPUTE_DURATION=10
CONCURRENT_REQUESTS=10
REQUEST_INTERVAL=1
```

Az új pod már az új értékeket használja. A pod watch-ban a restart és az utána következő scale up is látszik:

```console
$ kubectl get pods -n c05xz5 -w
...
python-backend-654d6dbc68-wzrvw          0/1     Pending             0          0s
python-backend-654d6dbc68-wzrvw          0/1     Pending             0          0s
python-backend-654d6dbc68-wzrvw          0/1     ContainerCreating   0          0s
python-backend-654d6dbc68-wzrvw          0/1     ContainerCreating   0          0s
python-backend-654d6dbc68-wzrvw          0/1     Running             0          0s
python-backend-654d6dbc68-wzrvw          1/1     Running             0          6s
python-backend-654d6dbc68-wzrvw          1/1     Running             0          6s
python-load-generator-56966dc88c-wvjbs   0/1     Pending             0          0s
python-load-generator-56966dc88c-wvjbs   0/1     Pending             0          0s
python-load-generator-56966dc88c-wvjbs   0/1     ContainerCreating   0          0s
python-load-generator-56966dc88c-wvjbs   0/1     ContainerCreating   0          1s
python-load-generator-56966dc88c-wvjbs   1/1     Running             0          1s
python-load-generator-7797b8bcdf-gjh2f   1/1     Terminating         0          5m57s
python-load-generator-7797b8bcdf-gjh2f   1/1     Terminating         0          5m57s
python-load-generator-7797b8bcdf-gjh2f   0/1     Error               0          5m57s
python-load-generator-7797b8bcdf-gjh2f   0/1     Error               0          5m58s
python-load-generator-7797b8bcdf-gjh2f   0/1     Error               0          5m58s
python-backend-654d6dbc68-vz5cx          0/1     Pending             0          0s
python-backend-654d6dbc68-vz5cx          0/1     Pending             0          0s
python-backend-654d6dbc68-hjbvl          0/1     Pending             0          0s
python-backend-654d6dbc68-hjbvl          0/1     Pending             0          0s
python-backend-654d6dbc68-vz5cx          0/1     ContainerCreating   0          0s
python-backend-654d6dbc68-hjbvl          0/1     ContainerCreating   0          0s
python-backend-654d6dbc68-vz5cx          0/1     ContainerCreating   0          0s
python-backend-654d6dbc68-hjbvl          0/1     ContainerCreating   0          0s
python-backend-654d6dbc68-vz5cx          0/1     Running             0          0s
python-backend-654d6dbc68-hjbvl          0/1     Running             0          0s
python-backend-654d6dbc68-hjbvl          1/1     Running             0          6s
python-backend-654d6dbc68-vz5cx          1/1     Running             0          6s
python-backend-654d6dbc68-hjbvl          1/1     Running             0          6s
python-load-generator-56966dc88c-wvjbs   1/1     Running             0          73s
```

A 4. és 5. replica (`vz5cx`, `hjbvl`) már a high load miatt jött létre, egyszerre, egy HPA lépésben. A curl loopban is megjelennek az új hostnamek:

```console
$ while true; do echo "$(date +%T) $(curl -s --max-time 2 -w ' %{http_code} exit=%{exitcode}' localhost:30033/api/info | tr -d '\n')"; sleep 1; done
...
00:35:07 {"hostname":"python-backend-654d6dbc68-nps8f","version":"2.0"} 200 exit=0
00:35:08 {"hostname":"python-backend-654d6dbc68-wzrvw","version":"2.0"} 200 exit=0
00:35:09 {"hostname":"python-backend-654d6dbc68-wzrvw","version":"2.0"} 200 exit=0
...
00:35:41 {"hostname":"python-backend-654d6dbc68-nps8f","version":"2.0"} 200 exit=0
00:35:42 {"hostname":"python-backend-654d6dbc68-vz5cx","version":"2.0"} 200 exit=0
00:35:43 {"hostname":"python-backend-654d6dbc68-qchds","version":"2.0"} 200 exit=0
00:35:44 {"hostname":"python-backend-654d6dbc68-vz5cx","version":"2.0"} 200 exit=0
00:35:45 {"hostname":"python-backend-654d6dbc68-nps8f","version":"2.0"} 200 exit=0
00:35:46 {"hostname":"python-backend-654d6dbc68-hjbvl","version":"2.0"} 200 exit=0
...
00:39:36 {"hostname":"python-backend-654d6dbc68-nps8f","version":"2.0"} 200 exit=0
00:39:37 {"hostname":"python-backend-654d6dbc68-vz5cx","version":"2.0"} 200 exit=0
```

A CPU használat és a HPA állapota 90 másodperccel a restart után:

```console
$ sleep 90; kubectl top pods -n c05xz5
NAME                                     CPU(cores)   MEMORY(bytes)
nginx-frontend-76c6598fcb-9pj8p          1m           16Mi
python-backend-654d6dbc68-hjbvl          272m         26Mi
python-backend-654d6dbc68-nps8f          432m         27Mi
python-backend-654d6dbc68-qchds          446m         28Mi
python-backend-654d6dbc68-vz5cx          463m         26Mi
python-backend-654d6dbc68-wzrvw          429m         28Mi
python-load-generator-56966dc88c-wvjbs   3m           28Mi

$ kubectl get hpa python-hpa -n c05xz5
NAME         REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 408%/50%   2         5         5          3h36m
```

---

# 9 Helm chart és automatizált telepítés

A chart a `helm/webapp` folderben van. A `templates/`-ben a config van, amit a `k8s/` folder tartalmából másoltam és paramétereztem be. Minden param a `values.yaml`-ból jön. A chart nem hoz létre namespace erőforrást, azt a `--create-namespace` flag intézi

# 9.5.A Chart validálása

```console
$ helm lint ./helm/webapp

==> Linting ./helm/webapp
[INFO] Chart.yaml: icon is recommended

1 chart(s) linted, 0 chart(s) failed
```

# 9.5.B Kubernetes erőforrások renderelése

```console
$ helm template webapp ./helm/webapp --namespace c05xz5
---
# Source: C05XZ5HW/templates/load-generator-configmap.yaml
apiVersion: v1
kind: ConfigMap
metadata:
    name: load-generator-config
    namespace: c05xz5

data:
    BACKEND_URL: "http://python-backend:6767"
    REQUEST_INTERVAL: "1"
    COMPUTE_DURATION: "5"
    CONCURRENT_REQUESTS: "3"

---
# Source: C05XZ5HW/templates/nginx-configmap.yaml
apiVersion: v1
kind: ConfigMap
metadata:
    name: nginx-config
    namespace: c05xz5
data:
    # The upstream port in nginx.conf comes from .Values.python.service.port (tpl).
    nginx.conf: |
        upstream python_backend {
            server python-backend:6767;
        }

        server {
            listen 80;
            server_name _;
            ...
        }

    index.html: |
        <!DOCTYPE html>
        <html lang="en">
        ...
        </html>

---
# Source: C05XZ5HW/templates/nginx-service.yaml
apiVersion: v1
kind: Service
metadata:
    name: nginx-frontend
    namespace: c05xz5
    labels:
        app: nginx-frontend
spec:
    type: NodePort
    selector:
        app: nginx-frontend
    ports:
        - name: http
          port: 80
          targetPort: 80
          nodePort: 30033

---
# Source: C05XZ5HW/templates/python-service.yaml
apiVersion: v1
kind: Service
metadata:
    name: python-backend
    namespace: c05xz5
    labels:
        app: python-backend
spec:
    type: ClusterIP
    selector:
        app: python-backend
    ports:
        - name: http
          port: 6767
          targetPort: 5000

---
# Source: C05XZ5HW/templates/load-generator-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
    name: python-load-generator
    namespace: c05xz5
    labels:
        app: python-load-generator
spec:
    replicas: 1
    selector:
        matchLabels:
            app: python-load-generator
    template:
        metadata:
            labels:
                app: python-load-generator
            annotations:
                # envFrom is read only at container start. This hash changes with the
                # ConfigMap, so `helm upgrade` restarts the pod and the new values apply.
                checksum/config: a72090cc3844d64d6e1f8eefaa122cd6793f79698aed19c565b73164ae4f99cd
        spec:
            containers:
                - name: python-load-generator
                  # Same image as the backend (task 2.3).
                  image: "python-homework:1.0"
                  imagePullPolicy: IfNotPresent
                  env:
                      - name: APP_MODE
                        value: "load-generator"
                  envFrom:
                      - configMapRef:
                            name: load-generator-config
                  resources:
                      limits:
                        cpu: 200m
                        memory: 128Mi
                      requests:
                        cpu: 50m
                        memory: 64Mi

---
# Source: C05XZ5HW/templates/nginx-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
    name: nginx-frontend
    namespace: c05xz5
    labels:
        app: nginx-frontend
spec:
    replicas: 1
    selector:
        matchLabels:
            app: nginx-frontend
    template:
        metadata:
            labels:
                app: nginx-frontend
            annotations:
                # Changes when the ConfigMap changes, so `helm upgrade` restarts nginx.
                checksum/config: 1f78f13ef6fc59083330911f7a48cd45bc36456ee85aab332ad344d0ba2faef2
        spec:
            containers:
                - name: nginx
                  image: nginx:stable
                  ports:
                      - name: http
                        containerPort: 80
                  volumeMounts:
                      - name: nginx-config
                        mountPath: /etc/nginx/conf.d
                        readOnly: true
                      - name: nginx-html
                        mountPath: /usr/share/nginx/html
                        readOnly: true
                  resources:
                      limits:
                        cpu: 250m
                        memory: 128Mi
                      requests:
                        cpu: 50m
                        memory: 64Mi
            volumes:
                - name: nginx-config
                  configMap:
                      name: nginx-config
                      items:
                          - key: nginx.conf
                            path: default.conf
                - name: nginx-html
                  configMap:
                      name: nginx-config
                      items:
                          - key: index.html
                            path: index.html

---
# Source: C05XZ5HW/templates/python-deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
    name: python-backend
    namespace: c05xz5
    labels:
        app: python-backend
spec:
    replicas: 2
    selector:
        matchLabels:
            app: python-backend
    template:
        metadata:
            labels:
                app: python-backend
        spec:
            containers:
                - name: python-backend
                  image: "python-homework:1.0"
                  imagePullPolicy: IfNotPresent
                  env:
                      - name: APP_MODE
                        value: "server"
                  ports:
                      - name: http
                        containerPort: 5000
                  readinessProbe:
                      httpGet:
                          path: /health
                          port: http
                      initialDelaySeconds: 2
                      periodSeconds: 5
                      timeoutSeconds: 3
                  livenessProbe:
                      httpGet:
                          path: /health
                          port: http
                      initialDelaySeconds: 10
                      periodSeconds: 10
                      timeoutSeconds: 5
                      failureThreshold: 3
                  resources:
                      limits:
                        cpu: 500m
                        memory: 256Mi
                      requests:
                        cpu: 100m
                        memory: 128Mi

---
# Source: C05XZ5HW/templates/python-hpa.yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
    name: python-hpa
    namespace: c05xz5
spec:
    scaleTargetRef:
        apiVersion: apps/v1
        kind: Deployment
        name: python-backend
    minReplicas: 2
    maxReplicas: 5
    metrics:
        - type: Resource
          resource:
              name: cpu
              target:
                  type: Utilization
                  averageUtilization: 50
```

# 9.5.C Telepítés

A korábban `kubectl`-lell létrehozott erőforrásokat először törölni kellett, mert a Helm nem vesz át olyan objektumot, amin nincs rajta a `app.kubernetes.io/managed-by: Helm` tagje.

```console
$ kubectl delete -f k8s/
configmap "load-generator-config" deleted from c05xz5 namespace
deployment.apps "python-load-generator" deleted from c05xz5 namespace
namespace "c05xz5" deleted
configmap "nginx-config" deleted from c05xz5 namespace
deployment.apps "nginx-frontend" deleted from c05xz5 namespace
service "nginx-frontend" deleted from c05xz5 namespace
deployment.apps "python-backend" deleted from c05xz5 namespace
horizontalpodautoscaler.autoscaling "python-hpa" deleted from c05xz5 namespace
service "python-backend" deleted from c05xz5 namespace
```

A namespace-t a `deploy.sh` hozta létre újra a `--create-namespace` kapcsolóval:

```console
$ ./deploy.sh
>>> release 'webapp' not found in 'c05xz5': installing
Release "webapp" does not exist. Installing it now.
NAME: webapp
LAST DEPLOYED: Fri Dec 18 01:17:45 2026
NAMESPACE: c05xz5
STATUS: deployed
REVISION: 1
DESCRIPTION: Install complete
TEST SUITE: None

NAME: webapp
LAST DEPLOYED: Fri Dec 18 01:17:45 2026
NAMESPACE: c05xz5
STATUS: deployed
REVISION: 1
DESCRIPTION: Install complete
RESOURCES:
==> v1/Pod(related)
NAME                                     READY   STATUS              RESTARTS   AGE
python-load-generator-5c5b67cbd4-4nwdz   0/1     ContainerCreating   0          1s
nginx-frontend-569c76bc78-jcm2l   0/1   ContainerCreating   0     1s
python-backend-6b87849675-jcdzr   0/1   ContainerCreating   0     0s
python-backend-6b87849675-tkb8c   0/1   ContainerCreating   0     1s

==> v2/HorizontalPodAutoscaler
NAME         REFERENCE                   TARGETS              MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: <unknown>/50%   2         5         2          1s

==> v1/ConfigMap
NAME                    DATA   AGE
load-generator-config   4      1s
nginx-config   2     1s

==> v1/Service
NAME             TYPE       CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
nginx-frontend   NodePort   10.43.209.145   <none>        80:30033/TCP   1s
python-backend   ClusterIP   10.43.226.60   <none>   6767/TCP   1s

==> v1/Deployment
NAME                    READY   UP-TO-DATE   AVAILABLE   AGE
python-load-generator   0/1     1            0           1s
nginx-frontend   0/1   1     0     1s
python-backend   0/2   2     0     1s


TEST SUITE: None
```

A backend 2 replikával indult. Két perc múlva már 5 replika futott, mert a load generator az alapértelmezett 1/5/3 beállítással is 241%-os CPU kihasználtságot okozott:

```console
$ kubectl get all,hpa,cm -n c05xz5
NAME                                         READY   STATUS    RESTARTS   AGE
pod/nginx-frontend-569c76bc78-jcm2l          1/1     Running   0          2m10s
pod/python-backend-6b87849675-598nq          1/1     Running   0          83s
pod/python-backend-6b87849675-c5jt8          1/1     Running   0          68s
pod/python-backend-6b87849675-fwvg2          1/1     Running   0          83s
pod/python-backend-6b87849675-jcdzr          1/1     Running   0          2m9s
pod/python-backend-6b87849675-tkb8c          1/1     Running   0          2m10s
pod/python-load-generator-5c5b67cbd4-4nwdz   1/1     Running   0          2m10s

NAME                     TYPE        CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
service/nginx-frontend   NodePort    10.43.209.145   <none>        80:30033/TCP   2m10s
service/python-backend   ClusterIP   10.43.226.60    <none>        6767/TCP       2m10s

NAME                                    READY   UP-TO-DATE   AVAILABLE   AGE
deployment.apps/nginx-frontend          1/1     1            1           2m10s
deployment.apps/python-backend          5/5     5            5           2m10s
deployment.apps/python-load-generator   1/1     1            1           2m10s

NAME                                               DESIRED   CURRENT   READY   AGE
replicaset.apps/nginx-frontend-569c76bc78          1         1         1       2m10s
replicaset.apps/python-backend-6b87849675          5         5         5       2m10s
replicaset.apps/python-load-generator-5c5b67cbd4   1         1         1       2m10s

NAME                                             REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
horizontalpodautoscaler.autoscaling/python-hpa   Deployment/python-backend   cpu: 241%/50%   2         5         5          2m10s

NAME                              DATA   AGE
configmap/kube-root-ca.crt        1      2m10s
configmap/load-generator-config   4      2m10s
configmap/nginx-config            2      2m10s
```

# 9.5.D Release vizsgálata

```console
$ helm list -n c05xz5
NAME  	NAMESPACE	REVISION	UPDATED                                	STATUS  	CHART         	APP VERSION
webapp	c05xz5   	1       	2026-12-18 01:17:45.785473233 +0100 CET	deployed	C05XZ5HW-0.1.0	1.0
```

```console
$ helm status webapp -n c05xz5
NAME: webapp
LAST DEPLOYED: Fri Dec 18 01:17:45 2026
NAMESPACE: c05xz5
STATUS: deployed
REVISION: 1
DESCRIPTION: Install complete
RESOURCES:
==> v1/Pod(related)
NAME                                     READY   STATUS    RESTARTS   AGE
python-load-generator-5c5b67cbd4-4nwdz   1/1     Running   0          6m38s
nginx-frontend-569c76bc78-jcm2l   1/1   Running   0     6m38s
python-backend-6b87849675-598nq   1/1   Running   0     5m51s
python-backend-6b87849675-c5jt8   1/1   Running   0     5m36s
python-backend-6b87849675-fwvg2   1/1   Running   0     5m51s
python-backend-6b87849675-jcdzr   1/1   Running   0     6m37s
python-backend-6b87849675-tkb8c   1/1   Running   0     6m38s

==> v2/HorizontalPodAutoscaler
NAME         REFERENCE                   TARGETS         MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 172%/50%   2         5         5          6m38s

==> v1/ConfigMap
NAME                    DATA   AGE
load-generator-config   4      6m38s
nginx-config   2     6m38s

==> v1/Service
NAME             TYPE       CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
nginx-frontend   NodePort   10.43.209.145   <none>        80:30033/TCP   6m38s
python-backend   ClusterIP   10.43.226.60   <none>   6767/TCP   6m38s

==> v1/Deployment
NAME                    READY   UP-TO-DATE   AVAILABLE   AGE
python-load-generator   1/1     1            1           6m38s
nginx-frontend   1/1   1     1     6m38s
python-backend   5/5   5     5     6m38s


TEST SUITE: None
```

A `helm get values` paramcs alapból csak a telepítéskor megadott valueokat mutatja. Ilyen nem volt, ezért `null` az eredmény. Az `--all` kapcsolóval a `values.yaml`-lel behelyettesített értékek így látszanak:

```console
$ helm get values webapp -n c05xz5
USER-SUPPLIED VALUES:
null

$ helm get values webapp -n c05xz5 --all
COMPUTED VALUES:
hpa:
  enabled: true
  maxReplicas: 5
  minReplicas: 2
  targetCPUUtilizationPercentage: 50
loadGenerator:
  config:
    computeDuration: 5
    concurrentRequests: 3
    requestInterval: 1
  replicas: 1
  resources:
    limits:
      cpu: 200m
      memory: 128Mi
    requests:
      cpu: 50m
      memory: 64Mi
nginx:
  image: nginx:stable
  replicas: 1
  resources:
    limits:
      cpu: 250m
      memory: 128Mi
    requests:
      cpu: 50m
      memory: 64Mi
  service:
    nodePort: 30033
    type: NodePort
python:
  image:
    pullPolicy: IfNotPresent
    repository: python-homework
    tag: "1.0"
  replicas: 2
  resources:
    limits:
      cpu: 500m
      memory: 256Mi
    requests:
      cpu: 100m
      memory: 128Mi
  service:
    port: 6767
```

# 9.5.E Konfiguráció módosítása és upgrade

A `values.yaml`-ben a `requestInterval` értékét átírtam `1`-ről `5`-re, majd újra lefuttattam a scriptet.

```console
$ ./deploy.sh
>>> release 'webapp' exists in 'c05xz5': upgrading
Release "webapp" has been upgraded. Happy Helming!
NAME: webapp
LAST DEPLOYED: Fri Dec 18 01:26:51 2026
NAMESPACE: c05xz5
STATUS: deployed
REVISION: 3
DESCRIPTION: Upgrade complete
TEST SUITE: None

NAME: webapp
LAST DEPLOYED: Fri Dec 18 01:26:51 2026
NAMESPACE: c05xz5
STATUS: deployed
REVISION: 3
DESCRIPTION: Upgrade complete
RESOURCES:
==> v1/Deployment
NAME                    READY   UP-TO-DATE   AVAILABLE   AGE
python-load-generator   1/1     1            1           9m6s
nginx-frontend   1/1   1     1     9m6s
python-backend   5/5   5     5     9m6s

==> v1/Pod(related)
NAME                                     READY   STATUS    RESTARTS   AGE
python-load-generator-769dff6cb4-cxskr   1/1     Running   0          67s
nginx-frontend-569c76bc78-jcm2l   1/1   Running   0     9m6s
python-backend-6b87849675-598nq   1/1   Running   0     8m19s
python-backend-6b87849675-c5jt8   1/1   Running   0     8m4s
python-backend-6b87849675-fwvg2   1/1   Running   0     8m19s
python-backend-6b87849675-jcdzr   1/1   Running   0     9m5s
python-backend-6b87849675-tkb8c   1/1   Running   0     9m6s

==> v2/HorizontalPodAutoscaler
NAME         REFERENCE                   TARGETS        MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: 94%/50%   2         5         5          9m6s

==> v1/ConfigMap
NAME                    DATA   AGE
load-generator-config   4      9m6s
nginx-config   2     9m6s

==> v1/Service
NAME             TYPE       CLUSTER-IP      EXTERNAL-IP   PORT(S)        AGE
nginx-frontend   NodePort   10.43.209.145   <none>        80:30033/TCP   9m6s
python-backend   ClusterIP   10.43.226.60   <none>   6767/TCP   9m6s


TEST SUITE: None
```

A pod watch-ban látszik, hogy csak a load generator indult újra, mert csak az ő ConfigMap-je változott. Az nginx és a backend podok maradtak ugyanazok.

```console
$ kubectl get pods -n c05xz5 -w
NAME                                     READY   STATUS    RESTARTS   AGE
nginx-frontend-569c76bc78-jcm2l          1/1     Running   0          7m47s
python-backend-6b87849675-598nq          1/1     Running   0          7m
python-backend-6b87849675-c5jt8          1/1     Running   0          6m45s
python-backend-6b87849675-fwvg2          1/1     Running   0          7m
python-backend-6b87849675-jcdzr          1/1     Running   0          7m46s
python-backend-6b87849675-tkb8c          1/1     Running   0          7m47s
python-load-generator-5c5b67cbd4-4nwdz   1/1     Running   0          7m47s
python-load-generator-769dff6cb4-cxskr   0/1     Pending   0          0s
python-load-generator-769dff6cb4-cxskr   0/1     Pending   0          0s
python-load-generator-769dff6cb4-cxskr   0/1     ContainerCreating   0          0s
python-load-generator-769dff6cb4-cxskr   0/1     ContainerCreating   0          1s
python-load-generator-769dff6cb4-cxskr   1/1     Running             0          1s
python-load-generator-5c5b67cbd4-4nwdz   1/1     Terminating         0          8m
python-load-generator-5c5b67cbd4-4nwdz   1/1     Terminating         0          8m
python-load-generator-5c5b67cbd4-4nwdz   0/1     Error               0          8m2s
python-load-generator-5c5b67cbd4-4nwdz   0/1     Error               0          8m3s
python-load-generator-5c5b67cbd4-4nwdz   0/1     Error               0          8m3s
```

Az érték frissült:

```console
$ kubectl exec deploy/python-load-generator -n c05xz5 -- printenv REQUEST_INTERVAL
5
```

```console
$ helm history webapp -n c05xz5
REVISION	UPDATED                 	STATUS    	CHART         	APP VERSION	DESCRIPTION
1       	Fri Dec 18 01:17:45 2026	superseded	C05XZ5HW-0.1.0	1.0        	Install complete
2       	Fri Dec 18 01:25:44 2026	failed    	C05XZ5HW-0.1.0	1.0        	Upgrade "webapp" failed: conflict occurred while applying object c05xz5/python-backend apps/v1, Kind=Deployment: Apply failed with 1 conflict: conflict with "k3s" with subresource "scale" using apps/v1: .spec.replicas
3       	Fri Dec 18 01:26:51 2026	deployed  	C05XZ5HW-0.1.0	1.0        	Upgrade complete
```

# 9.5.F Eltávolítás

```console
$ helm uninstall webapp -n c05xz5
release "webapp" uninstalled

$ kubectl get all,cm,secret -n c05xz5
NAME                         DATA   AGE
configmap/kube-root-ca.crt   1      9m49s

$ kubectl get ns c05xz5
NAME     STATUS   AGE
c05xz5   Active   9m54s
```

A `helm uninstall` törölte mind a 8 resourcet. Csak a `kube-root-ca.crt` maradt, amit a Kubernetes minden namespace-ben magától létrehoz. A namespace megmaradt, mert a `--create-namespace` hozta létre, a `kubectl delete ns c05xz5` paranccsal lehet törölni.

```console
$ kubectl get pods -n c05xz5 -w
...
nginx-frontend-569c76bc78-jcm2l          1/1     Terminating         0          9m46s
python-backend-6b87849675-jcdzr          1/1     Terminating         0          9m45s
python-backend-6b87849675-fwvg2          1/1     Terminating         0          8m59s
python-backend-6b87849675-tkb8c          1/1     Terminating         0          9m46s
python-backend-6b87849675-c5jt8          1/1     Terminating         0          8m44s
python-load-generator-769dff6cb4-cxskr   1/1     Terminating         0          107s
python-backend-6b87849675-598nq          1/1     Terminating         0          8m59s
...
python-backend-6b87849675-jcdzr          0/1     Completed           0          9m45s
python-backend-6b87849675-tkb8c          0/1     Completed           0          9m46s
nginx-frontend-569c76bc78-jcm2l          0/1     Completed           0          9m46s
python-backend-6b87849675-fwvg2          0/1     Completed           0          8m59s
python-backend-6b87849675-c5jt8          0/1     Completed           0          8m44s
python-backend-6b87849675-598nq          0/1     Completed           0          8m59s
python-load-generator-769dff6cb4-cxskr   0/1     Error               0          107s
...
```

Újratelepítés:

```console
$ ./deploy.sh
>>> release 'webapp' not found in 'c05xz5': installing
Release "webapp" does not exist. Installing it now.
NAME: webapp
LAST DEPLOYED: Fri Dec 18 01:27:44 2026
NAMESPACE: c05xz5
STATUS: deployed
REVISION: 1
DESCRIPTION: Install complete
TEST SUITE: None

NAME: webapp
LAST DEPLOYED: Fri Dec 18 01:27:44 2026
NAMESPACE: c05xz5
STATUS: deployed
REVISION: 1
DESCRIPTION: Install complete
RESOURCES:
==> v1/Pod(related)
NAME                                     READY   STATUS              RESTARTS   AGE
python-load-generator-769dff6cb4-rx2v9   0/1     ContainerCreating   0          0s
nginx-frontend-569c76bc78-2vzd8   0/1   ContainerCreating   0     0s
python-backend-6b87849675-9xq9c   0/1   ContainerCreating   0     0s
python-backend-6b87849675-g5pvj   0/1   ContainerCreating   0     0s

==> v2/HorizontalPodAutoscaler
NAME         REFERENCE                   TARGETS              MINPODS   MAXPODS   REPLICAS   AGE
python-hpa   Deployment/python-backend   cpu: <unknown>/50%   2         5         2          0s

==> v1/ConfigMap
NAME                    DATA   AGE
load-generator-config   4      0s
nginx-config   2     0s

==> v1/Service
NAME             TYPE       CLUSTER-IP     EXTERNAL-IP   PORT(S)        AGE
nginx-frontend   NodePort   10.43.172.67   <none>        80:30033/TCP   0s
python-backend   ClusterIP   10.43.186.136   <none>   6767/TCP   0s

==> v1/Deployment
NAME                    READY   UP-TO-DATE   AVAILABLE   AGE
python-load-generator   0/1     1            0           0s
nginx-frontend   0/1   1     0     0s
python-backend   0/2   2     0     0s


TEST SUITE: None
```

A backend ismét 2 replikával indult, majd a HPA felskálázta 5-re:

```console
$ kubectl get pods -n c05xz5 -w
...
python-backend-6b87849675-9xq9c          1/1     Running             0          6s
python-backend-6b87849675-g5pvj          1/1     Running             0          6s
python-backend-6b87849675-5wcqb          0/1     Pending             0          0s
python-backend-6b87849675-m6pbq          0/1     Pending             0          0s
...
python-backend-6b87849675-5wcqb          1/1     Running             0          6s
python-backend-6b87849675-m6pbq          1/1     Running             0          6s
python-backend-6b87849675-qrcn4          0/1     Pending             0          0s
...
python-backend-6b87849675-qrcn4          1/1     Running             0          6s
python-load-generator-769dff6cb4-rx2v9   1/1     Running             0          76s
```
