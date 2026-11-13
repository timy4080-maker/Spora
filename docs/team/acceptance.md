# Приёмка Spora L0

Все проверки ниже — требования к будущей реализации. В момент подготовки документации проверены только структуры контрактов, ссылки и golden vectors; сервисы, реальное радио и DPI не тестировались.

## Стенд и отчёт

Логические участники: Client A, Client B, два Relay, Gateway A/B, два Companion и при multihop отдельный Repeater. Один операторский процесс с двумя портами не доказывает независимость инфраструктуры. Начальные маршруты и ключи выдаются до отключения IP; обратный маршрут обязателен.

Для каждого AC фиксировать component revision, contract version, config без secrets, seed, clock offsets, точку crash, наблюдаемые durable records, network trace без plaintext и итог. Состояние интерфейса само по себе не доказательство хранения. Для kill/process/power loss/disk destruction отдельно указать, что именно имитировалось.

## Матрица проверок

| ID | Действия и инъекция | Проверяемый результат | I / владельцы |
|---|---|---|---|
| AC-01 | Повторить send request и PUT 100 раз; затем тем же ID послать отличающиеся поля | Один logical message/seq/record; исходный accepted/expiry; отличия дают конфликт | I-03/04; CLIENT, RELAY |
| AC-02 | Убить Relay до commit, после commit до ACK и после ACK | До commit нет stored; после commit повтор находит ту же запись; ACKed запись восстанавливается в заявленной модели диска | I-02/06; RELAY, QA |
| AC-03 | Заполнить quota; приблизить expiry; повторить после expiry; откатить часы | Старые обязательства не вытеснены; новые явным отказом; повтор не продлевает срок; readiness останавливает опасный приём при clock rollback | I-07/11/12; RELAY, OPS |
| AC-04 | Создать seq 1..5, consume 2, expire 3; page limit=2, concurrent append 6 | Курсор проходит постоянные дырки, не пропускает live entries снимка; GET ничего не удаляет; после restart high watermark не уменьшился | I-08; RELAY, DELIVERY |
| AC-05 | Crash Client до/после commit inbox+cursor, затем до/после apply+receipt | Нет потери между fetch и consume; UI apply один раз; receipt повторяется из outbox | I-05/06/08; CLIENT |
| AC-06 | Write token пробует read/consume/admin; Read пробует write; чужой provisioning principal пробует replay create | Запрет до раскрытия данных; другой device queue не затрагивается; tokens не попадают в errors/logs | I-09; RELAY, SEC |
| AC-07 | Concurrent encrypt/CAS failure; decrypt failure; валидный ciphertext с некорректной operation; crash state store; provider отсутствует | В сеть выходит только committed ciphertext; session delta и rejection согласованы; нет nonce/state reuse, plaintext fallback и ложного receipt | I-05/10; SEC, CLIENT |
| AC-08 | Два target devices в synthetic model; ACK телефона; ACK собственного sync-device; receipt чужого контакта/разговора; совпадение message_id у разных контактов; поздний E2EE receipt | Ноутбук не теряет копию; dedup и receipt изолированы по контакту/разговору; sync ACK не становится delivered собеседнику; late receipt не возобновляет отправку | I-01/09/14; CLIENT, DELIVERY |
| AC-09 | IP и radio одновременно приносят один peer transfer; crash Gateway до/после spool commit и Relay PUT | Один spool/forward effect; stable relay delivery_id; разные поля дают конфликт | I-02/03/04; GATEWAY |
| AC-10 | Отправить golden frames; изменить authenticated header/tag; valid-AEAD frame с неверными index/count/size | Межъязыковое совпадение байтов; malformed input не вызывает allocation storm, ложный прогресс или применение | I-10/13; RADIO, SEC |
| AC-11 | Radio local OK без peer; partial PROGRESS; затем STORED B без доступного Relay; потеря обратного client receipt | Уровни ACK различаются; A хранит копию; B повторяет forward; UI не выдаёт delivered до E2EE receipt | I-01/02/07; RADIO, GATEWAY, CLIENT |
| AC-12 | Потеря/перестановка frames; reboot после reservation counters; повтор counter; старый snapshot keys | Счётчики не повторяются; replay не применяется; восстановление требует нового commissioning; новые повторы имеют новые counters | I-12; RADIO, SEC |
| AC-13 | Более 4 partial transfers от peer; слишком большой bundle; fake route; попытка peer→peer; истощение airtime | Явный bounded reject/drop; память/диск ограничены; нет IP↔radio циклов и бесконечного ACK/retry | I-11/13; RADIO, GATEWAY |
| AC-14 | IP падает посреди send и возвращается посреди radio transfer; политика запрещает direct или RF | Один logical apply; retries прекращаются по уровню подтверждения; нет запрещённого пути и скрытого изменения криптографии | I-03/10; DELIVERY, GATEWAY |
| AC-15 | Реальные две платы; затем третий repeater; отключить WAN обоих или оставить WAN только у B; проверка обратной связи | E2EE text и receipt проходят разрешённый путь; измерены объём/airtime/задержки; несовместимая firmware явно диагностируется | I-01; RADIO, OPS |
| AC-16 | Helper apply/expiry/crash/rollback; неподходящий профиль; unknown endpoint; request с shell/Lua/path; TLS failure | Изменён только разрешённый трафик; нет произвольного исполнения/отключения TLS; откат воспроизводим; failures не объявлены успешным обходом | I-10/13; NET, OPS |
| AC-17 | Реальные handshake, normal send, PQ update, second-device setup через provider; малый radio budget | Посчитаны все bytes/dependencies; слишком большой обмен ждёт допустимый канал; downgrade/пропуск обязательного crypto шага отсутствует | I-10; SEC, RADIO |
| AC-18 | Выключить сайт Spora, default directory, push и организации принадлежащие узлы; оставить выбранные независимые endpoints | Уже связанные foreground clients работают с заранее известными маршрутами; ручная конфигурация не требует центрального разрешения | I-10; DELIVERY, OPS |
| AC-19 | Восстановить Relay/Gateway из старого snapshot после ACK; сравнить с crash-recovery актуального журнала | Утрата ACKed данных обозначена broken, не скрыта новым пустым состоянием; старые ключи/курсор не клонируются | I-02/07/12; RELAY, GATEWAY, OPS |

