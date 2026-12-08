#!/usr/bin/env bash
# 把本仓库推送到已有 GitHub 仓库（覆盖旧内容）并开启 GitHub Pages
# 用法：GH_TOKEN=你的Token ./deploy-github.sh [owner/repo]
set -euo pipefail

: "${GH_TOKEN:?请先设置环境变量 GH_TOKEN，例如：GH_TOKEN=ghp_xxx ./deploy-github.sh}"

REPO_SLUG="${1:-bickerspropp529-png/PJH}"
API="https://api.github.com"
OWNER="${REPO_SLUG%%/*}"
REPO="${REPO_SLUG#*/}"

echo "① 校验 Token 并获取用户名..."
USER=$(curl -sf -H "Authorization: Bearer ${GH_TOKEN}" -H "Accept: application/vnd.github+json" "${API}/user" \
  | sed -n 's/.*"login": *"\([^"]*\)".*/\1/p')
[ -z "${USER}" ] && { echo "✗ Token 无效或未取到用户名"; exit 1; }
echo "   登录用户：${USER}（目标仓库：${REPO_SLUG}）"

echo "② 关联远程仓库并强制推送 main（覆盖旧网站）..."
git remote remove origin 2>/dev/null || true
git remote add origin "https://x-access-token:${GH_TOKEN}@github.com/${REPO_SLUG}.git"
git push -u origin main --force

echo "③ 开启 GitHub Pages（main 分支根目录）..."
curl -sf -X POST -H "Authorization: Bearer ${GH_TOKEN}" -H "Accept: application/vnd.github+json" \
  "${API}/repos/${REPO_SLUG}/pages" \
  -d '{"source":{"branch":"main","path":"/"}}' >/dev/null \
  || echo "   Pages 已开启，或需在仓库 Settings → Pages 手动选择 main 分支"

echo "✓ 完成！网站地址：https://${OWNER}.github.io/${REPO}/"
