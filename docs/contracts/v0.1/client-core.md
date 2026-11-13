# C-01 / C-02: Client Core, Crypto Provider и Delivery

Владельцы: CLIENT-01, SEC-01, DELIVERY-01. Это локальные интерфейсы с типизированными значениями, не публичный HTTP для управления ключами. UI не получает raw secret keys. Каждый запрос и событие привязан к локальному профилю.

## C-01: UI ↔ Core

| Метод | Вход | Выход / смысл |
|---|---|---|
| `send_text` | `request_id:Id`, `conversation_id:Id`, `text:string`, `expires_at_ms:Time` | `message_id:Id`, `local_state=queued`; только после durable commit |
| `cancel_send` | `message_id:Id` | Прекратить новые попытки; уже переданные копии не отзываются |
| `get_message` | `message_id:Id` | Текст, локальное состояние и отдельно факты доставки по адресатам |
| `subscribe` | `after_local_event_seq:U64String` | Долговременный журнал локальных событий для переподключения UI |
| `import_contact` | Проверенное SEC-01 приглашение | Contact handle либо ошибка; неподдерживаемая версия не интерпретируется эвристически |

`request_id` дедуплицируется в пределах профиля до expiry+24h. Повтор неизменного запроса возвращает исходный message_id; другие поля с тем же ID — конфликт. До установления crypto session возможен отдельный видимый draft/pending-key; `send_text` не выдаёт queued без сохранённого задания. В L0 лимит текста 4096 UTF-8 bytes; radio eligibility определяется размером готового конверта, не длиной текста. Пустой текст запрещён.

События UI: `message_queued`, `path_fact_changed`, `message_received`, `recipient_delivered`, `recipient_read`, `send_expired`, `send_cancelled`, `security_attention_required`. Каждое содержит local_event_seq и message_id, без секретов. UI notification после commit; повтор события UI не должен вызывать повтор send.

## Модель логической операции