## Точные частные оракулы

Для AC-04: если seq 1,4,5 live и снимок high=5, первая страница limit=2 возвращает 1,4, next_after=4, has_more=true. Вторая возвращает 5, next_after=5, has_more=false. Запись 6, добавленная после первого снимка, обязана появиться при последующем чтении. Истечение всех записей не сбрасывает high watermark в 0.

Для AC-11: TX command success не создаёт ни relay_stored, ни device_applied. STORED B создаёт только peer_reported_stored. Даже если B успешно переслал Relay, gateway не может создать E2EE receipt. Received receipt связывается с исходным message_id и authenticated target device.

Для AC-12: crash после резерва counters 1..1024 означает, что следующий процесс начинает не раньше 1025, даже если отправил только counter 1. Новый counter для retry не меняет delivery_id, bundle или срок. Программный reset counter без нового key является провалом.

Для AC-15 нужны измерения, а не обязательное универсальное число километров/сообщений в минуту. Составить таблицу из модели платы, firmware, RF profile, hops, envelope bytes, fragments, TX airtime, end-to-end latency, retries и failures. Отсутствие hardware означает, что AC-15 ещё не выполнен.

## Выход из этапов

1. Contract-ready: схемы/фикстуры согласованы; каждый C-ID имеет owner и consumer.
2. IP-ready: AC-01–09, AC-18/19 пройдены на synthetic provider; это не утверждение E2EE-ready.
3. Crypto-ready: SEC-01 выбран и AC-07/17 пройдены с реальным provider; есть security review.
4. Radio-ready: AC-10–15 пройдены на железе с реальным E2EE, включая требуемый control traffic.
5. Pilot-ready: gates из [C-08](../contracts/v0.1/ops-and-security.md), SEC-02 и эксплуатация нескольких операторов.

Пройти schema validator и назвать все AC успешными нельзя. Каждый отчёт явно различает verified, failed, blocked и not-run.
