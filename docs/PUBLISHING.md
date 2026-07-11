# Публикация на GitHub

## Вариант 1. GitHub CLI

1. Установите и авторизуйте `gh`:

```bash
gh auth login
gh auth status
```

2. Из корня репозитория выполните:

```bash
./scripts/publish-github.sh <owner>/agent-skills --public
```

Для приватного репозитория используйте `--private`.

Скрипт:

- проверит чистоту рабочей директории;
- проверит `make validate`;
- создаст GitHub-репозиторий;
- добавит `origin`;
- отправит ветку `main`.

## Вариант 2. Через интерфейс GitHub

1. Создайте пустой репозиторий без README, `.gitignore` и лицензии.
2. Выполните:

```bash
git remote add origin git@github.com:<owner>/agent-skills.git
git push -u origin main
```

## После публикации

Проверить установку коллекции:

```bash
npx skills add <owner>/agent-skills
```

При желании добавьте в корневой README счетчик установок:

```markdown
[![skills.sh](https://skills.sh/b/<owner>/agent-skills)](https://skills.sh/<owner>/agent-skills)
```

Перед открытой публикацией проверьте имя репозитория, владельца, лицензию и отсутствие внутренних данных.
