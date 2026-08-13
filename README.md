# Agent Skills

Репозиторий переиспользуемых скиллов для агентской разработки. Каждый скилл хранится в отдельном каталоге `skills/<name>/` и содержит обязательный `SKILL.md`, а также при необходимости инструкции, шаблоны, справочные материалы, проверочные сценарии и скрипты.

Структура совместима с форматом Agent Skills, который используют Codex и OpenCode. Репозиторий рассчитан на постепенное пополнение: новый скилл добавляется отдельным каталогом, проходит общую проверку и автоматически попадает в каталог.

## Скиллы

| Скилл | Назначение | Язык |
|---|---|---|
| [`design-unknowns`](skills/design-unknowns/) | Исследует задачу и проект до реализации, находит неизвестные, способные изменить архитектуру, и выдает проектный шлюз `READY`, `CONDITIONAL` или `BLOCKED` | Русский |
| [`codex-subagent-router`](skills/codex-subagent-router/) | Маршрутизирует субагентов Codex, фиксирует модели GPT-5.6 (`luna`, `terra`, `sol`) и контролирует потолок родительской модели | Английский |

Машиночитаемый список находится в [`catalog.json`](catalog.json).

## Структура репозитория

```text
agent-skills/
├── skills/                  # Все публикуемые скиллы
│   ├── design-unknowns/
│   └── codex-subagent-router/
│       ├── SKILL.md         # Обязательные инструкции и метаданные
│       ├── README.md        # Зачем и когда применять скилл
│       ├── USAGE.md         # Подробная инструкция по запуску
│       ├── assets/          # Шаблоны и выходные артефакты
│       ├── references/      # Методика и справочные материалы
│       ├── evals/           # Проверочные сценарии
│       └── scripts/         # Локальные проверки скилла
├── scripts/                 # Управление всем репозиторием
├── docs/                    # Правила добавления и публикации
├── .github/workflows/       # Проверка pull request и push
├── AGENTS.md                # Правила работы агентов с репозиторием
├── catalog.json             # Каталог скиллов
└── Makefile                 # Основные команды разработчика
```

## Установка

### Через репозиторий после публикации на GitHub

Замените `<owner>` на имя пользователя или организации:

```bash
npx skills add <owner>/agent-skills
```

CLI обнаружит скиллы в репозитории и предложит установить их для поддерживаемых агентов.

### Из локальной копии

Установить один скилл в текущий проект в общий для Codex и OpenCode каталог `.agents/skills`:

```bash
./scripts/install.sh design-unknowns
```

Установить все скиллы:

```bash
./scripts/install.sh --all
```

Установить глобально для текущего пользователя:

```bash
./scripts/install.sh design-unknowns --global
```

Установить именно в каталог OpenCode:

```bash
./scripts/install.sh design-unknowns --target opencode
```

Справка по параметрам:

```bash
./scripts/install.sh --help
```

## Использование `design-unknowns`

После установки передавайте только контекст задачи. Обязательный порядок исследования, реестр `P0/P1/P2`, запрет преждевременной реализации и проектный шлюз уже находятся внутри скилла.

Codex:

```text
$design-unknowns Проверь спецификацию docs/specs/session-routing.md.
Связанный код: internal/router/, api/, deploy/.
Отчет сохрани в changes/session-routing/design-unknowns.md.
```

OpenCode:

```text
Используй skill design-unknowns для проверки спецификации
`docs/specs/session-routing.md`.
Связанный код: `internal/router/`, `api/`, `deploy/`.
Отчет сохрани в `changes/session-routing/design-unknowns.md`.
```

Подробное назначение и примеры находятся в [`skills/design-unknowns/README.md`](skills/design-unknowns/README.md), инструкция по режимам — в [`skills/design-unknowns/USAGE.md`](skills/design-unknowns/USAGE.md).

## Проверка репозитория

```bash
make validate
```

Проверка подтверждает, что:

- каждый каталог скилла содержит `SKILL.md`;
- `name` соответствует имени каталога;
- `name` и `description` удовлетворяют правилам формата;
- имена скиллов не повторяются;
- локальные ссылки внутри Markdown ведут на существующие файлы;
- специализированные валидаторы скиллов проходят;
- `catalog.json` соответствует содержимому `skills/`.

Показать каталог:

```bash
make list
```

Обновить `catalog.json` после добавления скилла:

```bash
make catalog
```

## Добавление нового скилла

Создать заготовку:

```bash
python3 scripts/new-skill.py my-skill \
  --description "Кратко опишите, когда агент должен выбрать этот скилл"
```

Затем заполните `skills/my-skill/SKILL.md`, добавьте необходимые материалы и выполните:

```bash
make catalog
make validate
```

Подробные правила: [`docs/ADDING_A_SKILL.md`](docs/ADDING_A_SKILL.md).

## Публикация на GitHub

Репозиторий уже инициализирован и содержит первый коммит. После распаковки можно создать удаленный репозиторий вручную либо выполнить:

```bash
./scripts/publish-github.sh <owner>/agent-skills --public
```

Скрипт использует GitHub CLI `gh`, проверяет авторизацию, создает репозиторий и отправляет ветку `main`. Пошаговая инструкция: [`docs/PUBLISHING.md`](docs/PUBLISHING.md).

## Лицензия

Код и материалы распространяются по лицензии MIT. При необходимости замените [`LICENSE`](LICENSE) до публикации.
