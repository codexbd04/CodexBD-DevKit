#!/usr/bin/env bash
set -euo pipefail

REPO_USER="${CODEXBD_GH_USER:-codexbd04}"
REPO_NAME="${CODEXBD_GH_REPO:-CodexBD-DevKit}"
REPO_BRANCH="${CODEXBD_GH_BRANCH:-main}"
REPO_URL="https://github.com/${REPO_USER}/${REPO_NAME}.git"
RAW_BASE="https://raw.githubusercontent.com/${REPO_USER}/${REPO_NAME}/${REPO_BRANCH}"
TARGET_DIR="${HOME}/${REPO_NAME}"
DEV_NAME="Khokon Talukdar"
BRAND="CodexBD"
CONTACT="https://www.facebook.com/Khokon.talukder.2026"

CYAN="\033[96m"
GREEN="\033[92m"
YELLOW="\033[93m"
RED="\033[91m"
RESET="\033[0m"

echo -e "${CYAN}=== ${BRAND} DevKit Installer ===${RESET}"
echo -e "${GREEN}DEV:${RESET} ${DEV_NAME} | ${CONTACT}"

if command -v pkg >/dev/null 2>&1; then
  pkg update -y
  pkg install -y python git curl openssh nano
fi

mkdir -p "${TARGET_DIR}"

if command -v git >/dev/null 2>&1 && git ls-remote "${REPO_URL}" >/dev/null 2>&1; then
  if [ -d "${TARGET_DIR}/.git" ]; then
    echo -e "${YELLOW}Updating repository...${RESET}"#!/usr/bin/env bash
set -euo pipefail

REPO_USER="${CODEXBD_GH_USER:-codexbd04}"
REPO_NAME="${CODEXBD_GH_REPO:-CodexBD-DevKit}"
REPO_BRANCH="${CODEXBD_GH_BRANCH:-main}"
REPO_URL="https://github.com/${REPO_USER}/${REPO_NAME}.git"
RAW_BASE="https://raw.githubusercontent.com/${REPO_USER}/${REPO_NAME}/${REPO_BRANCH}"
TARGET_DIR="${HOME}/${REPO_NAME}"
DEV_NAME="Khokon Talukdar"
BRAND="CodexBD"
CONTACT="https://www.facebook.com/Khokon.talukder.2026"

CYAN="\033[96m"
GREEN="\033[92m"
YELLOW="\033[93m"
RED="\033[91m"
RESET="\033[0m"

echo -e "${CYAN}=== ${BRAND} DevKit Installer ===${RESET}"
echo -e "${GREEN}DEV:${RESET} ${DEV_NAME} | ${CONTACT}"

if command -v pkg >/dev/null 2>&1; then
  pkg update -y
  pkg install -y python git curl openssh nano
fi

mkdir -p "${TARGET_DIR}"

if command -v git >/dev/null 2>&1 && git ls-remote "${REPO_URL}" >/dev/null 2>&1; then
  if [ -d "${TARGET_DIR}/.git" ]; then
    echo -e "${YELLOW}Updating repository...${RESET}"
    git -C "${TARGET_DIR}" fetch origin "${REPO_BRANCH}"
    git -C "${TARGET_DIR}" checkout "${REPO_BRANCH}"
    git -C "${TARGET_DIR}" pull --ff-only origin "${REPO_BRANCH}"
  else
    rm -rf "${TARGET_DIR}"
    echo -e "${YELLOW}Cloning ${REPO_URL}...${RESET}"
    git clone --branch "${REPO_BRANCH}" "${REPO_URL}" "${TARGET_DIR}"
  fi
else
  echo -e "${YELLOW}Downloading files via raw GitHub URLs...${RESET}"
  curl -fsSL "${RAW_BASE}/codex_devkit.py" -o "${TARGET_DIR}/codex_devkit.py"
  curl -fsSL "${RAW_BASE}/README.md" -o "${TARGET_DIR}/README.md" || true
  curl -fsSL "${RAW_BASE}/.gitignore" -o "${TARGET_DIR}/.gitignore" || true
  curl -fsSL "${RAW_BASE}/LICENSE" -o "${TARGET_DIR}/LICENSE" || true
fi

if [ ! -f "${TARGET_DIR}/codex_devkit.py" ]; then
  echo -e "${RED}Error: codex_devkit.py not found in ${TARGET_DIR}${RESET}"
  exit 1
fi

chmod +x "${TARGET_DIR}/codex_devkit.py"

BASHRC="${HOME}/.bashrc"
ALIAS_CMD="alias devkit='python ${TARGET_DIR}/codex_devkit.py'"
touch "${BASHRC}"
if ! grep -qxF "${ALIAS_CMD}" "${BASHRC}"; then
  echo "${ALIAS_CMD}" >> "${BASHRC}"
  echo -e "${GREEN}Added alias:${RESET} devkit"
fi

echo -e "${GREEN}Setup complete!${RESET} Run ${CYAN}devkit${RESET} (or ${CYAN}python ${TARGET_DIR}/codex_devkit.py${RESET}) to launch."
    git -C "${TARGET_DIR}" fetch origin "${REPO_BRANCH}"
    git -C "${TARGET_DIR}" checkout "${REPO_BRANCH}"
    git -C "${TARGET_DIR}" pull --ff-only origin "${REPO_BRANCH}"
  else
    rm -rf "${TARGET_DIR}"
    echo -e "${YELLOW}Cloning ${REPO_URL}...${RESET}"
    git clone --branch "${REPO_BRANCH}" "${REPO_URL}" "${TARGET_DIR}"
  fi
else
  echo -e "${YELLOW}Downloading files via raw GitHub URLs...${RESET}"
  curl -fsSL "${RAW_BASE}/codex_devkit.py" -o "${TARGET_DIR}/codex_devkit.py"
  curl -fsSL "${RAW_BASE}/README.md" -o "${TARGET_DIR}/README.md" || true
  curl -fsSL "${RAW_BASE}/.gitignore" -o "${TARGET_DIR}/.gitignore" || true
  curl -fsSL "${RAW_BASE}/LICENSE" -o "${TARGET_DIR}/LICENSE" || true
fi

if [ ! -f "${TARGET_DIR}/codex_devkit.py" ]; then
  echo -e "${RED}Error: codex_devkit.py not found in ${TARGET_DIR}${RESET}"
  exit 1
fi

chmod +x "${TARGET_DIR}/codex_devkit.py"

BASHRC="${HOME}/.bashrc"
ALIAS_CMD="alias devkit='python ${TARGET_DIR}/codex_devkit.py'"
touch "${BASHRC}"
if ! grep -qxF "${ALIAS_CMD}" "${BASHRC}"; then
  echo "${ALIAS_CMD}" >> "${BASHRC}"
  echo -e "${GREEN}Added alias:${RESET} devkit"
fi

echo -e "${GREEN}Setup complete!${RESET} Run ${CYAN}devkit${RESET} (or ${CYAN}python ${TARGET_DIR}/codex_devkit.py${RESET}) to launch."
