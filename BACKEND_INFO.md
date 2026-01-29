# Risk Monitor Backend API

Полнофункциональный backend API для мобильного приложения Risk Monitor (управление рисками в лаунж-барах и кальянных).

## 📍 Расположение

Backend расположен в директории `/backend` корня проекта.

## 🎯 Статус проекта

✅ **ГОТОВО К ИСПОЛЬЗОВАНИЮ**

Backend полностью разработан и готов к интеграции с Flutter приложением.

## 📦 Что включено

### Основные компоненты:

1. **API Endpoints** - Все необходимые эндпоинты для мобильного приложения
2. **База данных** - MongoDB с Beanie ORM
3. **Аутентификация** - JWT-based authentication с refresh tokens
4. **Модели данных** - User, Establishment, Risk, Alert, Action, Subscription, Payment
5. **Бизнес-логика** - Сервисы для email, payment, notifications, risk analysis
6. **Документация** - Swagger/OpenAPI автодокументация
7. **Тесты** - Unit и integration тесты
8. **Docker** - Готовые конфигурации для development и production
9. **CI/CD** - GitHub Actions workflow

### Реализованные функции:

- ✅ Регистрация и авторизация пользователей
- ✅ Управление профилем
- ✅ CRUD заведений (establishments)
- ✅ Каталог рисков
- ✅ Создание и управление алертами
- ✅ Трекинг действий (actions)
- ✅ Система подписок
- ✅ Интеграция с Stripe для платежей
- ✅ Email уведомления (SMTP)
- ✅ Push уведомления (Firebase)
- ✅ Dashboard с аналитикой
- ✅ Комментарии к алертам
- ✅ Отслеживание лицензий
- ✅ Пагинация и фильтрация
- ✅ Обработка ошибок
- ✅ Rate limiting
- ✅ CORS настройка

## 🚀 Быстрый старт

### Вариант 1: Docker (рекомендуется)

```bash
cd backend
./quickstart.sh
```

### Вариант 2: Ручной запуск

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Отредактируйте .env
uvicorn app.main:app --reload
```

### Доступ:

- **API Docs**: http://localhost:8000/api/v1/docs
- **Health Check**: http://localhost:8000/health
- **Demo Login**: demo@riskmonitor.com / demo123456

## 📚 Документация

Вся документация находится в директории `/backend`:

- **README.md** - Основная документация
- **API_GUIDE.md** - Подробное описание всех API endpoints
- **FLUTTER_INTEGRATION.md** - Руководство по интеграции с Flutter
- **DEPLOYMENT.md** - Инструкции по деплою
- **CONTRIBUTING.md** - Гайд для контрибьюторов

## 🔧 Технологии

- **Framework**: FastAPI 0.109.0
- **Database**: MongoDB 7.0
- **ORM**: Beanie 1.24.0 (async)
- **Auth**: JWT (PyJWT 2.8.0)
- **Validation**: Pydantic 2.5.3
- **Email**: aiosmtplib 3.0.1
- **Payments**: Stripe 7.11.0
- **Push Notifications**: Firebase Admin SDK 6.4.0
- **Testing**: Pytest 7.4.4
- **Docker**: Multi-stage builds

## 📁 Структура проекта

```
backend/
├── app/
│   ├── models/           # Beanie document models
│   ├── schemas/          # Pydantic validation schemas
│   ├── routes/           # API endpoints
│   ├── services/         # Business logic
│   ├── middleware/       # Auth & error handling
│   ├── utils/            # Utilities & constants
│   ├── database/         # Database connection
│   ├── scripts/          # Utility scripts (seeding, etc.)
│   ├── config.py         # Configuration
│   └── main.py           # FastAPI application
├── tests/                # Unit & integration tests
├── nginx/                # Nginx configuration
├── .github/workflows/    # CI/CD pipelines
├── docker-compose.yml    # Development setup
├── docker-compose.prod.yml # Production setup
├── Dockerfile            # Development image
├── Dockerfile.prod       # Production image
├── requirements.txt      # Python dependencies
├── Makefile             # Development commands
└── quickstart.sh        # Quick setup script
```

## 🔐 Безопасность

- JWT токены (Access + Refresh)
- Password hashing (bcrypt)
- CORS configuration
- Rate limiting (60 req/min)
- Request validation (Pydantic)
- HTTPS ready (Nginx config)
- Role-based access control

## 🧪 Тестирование

```bash
cd backend
make test
# или
pytest --cov=app
```

## 🌍 Деплой

### Docker Compose (Production)

```bash
cd backend
docker-compose -f docker-compose.prod.yml up -d
```

### Kubernetes

См. `DEPLOYMENT.md` для подробных инструкций.

### Популярные платформы:

- AWS ECS/Fargate
- Google Cloud Run
- DigitalOcean App Platform
- Heroku
- Railway

## 🔗 API Endpoints

### Основные группы:

- `/api/v1/auth/*` - Аутентификация
- `/api/v1/users/*` - Пользователи
- `/api/v1/establishments/*` - Заведения
- `/api/v1/risks/*` - Каталог рисков
- `/api/v1/alerts/*` - Алерты
- `/api/v1/actions/*` - Действия
- `/api/v1/subscriptions/*` - Подписки
- `/api/v1/payments/*` - Платежи
- `/api/v1/dashboard/*` - Аналитика

Полный список см. в `API_GUIDE.md`

## 🔄 Интеграция с Flutter

Подробное руководство в `FLUTTER_INTEGRATION.md`

**Быстрая интеграция:**

1. Обновите `API_BASE_URL` в Flutter приложении
2. Используйте предоставленные схемы данных
3. Реализуйте автоматический refresh токенов
4. Тестируйте с demo аккаунтом

## 📊 Мониторинг

- Health check endpoint: `/health`
- Structured logging
- Sentry integration ready
- Prometheus metrics ready

## 💡 Примеры использования

### Регистрация:

```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "SecurePass123",
    "name": "John Doe"
  }'
```

### Получение алертов:

```bash
curl -X GET http://localhost:8000/api/v1/alerts/establishment/{id} \
  -H "Authorization: Bearer {access_token}"
```

### Создание алерта:

```bash
curl -X POST http://localhost:8000/api/v1/alerts/establishment/{id} \
  -H "Authorization: Bearer {access_token}" \
  -H "Content-Type: application/json" \
  -d '{
    "risk_id": "...",
    "title": "License Expiring",
    "description": "License expires in 30 days",
    "priority": "high"
  }'
```

## 🆘 Поддержка

- **Email**: support@riskmonitor.com
- **Issues**: GitHub Issues
- **Documentation**: См. `/backend/README.md`

## 📝 Лицензия

MIT License - см. `/backend/LICENSE`

## 🤝 Вклад в проект

См. `/backend/CONTRIBUTING.md`

## ✅ Чеклист перед запуском

- [ ] MongoDB запущен
- [ ] Redis запущен (опционально)
- [ ] `.env` файл настроен
- [ ] Зависимости установлены
- [ ] База данных заполнена (seed_database.py)
- [ ] Тесты проходят
- [ ] API документация доступна

## 🎓 Дополнительные ресурсы

- **FastAPI Documentation**: https://fastapi.tiangolo.com/
- **MongoDB Documentation**: https://www.mongodb.com/docs/
- **Beanie Documentation**: https://beanie-odm.dev/
- **Stripe API**: https://stripe.com/docs/api
- **Firebase Admin SDK**: https://firebase.google.com/docs/admin/setup

---

**Backend полностью готов к использованию!** 🚀

Для начала работы выполните:
```bash
cd backend && ./quickstart.sh
```
