#!/usr/bin/env bash
set -euo pipefail

RELEASE="${RELEASE:-webapp}"
NAMESPACE="${NAMESPACE:-c05xz5}"
CHART="./helm/webapp"

cd "$(dirname "$0")"

if ! command -v helm >/dev/null 2>&1; then
    echo "error: helm is not installed" >&2
    exit 1
fi

if helm status "$RELEASE" -n "$NAMESPACE" >/dev/null 2>&1; then
    echo ">>> release '$RELEASE' exists in '$NAMESPACE': upgrading"
else
    echo ">>> release '$RELEASE' not found in '$NAMESPACE': installing"
fi

helm upgrade --install "$RELEASE" "$CHART" \
    --namespace "$NAMESPACE" \
    --create-namespace

echo
helm status "$RELEASE" -n "$NAMESPACE"
