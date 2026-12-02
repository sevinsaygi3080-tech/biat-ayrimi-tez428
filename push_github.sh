#!/usr/bin/env bash
# Kullanim:  GITHUB_TOKEN=...  bash push_github.sh
# Token yalniz ortam degiskeninden okunur; dosyaya ve .git/config'e YAZILMAZ.
set -euo pipefail

REPO="${REPO:-biat-ayrimi-tez428}"
GIT_USER="${GIT_USER:?GIT_USER gerekli (GitHub kullanici adiniz)}"

if [ -z "${GITHUB_TOKEN:-}" ]; then
  echo "HATA: GITHUB_TOKEN bos." >&2
  echo "  GITHUB_TOKEN=... GIT_USER=... bash push_github.sh" >&2
  exit 1
fi

API="https://api.github.com"

echo "1/4  Kimlik dogrulaniyor..."
LOGIN=$(curl -sS -H "Authorization: Bearer $GITHUB_TOKEN" \
             -H "Accept: application/vnd.github+json" "$API/user" \
        | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('login') or '')")
if [ -z "$LOGIN" ]; then
  echo "HATA: token gecersiz veya yetkisiz." >&2
  exit 1
fi
echo "     kullanici: $LOGIN"

echo "2/4  Depo olusturuluyor (varsa atlanir)..."
CODE=$(curl -sS -o /tmp/gh_repo.json -w '%{http_code}' \
  -X POST -H "Authorization: Bearer $GITHUB_TOKEN" \
  -H "Accept: application/vnd.github+json" \
  -d "{\"name\":\"$REPO\",\"description\":\"Biat ayrimi tez 428 - kaynak denetimi, duzeltme kayitlari, teslim zinciri\",\"private\":false,\"has_issues\":true,\"has_wiki\":false}" \
  "$API/user/repos")
if [ "$CODE" = "201" ]; then
  echo "     olusturuldu: https://github.com/$LOGIN/$REPO"
elif [ "$CODE" = "422" ]; then
  echo "     zaten var, devam ediliyor."
else
  echo "HATA: depo olusturulamadi (HTTP $CODE)"; cat /tmp/gh_repo.json; exit 1
fi

echo "3/4  Uzak kayit..."
# Token .git/config e ve diske yazilmaz; yalniz bu komutun bellekteki URL indedir.
push_url="https://${LOGIN}:${GITHUB_TOKEN}@github.com/${LOGIN}/${REPO}.git"
git remote remove origin 2>/dev/null || true
git remote add origin "https://github.com/$LOGIN/$REPO.git"

echo "4/4  Push..."
git push -u "$push_url" main:main

echo
echo "TAMAM  ->  https://github.com/$LOGIN/$REPO"
