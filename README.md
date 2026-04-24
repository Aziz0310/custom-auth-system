# Custom Authentication & Authorization System

# Описание проекта

Данный проект реализует **собственную систему аутентификации и авторизации** без использования встроенных механизмов Django (Auth, Permissions).

Основная цель — продемонстрировать:

* понимание различий между **аутентификацией и авторизацией**
* реализацию **JWT-based аутентификации**
* проектирование **гибкой системы разграничения доступа (RBAC)**

---

# Архитектура

## Аутентификация (Authentication)

Реализована с использованием:

* **bcrypt** — для хэширования паролей
* **JWT (JSON Web Token)** — для идентификации пользователя

### Flow:

1. Пользователь отправляет email + password
2. Пароль проверяется через bcrypt
3. Генерируется JWT токен:

```json
{
  "user_id": 1
}
```

4. Клиент передаёт токен в каждом запросе:

```
Authorization: Bearer <token>
```

5. Middleware извлекает пользователя и устанавливает:

```
request.user
```
---

## Middleware

Кастомный middleware:

* извлекает JWT из header
* декодирует токен
* находит пользователя в БД
* записывает его в `request.user`

Если токен отсутствует или невалиден:

```
request.user = AnonymousUser
```

---

# Авторизация (Authorization)

Используется модель **RBAC (Role-Based Access Control)**

---

## Схема базы данных

### users

| поле          | описание                |
| ------------- | ----------------------- |
| id            | идентификатор           |
| email         | уникальный email        |
| password_hash | хэш пароля              |
| first_name    | имя                     |
| last_name     | фамилия                 |
| is_active     | активен ли пользователь |

---

### roles

| поле | описание                    |
| ---- | --------------------------- |
| id   | идентификатор               |
| name | роль (admin, user, manager) |

---

### business_elements

| поле | описание                        |
| ---- | ------------------------------- |
| id   | идентификатор                   |
| name | сущность (orders, users и т.д.) |

---

### user_roles

| поле    | описание     |
| ------- | ------------ |
| user_id | пользователь |
| role_id | роль         |

---

### access_rules

| поле                  | описание       |
| --------------------- | -------------- |
| role_id               | роль           |
| element_id            | сущность       |
| read_permission       | читать свои    |
| read_all_permission   | читать все     |
| create_permission     | создавать      |
| update_permission     | обновлять свои |
| update_all_permission | обновлять все  |
| delete_permission     | удалять свои   |
| delete_all_permission | удалять все    |

---

## Логика доступа

### Пример:

```python
if rule.read_all_permission:
    allow

if rule.read_permission and obj.owner_id == user.id:
    allow
```

---

# API

## Пользователь

| Метод  | Endpoint                | Описание        |
| ------ | ----------------------- | --------------- |
| POST   | `/api/users/register/`  | регистрация     |
| POST   | `/api/users/login/`     | логин           |
| DELETE | `/api/users/me/delete/` | мягкое удаление |

---

## Защищённые ресурсы

| Метод | Endpoint       | Описание                   |
| ----- | -------------- | -------------------------- |
| GET   | `/api/orders/` | пример защищённого ресурса |

---

## HTTP ответы

| Код | Описание                         |
| --- | -------------------------------- |
| 401 | пользователь не аутентифицирован |
| 403 | нет доступа                      |
| 200 | успех                            |

---

# Примеры запросов

## Login

```bash
curl -X POST http://127.0.0.1:8000/api/users/login/ \
-H "Content-Type: application/json" \
-d '{"email":"test@test.com", "password":"1234"}'
```

---

## Запрос с токеном

```bash
curl http://127.0.0.1:8000/api/orders/ \
-H "Authorization: Bearer <token>"
```

---

# Установка и запуск

```bash
git clone <repo>
cd auth_system

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt

python manage.py makemigrations
python manage.py migrate

python manage.py runserver
```

---

# Заполнение тестовых данных

```bash
python manage.py seed_roles
```

Создаёт:

* роль admin
* доступ ко всем ресурсам
* назначает первого пользователя администратором

---

# Особенности реализации

* не используется Django Auth
* кастомная JWT аутентификация
* собственный middleware
* гибкая RBAC система
* разграничение доступа (own vs all)
* soft delete пользователя
* management command для инициализации данных

---

# Возможные улучшения

* Refresh токены
* Кэширование permissions
* Логирование действий пользователей
* Декораторы (`@require_permission`)
* Swagger / OpenAPI документация

---

# Python developer

Разработано в рамках тестового задания backend-разработчика.
