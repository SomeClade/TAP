#!/bin/bash
set -euo pipefail
exec k9s --kubeconfig /etc/rancher/k3s/k3s.yaml -n tihonov-lab6 --readonly
