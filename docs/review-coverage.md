# Реестр приёмочных проверок для ревью

Срез 3 декабря 2026 года. «Частично» означает наличие связанных проверок в источнике. Для полного оракула требуется отдельная сверка. Выводы относятся к указанным в источниках версиям.

| Проверки | Покрытие и оставшаяся граница | Источники |
|---|---|---|
| AC-01–04 | Частично. Синтетический клиент и Relay проверяют повтор, crash процесса, quota/expiry и курсоры. Полный оракул каждой проверки и модель диска требуют сверки. | [Client](https://github.com/timy4080-maker/spora-client/blob/60804711d61290a0b973435bb776d330db313438/docs/verification.md), [Relay](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c02ebc719f86d9d192aa42e1a25c913797/docs/acceptance.md) |
| AC-05–08 | Частично. Есть проверки локального приёма, повторов и device sessions; полный набор отдельных оракулов, в том числе SEC-02 и own-sync, требует независимой сверки. | [Client](https://github.com/timy4080-maker/spora-client/blob/60804711d61290a0b973435bb776d330db313438/docs/verification.md), [SEC](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/verification.md) |
| AC-09, AC-11, AC-13–14 | Частично. Gateway описывает программные проверки с искусственным каналом на закреплённых версиях. Штатная интеграция и реальные радиоусловия остаются открыты. | [Gateway](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5faf956c428c2f8cc4bd8834c40363ebf9cf/docs/acceptance.md) |
| AC-10, AC-12, AC-15 | Аппаратная часть не выполнена. Реальное радио, counters, эфир и repeater требуют реализации и оборудования. | [Контракт MeshCore](contracts/v0.1/meshcore.md), [сценарии](team/acceptance.md) |
| AC-16 | Выполнение в просмотренном коде не подтверждено. | [NET-01](contracts/v0.1/anti-dpi.md) |
| AC-17 | Частично. Измерения библиотеки приведены в отчёте SEC. Полный граф и сценарии реального радио требуют проверки. | [SEC verification](https://github.com/timy4080-maker/spora-sec/blob/6060f4ab2d038173197f6da913b731e5693b4c55/docs/verification.md) |
| AC-18 | Полный сценарий независимых операторов и отсутствия центральных сервисов не подтверждён. | [Критерии](team/acceptance.md) |
| AC-19 | Частично. В Relay/Gateway проверены отдельные случаи старого snapshot. Полный rollback системы и SEC-02 остаются открытыми. | [Relay](https://github.com/timy4080-maker/spora-relay/blob/97d5b5c02ebc719f86d9d192aa42e1a25c913797/docs/acceptance.md), [Gateway](https://github.com/timy4080-maker/spora-gateway/blob/f5ab5faf956c428c2f8cc4bd8834c40363ebf9cf/docs/acceptance.md) |

Подробный оракул каждого AC находится в [матрице требований](team/acceptance.md). Ревьюеру следует отметить каждый подпункт как passed, failed, blocked или not-run с версией, окружением и доказательством.
