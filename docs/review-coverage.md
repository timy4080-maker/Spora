# Реестр приёмочных проверок для ревью

Срез 3 декабря 2026 года. «Частично» означает наличие связанных проверок в источнике. Для полного оракула требуется отдельная сверка. Выводы относятся к указанным в источниках версиям.

| Проверки | Покрытие и оставшаяся граница | Источники |
|---|---|---|
| AC-01–04 | Частично. Синтетический клиент и Relay проверяют повтор, crash процесса, quota/expiry и курсоры. Полный оракул каждой проверки и модель диска требуют сверки. | [Client](https://github.com/timy4080-maker/spora-client/blob/60804711d61290a0b973435bb776d330db313438/docs/verification.md), [Relay](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c02ebc719f86d9d192aa42e1a25c913797/docs/acceptance.md) |
| AC-05–08 | Частично. Есть проверки локального приёма, повторов и device sessions; полный набор отдельных оракулов, в том числе SEC-02 и own-sync, требует независимой сверки. | [Client](https://github.com/timy4080-maker/spora-client/blob/60804711d61290a0b973435bb776d330db313438/docs/verification.md), [SEC](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/verification.md) |
| AC-09, AC-11, AC-13–14 | Частично. Gateway описывает программные проверки с искусственным каналом на Gateway f5ab5fa, SEC ad707a1 и Relay 97d5b5c. Покрытие кандидата SEC 6060f4a ожидает нового прогона. Штатная интеграция и реальные радиоусловия остаются открыты. | [Gateway](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5faf956c428c2f8cc4bd8834c40363ebf9cf/docs/acceptance.md) |
| AC-10, AC-12, AC-15 | Аппаратная часть не выполнена. Реальное радио, counters, эфир и repeater требуют реализации и оборудования. | [Контракт MeshCore](contracts/v0.1/meshcore.md), [сценарии](team/acceptance.md) |
| AC-16 | Выполнение в просмотренном коде не подтверждено. | [NET-01](contracts/v0.1/anti-dpi.md) |
| AC-17 | Частично. Измерения библиотеки приведены в отчёте SEC. Полный граф и сценарии реального радио требуют проверки. | [SEC verification](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/verification.md) |
| AC-18 | Полный сценарий независимых операторов и отсутствия центральных сервисов не подтверждён. | [Критерии](team/acceptance.md) |
| AC-19 | Частично. В Relay/Gateway проверены отдельные случаи старого snapshot. Полный rollback системы и SEC-02 остаются открытыми. | [Relay](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c02ebc719f86d9d192aa42e1a25c913797/docs/acceptance.md), [Gateway](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5faf956c428c2f8cc4bd8834c40363ebf9cf/docs/acceptance.md) |

Подробный оракул каждого AC находится в [матрице требований](team/acceptance.md). Ревьюеру следует отметить каждый подпункт как passed, failed, blocked или not-run с версией, окружением и доказательством.

## Ведомость по отдельным AC

| AC | Результат | Версия, среда и отчёт | Оставшаяся проверка |
|---|---|---|---|
| AC-01 | Повторы запроса и PUT | [6080471, локальный Rust](https://github.com/timy4080-maker/spora-client/blob/6080471/docs/verification.md) · [97d5b5c, Windows Rust и HTTP/TLS](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c/docs/acceptance.md) | Полный цикл из 100 повторов на выбранном комплекте |
| AC-02 | Перезапуск процесса вокруг записи | [97d5b5c, Windows Rust и HTTP/TLS](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c/docs/acceptance.md) | Потеря питания после ACK |
| AC-03 | Квоты, expiry и clock guard | [97d5b5c, Windows Rust и HTTP/TLS](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c/docs/acceptance.md) | Сквозной прогон всех переходов |
| AC-04 | Курсоры и удалённые записи | [97d5b5c, Windows Rust и HTTP/TLS](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c/docs/acceptance.md) | Полный конкурентный сценарий оракула |
| AC-05 | Приём до consume и восстановление | [6080471, локальный Rust](https://github.com/timy4080-maker/spora-client/blob/6080471/docs/verification.md) · [исторические прогоны SEC, отчёт на 6060f4a](https://github.com/timy4080-maker/spora-sec/blob/6060f4a/docs/verification.md) | Два независимых прогона полного оракула на кандидате |
| AC-06 | HTTP-проверки полномочий | [97d5b5c, Windows Rust и HTTP/TLS](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c/docs/acceptance.md) | Сверка всех ролей и утечек журналов |
| AC-07 | Транзакции и тесты libsignal на исторических версиях | [исторические прогоны SEC, отчёт на 6060f4a](https://github.com/timy4080-maker/spora-sec/blob/6060f4a/docs/verification.md) | Полный набор callbacks, controls и CAS на кандидате |
| AC-08 | Модель отдельных адресатов и сессий | [6080471, локальный Rust](https://github.com/timy4080-maker/spora-client/blob/6080471/docs/verification.md) · [исторические прогоны SEC, отчёт на 6060f4a](https://github.com/timy4080-maker/spora-sec/blob/6060f4a/docs/verification.md) | Own-sync и отказ одного из нескольких адресатов на кандидате |
| AC-09 | Crash до и после spool commit, повтор Relay PUT | [Gateway f5ab5fa, SEC ad707a1, Relay 97d5b5c, loopback](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5fa/docs/acceptance.md) | Штатный клиент |
| AC-10 | Векторы фреймов прошли валидатор | [v0.1.1, документация и векторы](team/acceptance.md) | Другая реализация и реальный адаптер |
| AC-11 | Обратная квитанция через имитатор | [f5ab5fa, процессы на loopback](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5fa/docs/acceptance.md) | Реальная радиосвязь и штатный клиент |
| AC-12 | Контракт счётчиков и replay | [v0.1.1, документация и векторы](team/acceptance.md) | Прогон reboot и commissioning отсутствует |
| AC-13 | Проверены лимиты bundle и частичных передач | [f5ab5fa, процессы на loopback](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5fa/docs/acceptance.md) | Аппаратный airtime |
| AC-14 | Возвращение IP в лаборатории | [f5ab5fa, процессы на loopback](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5fa/docs/acceptance.md) | Повтор через штатный клиент |
| AC-15 | Есть сценарий испытания | [v0.1.1, документация и векторы](team/acceptance.md) | Аппаратный прогон отложен |
| AC-16 | Есть контракт helper | [v0.1.1, контракт NET-01](contracts/v0.1/anti-dpi.md) | Реализация и проверка отката |
| AC-17 | Опубликованы измерения SEC | [исторические прогоны SEC, отчёт на 6060f4a](https://github.com/timy4080-maker/spora-sec/blob/6060f4a/docs/verification.md) | Prerequisite после restart и перенос по радио |
| AC-18 | Есть сценарий испытания | [v0.1.1, документация и векторы](team/acceptance.md) | Полный прогон на независимых узлах |
| AC-19 | Проверки отдельных старых снимков | [97d5b5c, Windows Rust и HTTP/TLS](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c/docs/acceptance.md) · [f5ab5fa, процессы на loopback](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5fa/docs/acceptance.md) | Полный откат, потеря диска и SEC-02 |

На Client a3c139c после исправления тестовой команды прошли по 40 тестов на Ubuntu и Windows. В строках AC-01, AC-05 и AC-08 статус отдельных условий полного оракула по-прежнему требует сверки. [CI](https://github.com/timy4080-maker/spora-client/actions/runs/47296116742).
