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
  `report.py` — сводка и Excel; `install.sh`, `savdo_sorov.service` — установка на сервер.

## Установка на сервер (Termius, «LAZA сервер»)
```bash
git clone https://github.com/swimmer0821-cell/savdo_sorov_bot.git /opt/savdo_sorov
bash /opt/savdo_sorov/install.sh
nano /opt/savdo_sorov/.env        # вписать BOT_TOKEN и ADMIN_IDS, сохранить Ctrl+O, Enter, Ctrl+X
systemctl restart savdo_sorov
journalctl -u savdo_sorov -n 20   # проверка: должна быть строка «Бот анкеты запущен»
```

## Обновление
```bash
cd /opt/savdo_sorov && git pull && bash install.sh && systemctl restart savdo_sorov
```
