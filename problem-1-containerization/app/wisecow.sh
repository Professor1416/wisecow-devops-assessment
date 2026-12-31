#!/usr/bin/env bash

set -u

SRVPORT=4499

prerequisites() {
    local missing=0

    for cmd in fortune cowsay nc; do
        if ! command -v "$cmd" >/dev/null 2>&1; then
            echo "Missing prerequisite: $cmd" >&2
            missing=1
        fi
    done

    if [ "$missing" -ne 0 ]; then
        exit 1
    fi
}

handle_request() {
    local wisdom body

    wisdom="$(fortune 2>/dev/null || true)"

    if [ -z "$wisdom" ]; then
        wisdom="Keep learning. Every step counts!"
    fi

    body="$(cowsay "$wisdom")"

    printf 'HTTP/1.1 200 OK\r\n'
    printf 'Content-Type: text/html; charset=utf-8\r\n'
    printf 'Connection: close\r\n'
    printf '\r\n'
    printf '<pre>%s</pre>\n' "$body"
}

main() {
    prerequisites
    echo "Wisecow HTTP server listening on port=$SRVPORT..."

    while true; do
        handle_request | nc -lN "$SRVPORT"
        sleep 0.1
    done
}

main
