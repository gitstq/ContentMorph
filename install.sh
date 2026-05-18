#!/bin/bash
# ContentMorph Installation Script

set -e

echo "🚀 ContentMorph Installation Script"
echo "===================================="
echo ""

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo "📋 Checking Python version..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
    PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
    PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

    if [ "$PYTHON_MAJOR" -ge 3 ] && [ "$PYTHON_MINOR" -ge 9 ]; then
        echo -e "${GREEN}✅ Python $PYTHON_VERSION found (>= 3.9)${NC}"
    else
        echo -e "${RED}❌ Python 3.9+ required, found $PYTHON_VERSION${NC}"
        exit 1
    fi
else
    echo -e "${RED}❌ Python 3 not found. Please install Python 3.9+${NC}"
    exit 1
fi

echo ""
echo "📦 Installing ContentMorph..."

chmod +x main.py check_env.py

if pip3 install -e . 2>/dev/null || pip install -e . 2>/dev/null; then
    echo -e "${GREEN}✅ Installed with pip (editable mode)${NC}"
else
    echo "⚠️  pip install failed, creating manual symlink..."

    if [ -d "$HOME/.local/bin" ]; then
        INSTALL_DIR="$HOME/.local/bin"
    elif [ -d "/usr/local/bin" ] && [ -w "/usr/local/bin" ]; then
        INSTALL_DIR="/usr/local/bin"
    else
        INSTALL_DIR="$HOME/bin"
        mkdir -p "$INSTALL_DIR"
    fi

    cat > "$INSTALL_DIR/contentmorph" << EOF
#!/bin/bash
python3 $(pwd)/main.py "\$@"
EOF

    chmod +x "$INSTALL_DIR/contentmorph"
    echo -e "${GREEN}✅ Command installed to: $INSTALL_DIR/contentmorph${NC}"

    if [[ ":$PATH:" != *":$INSTALL_DIR:"* ]]; then
        echo -e "${YELLOW}⚠️  $INSTALL_DIR is not in your PATH${NC}"
        echo "   Add this to your shell profile:"
        echo "   export PATH=\"$INSTALL_DIR:\$PATH\""
    fi
fi

echo ""
echo "🤖 Checking Ollama (optional, for AI-powered features)..."
if command -v ollama &> /dev/null; then
    echo -e "${GREEN}✅ Ollama found${NC}"
    ollama list 2>/dev/null | head -10 || echo "   (Could not list models)"
else
    echo -e "${YELLOW}⚠️  Ollama not found${NC}"
    echo "   Install from: https://ollama.com"
    echo "   ContentMorph will work in fallback mode without AI features"
fi

echo ""
echo "🧪 Running basic test..."
if python3 main.py --version 2>/dev/null; then
    echo -e "${GREEN}✅ Basic test passed${NC}"
else
    echo -e "${RED}❌ Basic test failed${NC}"
    exit 1
fi

echo ""
echo "===================================="
echo -e "${GREEN}🎉 Installation complete!${NC}"
echo ""
echo "Quick start:"
echo "  contentmorph --help"
echo "  contentmorph 'https://example.com' --format summary"
echo "  contentmorph ./document.txt --format mindmap"
echo ""
