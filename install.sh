#!/bin/bash
# Установка/обновление бота анкеты на сервере. Запуск: bash install.sh
set -e
cd /opt/laza_sorov_bot
python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
cp -n .env.example .env || true
cp laza_sorov_bot.service /etc/systemd/system/laza_sorov_bot.service
systemctl daemon-reload
systemctl enable laza_sorov_bot >/dev/null
echo "Готово. Впишите BOT_TOKEN и ADMIN_IDS в /opt/laza_sorov_bot/.env и запустите: systemctl restart laza_sorov_bot"
