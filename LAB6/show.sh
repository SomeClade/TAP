#!/bin/bash
set -eux
k3s --version
k9s version --short
k3s kubectl get nodes
k3s kubectl -n tihonov-lab6 get pods
k3s kubectl -n tihonov-lab6 get pvc
