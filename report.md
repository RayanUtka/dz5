Я нарешал на **8**

## 4. Готовый инструмент на localhost

- `initialize`: моя команда и ответ

  ```bash
  curl -i http://127.0.0.1:8000/mcp \
    -H 'Content-Type: application/json' \
    -H 'Accept: application/json, text/event-stream' \
    --data '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"hw5-curl","version":"1.0"}}}'
  ```

  Ответ: `HTTP 200 OK`.

  ```json
  {"jsonrpc":"2.0","id":1,"result":{"capabilities":{"prompts":{"listChanged":false},"resources":{"listChanged":false,"subscribe":false},"tools":{"listChanged":false}},"protocolVersion":"2025-11-25","serverInfo":{"name":"Клубное расписание","version":"0.1.0"}}}
  ```

- `notifications/initialized`: моя команда и HTTP-статус

  ```bash
  curl -i http://127.0.0.1:8000/mcp \
    -H 'Content-Type: application/json' \
    -H 'Accept: application/json, text/event-stream' \
    -H 'MCP-Protocol-Version: 2025-11-25' \
    --data '{"jsonrpc":"2.0","method":"notifications/initialized"}'
  ```

  Ответ: `HTTP 202 Accepted`, тело пустое (`content-length: 0`).

- `tools/list`: моя команда и ответ

  ```bash
  curl -sS http://127.0.0.1:8000/mcp \
    -H 'Content-Type: application/json' \
    -H 'Accept: application/json, text/event-stream' \
    -H 'MCP-Protocol-Version: 2025-11-25' \
    --data '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'
  ```

  Ответ содержит инструменты `ping` и `lookup_club_room`:

  ```json
  {"jsonrpc":"2.0","id":2,"result":{"tools":[{"description":"Проверить связь с сервером","inputSchema":{"properties":{},"type":"object","title":"pingArguments"},"name":"ping","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"pingOutput"}},{"description":"Найти аудиторию клуба по точному идентификатору","inputSchema":{"properties":{"club_id":{"title":"Club Id","type":"string"}},"required":["club_id"],"type":"object","title":"lookup_club_roomArguments"},"name":"lookup_club_room","outputSchema":{"properties":{"result":{"title":"Result","type":"string"}},"required":["result"],"type":"object","title":"lookup_club_roomOutput"}}]}}
  ```

- `tools/call`: моя команда и ответ

  ```bash
  curl -sS http://127.0.0.1:8000/mcp \
    -H 'Content-Type: application/json' \
    -H 'Accept: application/json, text/event-stream' \
    -H 'MCP-Protocol-Version: 2025-11-25' \
    --data '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"ping","arguments":{}}}'
  ```

  Ответ: `pong`, `isError: false`.

  ```json
  {"jsonrpc":"2.0","id":3,"result":{"content":[{"text":"pong","type":"text"}],"isError":false,"structuredContent":{"result":"pong"}}}
  ```

- На что я посмотрел в `inputSchema`, чтобы выбрать аргументы: у `ping` пустой объект `properties`, поэтому передал пустой объект `arguments`. У поиска схема требует `club_id` типа `string`, его передаю в `arguments` при вызове поиска.

## 6. Поиск аудитории на localhost

- Вывод тестов:

  ```text
  python3 -m unittest discover -s tests -v
  Ran 3 tests — OK
  ```

  Примечание: в этой рабочей папке выполнены три добавленных мной теста (`ping`, найденный клуб, неизвестный идентификатор); это не исходный набор тестов курса.

- Список инструментов после регистрации поиска:

  ```text
  ping
  lookup_club_room(club_id: string)
  ```

- Мои вызовы для `orbit` и `ORBIT` и оба результата:

  ```bash
  curl -sS http://127.0.0.1:8000/mcp -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' -H 'MCP-Protocol-Version: 2025-11-25' --data '{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"orbit"}}}'
  ```

  `orbit` → `Б-204`, `isError: false`.

  ```json
  {"jsonrpc":"2.0","id":4,"result":{"content":[{"text":"Б-204","type":"text"}],"isError":false,"structuredContent":{"result":"Б-204"}}}
  ```

  ```bash
  curl -sS http://127.0.0.1:8000/mcp -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' -H 'MCP-Protocol-Version: 2025-11-25' --data '{"jsonrpc":"2.0","id":5,"method":"tools/call","params":{"name":"lookup_club_room","arguments":{"club_id":"ORBIT"}}}'
  ```

  `ORBIT` → `Клуб не найден`, `isError: false`.

  ```json
  {"jsonrpc":"2.0","id":5,"result":{"content":[{"text":"Клуб не найден","type":"text"}],"isError":false,"structuredContent":{"result":"Клуб не найден"}}}
  ```

## 8. Контейнер на ВМ

- Мои команды сборки и запуска:

  ```bash
  cd starter
  docker build -t club-room-mcp:hw5 .
  docker run -d --name club-room-mcp -p 127.0.0.1:8000:8000 club-room-mcp:hw5
  docker ps --filter name=club-room-mcp
  ```

  Использован локальный ноутбук, который разрешён условием вместо учебной ВМ. Dockerfile: `starter/Dockerfile`. Порт привязан только к `127.0.0.1`.

- Вывод одного сеанса на ВМ: `docker ps`, список инструментов и вызов поиска с результатом:

  ```text
  CONTAINER ID   IMAGE               STATUS       PORTS                      NAMES
  fac785e4b567   club-room-mcp:hw5   Up           127.0.0.1:8000->8000/tcp   club-room-mcp
  ```

  `tools/list`: `ping`, `lookup_club_room(club_id: string)`.

  Вызов `lookup_club_room` с `club_id: orbit` вернул `Б-204`, `isError: false`.
