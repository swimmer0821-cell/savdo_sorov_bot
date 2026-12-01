#!/bin/bash
# Установка/обновление бота анкеты на сервере. Запуск: bash install.sh
set -e
cd /opt/savdo_sorov
python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
cp -n .env.example .env || true
cp savdo_sorov.service /etc/systemd/system/savdo_sorov.service
systemctl daemon-reload
systemctl enable savdo_sorov >/dev/null
echo "Готово. Впишите BOT_TOKEN и ADMIN_IDS в /opt/savdo_sorov/.env и запустите: systemctl restart savdo_sorov"