Внутренний ApplicationOperation v1 кодируется deterministic CBOR по core deterministic encoding RFC 8949: map с целыми ключами, без float, tags, duplicate keys, indefinite lengths. Это содержимое **внутри E2EE**, не новый криптографический wire format библиотеки. [RFC 8949](https://www.rfc-editor.org/rfc/rfc8949.html#section-4.2).

| CBOR key | Поле | Тип |
|---:|---|---|
| 0 | version | uint, строго 1 |
| 1 | kind | uint: 1=text, 2=delivery_receipt |
| 2 | message_id | bytes(16), случайный ID операции |
| 3 | conversation_id | bytes(16), известен только участникам |
| 4 | sender_device_alias | bytes(16), контактный псевдоним устройства, привязан к authenticated session |
| 5 | device_generation | bytes(16) |
| 6 | sender_seq | uint64, в пределах conversation/device_generation |
| 7 | deliver_before_ms | uint64 в пределах Time |
| 8 | content | text либо receipt map ниже |

Receipt map: key 0=`original_message_id:bytes(16)`; 1=`receipt_kind:uint` (1=durably applied, 2=read). Устройство-автор берётся из проверенного session binding и sender_device_alias, а не из неподтверждённого текста. Receipt не вызывает следующий receipt. Его собственный срок задаётся при создании; он может сообщать о доставке операции, срок отправки которой уже закончился.

Запоздалый text после deliver_before_ms не применяется как новое сообщение. Проверка зависит от корректности часов клиента; допуск 30 секунд. Dedup records для message_id хранятся минимум до deliver_before_ms+24h. Записи истории могут жить дольше. Повтор одинакового message_id с другим аутентифицированным содержимым — security conflict, не last-write-wins.

Область входящего logical dedup — `(local_profile, authenticated_contact, conversation_id, message_id)`. Устройства одного контакта не могут заменить уже принятую операцию другим содержимым; чужой контакт не может зарезервировать её ID. Conversation и device binding проверяются до обращения к этому пространству имён. Receipt применяется только к исходящему сообщению в том же разговоре и к устройству из сохранённого recipient snapshot; неизвестная ссылка не создаёт delivered.

Первый UI не обещает одинаковый глобальный порядок на всех устройствах. Sender seq служит порядку/обнаружению пропусков в одном потоке; отсутствие предыдущего сообщения не блокирует хранение следующих. Время не определяет права и победителя конфликта.

## C-02a: Crypto Provider

```text
prepare_encrypt(session_snapshot, authenticated_context, operation_bytes)
  -> {ciphertext, proposed_state_delta, required_previous_operations}

prepare_decrypt(session_snapshot, authenticated_context, ciphertext)
  -> {operation_bytes, authenticated_peer_device, proposed_state_delta}
     | NEED_KEY_MATERIAL | INVALID_CIPHERTEXT | UNSUPPORTED_SUITE

wrap_for_route(route_crypto_context, ciphertext)
  -> {route_envelope, proposed_route_state_delta}

unwrap_from_route(route_crypto_context, route_envelope)
  -> ciphertext | INVALID_CIPHERTEXT

describe()
  -> {provider_id, pinned_version, supported_suites, overhead_bounds}
```

Prepare не отправляет данные в сеть, не меняет живое состояние и не пишет секреты в логи. Commit выполняет Core через транзакционный adapter/CAS revision. Если выбранная библиотека требует собственные callbacks хранения, SEC-01 обязан доказать их совместимость с одной транзакцией Core; отдельная неатомарная БД библиотеки не считается решением.

В `authenticated_context` входят peer binding, назначение операции, версия и запрет downgrade. Точные cryptographic suite IDs, библиотека и session initiation — результат SEC-01. Он также определяет связывание идентичности/приглашения, prekey ownership, device list и overhead, а не оставляет эти решения серверу Relay.

Обёртки разных relay routes не должны раскрывать один общий внешний ID или байтово одинаковый ciphertext. Выбор механизма — SEC-01; транспортные команды не изобретают свою криптографию. Route envelope после подготовки сохраняется; повтор одного delivery_id использует те же байты.

## C-02b: атомарная отправка и доставка

В одной транзакции: allocate logical message_id/sender_seq → проверить session revision → подготовить новые session/route states → сохранить operation, recipient snapshot, конверты для каждого destination device/route и outbox jobs → commit. Только сохранённые конверты доступны сетевому worker. Конкурирующий prepare с проигравшим CAS уничтожается и никогда не отправляется.

Recipient snapshot фиксирует целевые устройства и отдельно собственные устройства отправителя. Receipt своего sync-device не означает доставку собеседнику. Новый device не включается задним числом в исходный snapshot: история переносится отдельной операцией.

Delivery получает задания с `message_id` только локально, destination device, immutable delivery_id/envelope/expiry, разрешёнными маршрутами и политикой. Отдельные попытки имеют состояния pending/in_flight/backoff/stopped; факты хранятся независимо:

- relay_stored: непосредственный receipt Relay;
- gateway_stored / peer_reported_stored: соответствующий уровень инфраструктуры;
- device_applied / read: проверенный E2EE receipt.

Два relay_stored считаются резервированием только для одного и того же destination device и действительно независимых операторов. Не суммировать две записи в одной failure domain. Радиопуть не обязан давать две копии; UI показывает фактический уровень, не блокируя доставку.

## Приём

1. Атомарно сохранить полученные route envelopes и source cursor в durable inbox.
2. Разрешить transport consume только для сохранённых записей.
3. Unwrap/decrypt через staged provider; проверить binding, тип, expiry и logical dedup.
4. Атомарно сохранить session delta, валидную operation, её проекцию, dedup и outbox E2EE receipt; затем уведомить UI.

Если ciphertext ранее успешно обработан, кэш его digest/результата позволяет повторить receipt без повторного использования уже удалённых ratchet keys. Непроверенный digest не должен резервировать message_id. `NEED_KEY_MATERIAL` сохраняет bounded pending inbox; INVALID_CIPHERTEXT сохраняет bounded rejection, не показывает сообщение и не выпускает E2EE delivery receipt.

Успешная криптографическая проверка и корректная ApplicationOperation — разные проверки. Если provider аутентифицировал ciphertext, но операция просрочена, имеет неизвестный тип или не проходит прикладную валидацию, Core фиксирует предложенный session delta вместе с bounded rejection по digest; operation не применяется, logical message_id не резервируется, receipt не выпускается. При CAS conflict обработка повторяется от актуального snapshot. Если сама криптографическая проверка неуспешна, session delta не фиксируется. SEC-01 обязан проверить это поведение на выбранной библиотеке, включая сохранение необходимых skipped keys.

При новом route update старые и новые маршруты перекрываются до подтверждения/срока. Не обнаруженный ещё отзыв не считается известным. Автоматическое восстановление активного ratchet из старого backup запрещено до отдельной процедуры SEC-02.

Готовность: [AC-01, AC-05, AC-07, AC-08, AC-17](../../team/acceptance.md). Начинать UI/DB/delivery можно с test provider; реальную переписку и публичный пилот — только после SEC-01.
