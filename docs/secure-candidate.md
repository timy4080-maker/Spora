# Кандидат защищённого клиента Spora Pilot 0.2.3

Зафиксированный исходный код — 20de14fd823e5ce9585807203888b0e697fe44c9. Git blob Cargo.lock — e18fdb6b99375901169feb977f4542974fde5fe5. Срез доказательств — 6060f4ab2d038173197f6da913b731e5693b4c55. Между этими SHA изменены только отчёт Android и JSON наблюдений. [Исходники](https://github.com/timy4080-maker/spora-sec/tree/20de14fd823e5ce9585807203888b0e697fe44c9) · [Релиз](https://github.com/timy4080-maker/spora-sec/releases/tag/pilot-0.2.3-review).

| Цель | Артефакт или среда | Доказательство и пробел |
|---|---|---|
| Android основной | org.spora.sec.pilot, versionCode 5, ARM64 и x86-64 | SHA-256 da99aabfa5b7fa6d5d2b52e70b02206feb3be9298e27a25ebca8b3051de8c7d6. На realme Android 16 проверены обновление, получение квитанции за ответ и уведомления. |
| Android второй вариант | org.spora.sec.pair.pilot, versionCode 5, ARM64 и x86-64 | SHA-256 1527f27a1188a801fcf4e6f8af61b369f46a2af8fa47efdb89954ea9648ce2eb. На HONOR Android 17 проверены обновление и приём ответа. Android x86-64 входит в APK, физического прогона для него нет. |
| Фоновая работа | Физические телефоны | Задания запускались принудительно. Серия исключений, пауза и возобновление проверены в debug-пакете. Doze и смена мобильной сети для подписанного кандидата ожидают проверки. |
| CLI | Windows и Ubuntu | Проверки CI прошли на обоих SHA. Подписанные артефакты кандидата опубликованы для Android. |
| LAN Windows ↔ Pi | Историческая ветка f740398d7556de3505c08f90b6f1dfc3bf6338c9 | Между LAN-базой и кандидатом менялись Cargo.lock, клиент, provider, transport и появились Android/JNI. Для утверждения о CLI на этом кандидате потребуется отдельный LAN-прогон. |
| WAN и мобильная связь | Исторический пакет 0.2.2 и более ранние стенды | Исторические результаты сохраняются за своими версиями. На 0.2.3 подтверждён обмен при обновлении профилей. Для нового WAN-прогона зафиксировать сетевые пути, обработку на обоих устройствах и возврат квитанций при отключении одного Relay. |

[Физические наблюдения 0.2.3](https://github.com/timy4080-maker/spora-sec/blob/6060f4a/docs/android-pilot-023.md) · [Исторический WAN и Android](https://github.com/timy4080-maker/spora-sec/blob/4a62108/docs/android-pilot-review.md) · [LAN](https://github.com/timy4080-maker/spora-sec/blob/f740398/docs/physical-lan.md).

## Рабочие ветки

- Synthetic Android в spora-client остаётся локальной демонстрацией L0. Изменения выделяют spora-lab и добавляют JNI и интерфейс с локальными тестовыми ролями. Сохранены в исходном рабочем дереве. Перенос в защищённый Android имеет смысл для отдельных элементов интерфейса после проверки, поскольку модели профиля и шифрования различаются.
- Защищённый Android проверяется по PR #6 и указанному исходному SHA. Материалы физических испытаний уже опубликованы. Следующую интеграцию следует делать отдельной веткой от выбранного исходного SHA.
- Зависимость Relay от spora-client 60804711d61290a0b973435bb776d330db313438 опубликована в codex/sec01-reviewed-base. Windows CI успешен, исходный Ubuntu CI остановился на unused_mut в тестовой команде. [Повторный CI на a3c139c](https://github.com/timy4080-maker/spora-client/actions/runs/47296116742) прошёл на Ubuntu и Windows, по 40 тестов. Relay 97d5b5c и Gateway f5ab5fa имеют успешные опубликованные проверки. [CI клиента](https://github.com/timy4080-maker/spora-client/actions/runs/43825225605) · [PR Android](https://github.com/timy4080-maker/spora-sec/pull/6).

## Эксплуатация кандидата

Перед прогоном записать SHA исходников, хеш APK, ОС, способ подключения каждого устройства и активные маршруты. На двух тестовых телефонах сверить подпись, установить соответствующие пакеты поверх тестовых профилей и отправить по одному сообщению в каждом направлении. Для каждого записать время обработки и появления квитанции. Повторить с одним отключённым маршрутом, затем восстановить его и сверить число сообщений. Протоколы и обезличенные журналы хранить отдельно от ключей, ссылок активации и профилей.

Для CLI использовать отдельный checkout на SHA кандидата и сборку с Cargo.lock через cargo build --locked. [Runbook SEC-01](https://github.com/timy4080-maker/spora-sec/blob/20de14f/docs/runbook.md) · [Android](https://github.com/timy4080-maker/spora-sec/blob/20de14f/android/PILOT.md).

SEC-01 объявляет AGPL-3.0-only. Остальные first-party репозитории в реестре не объявляют лицензию. [Лицензии зависимостей SEC-01](https://github.com/timy4080-maker/spora-sec/blob/20de14f/docs/evidence/dependency-licenses.json).
