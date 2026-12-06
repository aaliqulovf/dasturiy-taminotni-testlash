#!/bin/bash
set -e    # biror buyruq xato bersa, skript to‘xtaydi

echo "== 1-bosqich: statik tahlil =="
ruff check .

echo "== 2-bosqich: unit testlar =="
pytest tests_unit -q

echo "== 3-bosqich: API testlar =="
python app.py > server.log 2>&1 &
trap "kill $!" EXIT     # oxirida serverni to‘xtatish
sleep 2
pytest tests_api -q

echo "== 4-bosqich: UI testlar =="
pytest tests tests_ui -q
