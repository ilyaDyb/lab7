# Лабораторная работа №7 — автоматизация сборки и тестирования

Проект основан на Python backend из лабораторной работы №6. В репозитории настроены три GitHub Actions workflow:

- `Regression test` — запускает `backend/tests/test_user.py` при открытии или обновлении Pull Request в `main`.
- `Full tests` — запускает все тесты из `backend/tests/` при push в `main`.
- `Build and Delivery` — после успешного `Full tests` собирает Docker-образ и публикует `wicki7/my-app:latest` (имя пользователя берётся из GitHub Variables).

## Структура

```text
.github/workflows/
  regression.yml
  tests.yml
  build-and-delivery.yml
backend/
  src/user_backend/       # FastAPI-приложение и SQLAlchemy-модели
  tests/test_user.py      # регрессионные тесты API пользователей
  Dockerfile
  pyproject.toml
  .env.example
```

## Локальный запуск тестов

Нужны Python 3.12+ и PostgreSQL. Создайте базу `user_backend`, настройте переменные окружения по примеру `backend/.env.example`, затем выполните:

```bash
cd backend
python -m pip install -e '.[test]'
python -m pytest tests/ -v
```

## Настройка GitHub Actions

В репозитории `ilyaDyb/lab7` откройте **Settings → Secrets and variables → Actions**:

- в **Variables** создайте `DOCKERHUB_USERNAME` со значением `wicki7`;
- в **Secrets** создайте `DOCKERHUB_TOKEN` со значением Access Token из Docker Hub.

Не используйте пароль Docker Hub вместо Access Token и не добавляйте токен в файлы проекта.

## Проверка PR

1. Создайте ветку `dev`.
2. Внесите временное изменение, нарушающее одно из проверяемых условий, отправьте ветку и откройте PR в `main`. Ожидается красный статус `Regression test`.
3. Закройте PR, отмените временное изменение, отправьте исправленный коммит и откройте PR повторно. Ожидается успешный `Regression test`.
4. В Settings → Branches / Rules включите обязательную проверку статуса и выберите проверку `Regression test`.

`Full tests` и публикация Docker-образа запускаются после push в `main`. Публикация выполняется только при успешном завершении `Full tests`.
Empty
