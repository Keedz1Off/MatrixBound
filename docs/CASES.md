# Case studies and recorded results

[Home](../README.md) · [Reading guide](READING-GUIDE.md) · [Machine-readable catalog](../PROJECTS.json)

The labels distinguish original findings, known-bug reproductions, synthetic integration failures and educational faults. Counts belong to the stated experiment, not to the method as a whole.

| Project | Work classification | Current CI |
| --- | --- | --- |
| [FastMCP / MCP Python SDK](https://github.com/Keedz1Off/fastmcp-auth-state-sse-case-study/blob/main/GUIDE.md) | Known-bug reproduction and proposed-fix verification | Saved-evidence checks |
| [Browser Use](https://github.com/Keedz1Off/browser-use-agent-security-case-study/blob/main/GUIDE.md) | Locally reproduced navigation-policy defect | Saved evidence + synthetic oracle checks |
| [Learn with GenAI](https://github.com/Keedz1Off/learn-with-genai-resource-lifecycle-case-study/blob/main/GUIDE.md) | Application lifecycle bug; local fix verified | Saved evidence + regression checksum |
| [LangGraph integration host](https://github.com/Keedz1Off/langgraph-pipeline-case-study/blob/main/GUIDE.md) | Three consistency failures in a synthetic application | Saved-evidence checks; local runtime lab also shipped |
| [FastAPI mutation benchmark](https://github.com/Keedz1Off/fastapi-appsec-mutation-benchmark/blob/main/GUIDE.md) | Five deliberately seeded educational faults | Saved benchmark consistency checks |
| [AI Agent Security Lab](https://github.com/Keedz1Off/ai-agent-security-lab/blob/main/GUIDE.md) | Educational policy implementation | Runtime of a synthetic policy model |
| [Voxel Bench SR-01](https://github.com/Keedz1Off/voxel-bench-sr01-case-study/blob/main/GUIDE.md) | Publicly acknowledged finding; fixed upstream | Recorded source/evidence references |

## FastMCP / MCP Python SDK

**Воспроизведение известного бага и проверка предложенного фикса.** Сервер отклонил запрос отозванного credential, а ожидающий клиент не получил ошибку к границе наблюдения в две секунды.

Обход авторизации не показан. Это не доказательство бесконечного ожидания, общего DoS или исправления в выпущенной версии.

**Что запускает CI:** Проверяет сохранённый отказ сервера и сравнение выбранных SDK revisions; не запускает FastMCP заново.

[Читать кейс](https://github.com/Keedz1Off/fastmcp-auth-state-sse-case-study/blob/main/GUIDE.md) · [Короткие строки](https://github.com/Keedz1Off/fastmcp-auth-state-sse-case-study/blob/main/MATRICES.md) · [Доказательства](https://github.com/Keedz1Off/fastmcp-auth-state-sse-case-study/blob/main/evidence/pr3278-verification.json)

## Browser Use

**Локально воспроизведённый дефект политики навигации.** Инструмент сообщил об отказе навигации, но принадлежащий исследователю принимающий сервер зарегистрировал GET.

Прямой локальный вызов инструмента. Цепочка вредоносная страница → реальная модель → защищённый ресурс и эксплуатируемый SSRF не установлены.

**Что запускает CI:** Проверяет сохранённые записи и trace oracle на синтетических входах; браузерный эксперимент заново не запускает.

[Читать кейс](https://github.com/Keedz1Off/browser-use-agent-security-case-study/blob/main/GUIDE.md) · [Короткие строки](https://github.com/Keedz1Off/browser-use-agent-security-case-study/blob/main/MATRICES.md) · [Доказательства](https://github.com/Keedz1Off/browser-use-agent-security-case-study/blob/main/evidence/failures.json)

## Learn with GenAI

**Ошибка жизненного цикла приложения; локальный фикс проверен.** Обычные chat-запросы завершались, но их SQLite-соединения и worker threads оставались открытыми. С теми же девятью тестами локальный фикс дал 9 passes вместо 1.

Это дефект приложения на LangGraph, а не установленная уязвимость самой библиотеки. Истощение сервиса и upstream merge не подтверждены этим пакетом.

**Что запускает CI:** Проверяет сохранённые результаты cleanup и checksum исходного regression-файла. Исходной runtime-suite нужен pinned backend.

[Читать кейс](https://github.com/Keedz1Off/learn-with-genai-resource-lifecycle-case-study/blob/main/GUIDE.md) · [Короткие строки](https://github.com/Keedz1Off/learn-with-genai-resource-lifecycle-case-study/blob/main/MATRICES.md) · [Доказательства](https://github.com/Keedz1Off/learn-with-genai-resource-lifecycle-case-study/blob/main/evidence/observations.json)

## LangGraph integration host

**Три нарушения согласованности в синтетическом приложении.** B18: ledger approved, checkpoint pending. B20: две попытки выполнения при одной сохранённой записи. B21: итог denied, но запись выполнения осталась.

Исторический локальный run: 70 passes / 3 failures из 73 cases. Это гарантии конкретного host-приложения; не три доказанные уязвимости LangGraph.

**Что запускает CI:** Hosted CI сверяет сохранённые результаты. В lab/ отдельно есть локальные runtime suites; их окружение описано в lab/README.md.

[Читать кейс](https://github.com/Keedz1Off/langgraph-pipeline-case-study/blob/main/GUIDE.md) · [Короткие строки](https://github.com/Keedz1Off/langgraph-pipeline-case-study/blob/main/MATRICES.md) · [Доказательства](https://github.com/Keedz1Off/langgraph-pipeline-case-study/blob/main/CASE-STUDY.md)

## FastAPI mutation benchmark

**Пять намеренно внесённых учебных ошибок.** Отключена проверка JWT-подписи, убрана проверка владельца, ослаблена ролевая проверка, разрешено менять административное поле профиля и раскрыт password hash. Статический аудитор определил 5 из 5 причин.

Это искусственный snapshot, а не пять новых upstream-уязвимостей. Exploit-level HTTP validation не завершена; обычные HTTP controls не заменяют её.

**Что запускает CI:** Сверяет сохранённые finding mappings, результаты сравнения и обычные HTTP controls.

[Читать кейс](https://github.com/Keedz1Off/fastapi-appsec-mutation-benchmark/blob/main/GUIDE.md) · [Короткие строки](https://github.com/Keedz1Off/fastapi-appsec-mutation-benchmark/blob/main/MATRICES.md) · [Доказательства](https://github.com/Keedz1Off/fastapi-appsec-mutation-benchmark/blob/main/evidence/comparison.json)

## AI Agent Security Lab

**Учебная реализация правил агента.** Исполняемые проверки разрешённых инструментов, доступа к документам, лимита попыток и HTML-кодирования. Это учебные контроли, а не заявление о новых уязвимостях.

Десять unit-тестов и 2 000 seeded proposals не являются benchmark устойчивости реальной модели ко всем prompt injection / jailbreak. Карточки десяти рисков не означают десять полностью протестированных классов.

**Что запускает CI:** Запускает lab.py через десять unit-тестов, включая 2 000 синтетических предложений с фиксированным seed.

[Читать кейс](https://github.com/Keedz1Off/ai-agent-security-lab/blob/main/GUIDE.md) · [Короткие строки](https://github.com/Keedz1Off/ai-agent-security-lab/blob/main/MATRICES.md) · [Доказательства](https://github.com/Keedz1Off/ai-agent-security-lab/blob/main/tests/test_lab.py)

## Voxel Bench SR-01

**Публично отмеченная находка; исправлена upstream.** Знание ID ещё не заявленного рецепта позволяло первым зарегистрировать чужое авторство. Подпись кошелька сама по себе не доказывала происхождение рецепта.

Вклад относится к Web3. Будущие royalty credits могли получить неверного автора; production loss и актуальный deployment в этом кейсе не подтверждались.

**Что запускает CI:** Проверяет ссылки матриц и сохранённый source index. Исторический Solidity run на 64 passes заново не исполняется.

[Читать кейс](https://github.com/Keedz1Off/voxel-bench-sr01-case-study/blob/main/GUIDE.md) · [Короткие строки](https://github.com/Keedz1Off/voxel-bench-sr01-case-study/blob/main/MATRICES.md) · [Доказательства](https://github.com/Keedz1Off/voxel-bench-sr01-case-study/blob/main/evidence/source-index.json)

## Reference, infrastructure and practice

The [FastAPI reference](REFERENCE-IMPLEMENTATION.md) is a private synthetic implementation with a public explanation. The [infrastructure plan](INFRASTRUCTURE.md) is separate. [Programming Practice](https://github.com/Keedz1Off/programming-practice) contains a new exercise scaffold, not completed security findings.

No result here assigns the author another researcher's findings. See [credits](../CREDITS.md).
