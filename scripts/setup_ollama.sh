#!/usr/bin/env bash
set -e

ROUTER_MODEL="${OLLAMA_ROUTER_MODEL:-llama3.2:3b}"

echo "=== OpenClaw — Setup Ollama ==="

# 1. Vérifier si Ollama est installé
if command -v ollama &>/dev/null; then
    echo "✓ Ollama déjà installé : $(ollama --version 2>/dev/null || echo 'version inconnue')"
else
    echo "→ Installation d'Ollama..."
    curl -fsSL https://ollama.ai/install.sh | sh
    echo "✓ Ollama installé"
fi

# 2. Vérifier si le service tourne
if curl -s --max-time 3 http://localhost:11434/api/tags &>/dev/null; then
    echo "✓ Service Ollama en cours d'exécution"
else
    echo "→ Démarrage du service Ollama en arrière-plan..."
    ollama serve &>/dev/null &
    sleep 4
    if curl -s --max-time 3 http://localhost:11434/api/tags &>/dev/null; then
        echo "✓ Service Ollama démarré"
    else
        echo "✗ Impossible de démarrer Ollama. Lance 'ollama serve' manuellement."
        exit 1
    fi
fi

# 3. Vérifier si le modèle routeur est disponible
if ollama list 2>/dev/null | grep -q "$ROUTER_MODEL"; then
    echo "✓ Modèle déjà disponible : $ROUTER_MODEL"
else
    echo "→ Téléchargement du modèle routeur : $ROUTER_MODEL (quelques minutes)..."
    ollama pull "$ROUTER_MODEL"
    echo "✓ Modèle prêt : $ROUTER_MODEL"
fi

echo ""
echo "=== Setup terminé ==="
echo ""
echo "Prochaines étapes :"
echo "  1. cp .env.example .env && nano .env   # renseigne tes clés"
echo "  2. pip install -r requirements.txt"
echo "  3. python -m openclaw.bot.handler       # démarre le bot"
