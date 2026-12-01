# Savdo Daftar — So'rovnoma (@savdodaftar_sorov_bot)

Бот, в котором агенты LAZA заполняют анкету продавцов базаров и магазинов:
нужен ли им Telegram-бот Savdo Daftar (долги, заказы, остатки) и сколько они готовы платить.

## Что умеет
- Агент нажимает «📝 Yangi so'rovnoma» и проходит 7 вопросов кнопками (на узбекском).
- Перед сохранением показывает карточку для проверки: «Saqlash» / «Bekor qilish».
- Владельцу приходит короткое уведомление о каждой анкете.
- «📊 Итоги» (только владелец): сводка в цифрах + Excel со всеми анкетами.
- «👥 Агенты» (только владелец): кто имеет доступ, закрыть доступ.
- Новый человек жмёт «Start» → владельцу приходит запрос «Разрешить / Отклонить».

## Файлы
- `bot.py` — бот; `questions.py` — тексты вопросов; `db.py` — база (SQLite, `data/sorov.db`);
  `report.py` — сводка и Excel; `install.sh`, `laza_sorov_bot.service` — установка на сервер.

## Установка на сервер (Termius, «LAZA сервер»)
```bash
git clone https://github.com/swimmer0821-cell/savdo_sorov_bot.git /opt/laza_sorov_bot
bash /opt/laza_sorov_bot/install.sh
nano /opt/laza_sorov_bot/.env        # вписать BOT_TOKEN и ADMIN_IDS, сохранить Ctrl+O, Enter, Ctrl+X
systemctl restart laza_sorov_bot
journalctl -u laza_sorov_bot -n 20   # проверка: должна быть строка «Бот анкеты запущен»
```

## Обновление
```bash
cd /opt/laza_sorov_bot && git pull && bash install.sh && systemctl restart laza_sorov_bot
```
