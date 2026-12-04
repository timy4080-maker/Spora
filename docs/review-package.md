# Полный пакет для ревью Spora

Срез на 3 декабря 2026 года, уточнения от 4 декабря. [Исходный срез](https://github.com/timy4080-maker/Spora/blob/afecb39/docs/review-package.md). Ревью охватывает архитектуру, код, доставку, безопасность и эксплуатацию. Результаты испытаний относятся к указанным версиям и условиям. Активные проверки работающих серверов и устройств требуют отдельного согласования.

## Порядок чтения

1. [Состояние проекта](team/project-status.md), [архитектурные решения](README.md), [контракты v0.1.1](contracts/v0.1/README.md).
2. Таблица версий ниже, [приёмочные сценарии](team/acceptance.md), [реестр покрытия](review-coverage.md) и [пакеты работ](team/work-packages.md).
3. Исходный код и отчёты модулей, затем [вопросы ревьюеру](review-questions.md) и открытые pull request.

## Зафиксированные версии

| Модуль | Версия и материалы | Границы |
|---|---|---|
| Контракты и архитектура | Исторический baseline 79261aef962f900eaf11c07cc58b6d3659859f17 соответствует очищенному коммиту c98aea50471cc925f3efe494538be99674d3b6fa. [Контракты](contracts/v0.1/README.md), [инварианты](contracts/v0.1/invariants.md), [приёмка](team/acceptance.md) | История документации очищена по решению владельца. Старый SHA сохранён для сопоставления и не открывается в новом репозитории. Копии спецификации входят в репозитории Client и Relay. |
| CLIENT-01 / DELIVERY-01 L0 | [60804711d61290a0b973435bb776d330db313438](https://github.com/timy4080-maker/spora-client/tree/60804711d61290a0b973435bb776d330db313438), [проверки](https://github.com/timy4080-maker/spora-client/blob/60804711d61290a0b973435bb776d330db313438/docs/verification.md), [решения ревью](https://github.com/timy4080-maker/spora-client/blob/60804711d61290a0b973435bb776d330db313438/docs/review-resolution.md) | Synthetic provider не шифрует текст. Незакоммиченный локальный эксперимент Android не входит в этот SHA и недоступен в пакете. |
| RELAY-01 / OPS-01 / QA-01 | [97d5b5c02ebc719f86d9d192aa42e1a25c913797](https://github.com/timy4080-maker/spora-relay/tree/97d5b5c02ebc719f86d9d192aa42e1a25c913797), [архитектура](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c02ebc719f86d9d192aa42e1a25c913797/docs/architecture.md), [эксплуатация](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c02ebc719f86d9d192aa42e1a25c913797/docs/runbook.md), [приёмка](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c02ebc719f86d9d192aa42e1a25c913797/docs/acceptance.md) | Зависимость client 6080471 доступна на GitHub. Эксперименты с crash процесса не подтверждают power loss. |
| SEC-01 и защищённая доставка | [6060f4ab2d038173197f6da913b731e5693b4c55](https://github.com/timy4080-maker/spora-sec/tree/6060f4ab2d038173197f6da913b731e5693b4c55), [security review](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/security-review.md), [libsignal](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/library-decision.md), [интеграция](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/integration.md), [проверки и размеры](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/verification.md) | [Оставшиеся замечания N3–N7](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/review-ad707a1.md). |
| Android Pilot 0.2.3 | APK из [20de14fd823e5ce9585807203888b0e697fe44c9](https://github.com/timy4080-maker/spora-sec/tree/20de14fd823e5ce9585807203888b0e697fe44c9), документация на 6060f4a. [Релиз и SHA-256](https://github.com/timy4080-maker/spora-sec/releases/tag/pilot-0.2.3-review), [проверка телефонов](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/android-pilot-023.md), [предыдущий пакет](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/android-pilot-review.md) | Фоновые задания запускались принудительно, время в Doze не измерялось. Версия 0.2.2 историческая. |
| GATEWAY-01 | [f5ab5faf956c428c2f8cc4bd8834c40363ebf9cf](https://github.com/timy4080-maker/spora-gateway/tree/f5ab5faf956c428c2f8cc4bd8834c40363ebf9cf), [приёмка](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5faf956c428c2f8cc4bd8834c40363ebf9cf/docs/acceptance.md), [результат стенда](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5faf956c428c2f8cc4bd8834c40363ebf9cf/docs/offline-lab.json), [оператор](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5faf956c428c2f8cc4bd8834c40363ebf9cf/docs/operator.md) | Стенд использует SEC ad707a1, Relay 97d5b5c и искусственный канал. |
| RADIO-01, SEC-02, NET-01 | [Контракты](contracts/v0.1/README.md), [состояние](team/project-status.md) | Реальное радио отложено владельцем. Процедура безопасного восстановления SEC-02 и реализация NET-01 не заявлены как готовые. |

## Интеграция и CI

SEC-01 [PR #3](https://github.com/timy4080-maker/spora-sec/pull/3), Android [PR #4](https://github.com/timy4080-maker/spora-sec/pull/4) и кандидат [PR #6](https://github.com/timy4080-maker/spora-sec/pull/6) открыты. Их базы различаются; оценивать нужно выбранные ревизии и diff каждого PR. Кандидат 0.2.3 содержит исправления PR #5.

На 3 декабря 2026 года GitHub API показывает по SEC 6060f4a и 20de14f четыре успешных job Windows/Ubuntu; Gateway f5ab5fa — два успешных job; Relay 97d5b5c — успешный Linux job. У Client 6080471 Windows job успешен, Ubuntu job завершился ошибкой; аннотация сообщает exit code 1. Причина по доступным данным не установлена. Повтор Ubuntu с сохранением первого упавшего шага внесён в вопросы ревьюеру. [Windows](https://github.com/timy4080-maker/spora-client/actions/runs/43825225605/job/133157364018) · [Ubuntu](https://github.com/timy4080-maker/spora-client/actions/runs/43825225605/job/133157363649). CI не заменяет security review или аппаратную приёмку.

## Воспроизведение

После клонирования каждого репозитория выполните `git checkout --detach <полный SHA из таблицы>` и сверяйте `git rev-parse HEAD`. Ветки по умолчанию могут содержать другой код. Для сборки Android используйте SHA артефакта 20de14f, для чтения отчёта — 6060f4a.

В каждом кодовом репозитории есть зафиксированные toolchain и Cargo.lock, команды сборки и проверок приведены в README. Запускайте проверки на отдельной машине без профилей участников. Клиент L0 — cargo test --workspace --locked; Relay — та же команда и scripts/verify.ps1 согласно README; SEC — cargo test --locked, для Android дополнительные инструкции в android/README.md; Gateway — cargo test --locked и scripts/offline_lab.py с закреплёнными двоичными файлами. Тесты физической сети и интернет-стенда требуют отдельной настройки.

SEC-01 распространяется по AGPL-3.0-only, его [инвентарь лицензий зависимостей](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/evidence/dependency-licenses.json) входит в пакет. Для остальных first-party репозиториев GitHub не показывает объявленной лицензии; правовой статус распространения требует решения владельца. Разрешение на сборку и запуск Client, Relay и Gateway для ревью должен дать владелец. Отчёт ревью не должен содержать личные ссылки активации, токены, ключи, содержимое профилей и пользовательские сообщения.

Условие владельца для M2 — письменное заключение внешнего специалиста по согласованному SHA и решение по замечаниям. Имеющийся отзыв о пакете содержит техническое ревью; в предоставленном тексте имя или организация специалиста и полный scope криптографической проверки не установлены. M3 требует реальных устройств и испытаний в эфире, которые владелец отложил.

[Зафиксированный кандидат 0.2.3](secure-candidate.md) · [Gateway и SEC-02](team/gateway-and-recovery.md).
