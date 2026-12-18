## Helm chart usage

```sh
helm template webapp ./helm/webapp --namespace c05xz5
./deploy.sh
helm uninstall webapp -n c05xz5
```
