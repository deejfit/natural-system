#!/bin/sh
set -eu
/docker/40-umami.sh
exec /docker-entrypoint.sh "$@"
