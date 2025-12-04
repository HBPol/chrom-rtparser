#!/bin/sh

CERT_DIR="/etc/nginx/certs"
CERT_PATH="$CERT_DIR/cert.pem"
KEY_PATH="$CERT_DIR/key.pem"

echo "Generating self-signed cert for CN=$APP_HOST_IP"

mkdir -p "$CERT_DIR"

openssl req -x509 -newkey rsa:2048 -nodes \
  -keyout "$KEY_PATH" \
  -out "$CERT_PATH" \
  -days 3650 \
  -subj "/CN=$APP_HOST_IP"

echo "Launching nginx..."
exec nginx -g "daemon off;"
