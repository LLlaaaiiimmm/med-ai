# Risk Monitor - Полный Проект

## 📱 Обзор проекта

**Risk Monitor** - это полнофункциональная система управления рисками для владельцев лаунж-баров и кальянных, состоящая из:

1. **Flutter Mobile App** (iOS/Android) - клиентское приложение
2. **FastAPI Backend** - серверная часть с MongoDB

---

## 🎯 Статус разработки

### ✅ Flutter App (Завершено)
- Аутентификация (регистрация, вход, восстановление пароля)
- Управление профилем пользователя
- Управление заведениями
- Просмотр и фильтрация рисков
- Алерты и уведомления
- Трекинг действий
- Подписки и платежи
- Dashboard с аналитикой
- Темная/светлая тема
- Мультиязычность (RU/EN)
- Оффлайн режим (SharedPreferences)

### ✅ Backend API (Завершено)
- Полный REST API на FastAPI
- MongoDB с Beanie ORM
- JWT аутентификация
- CRUD для всех сущностей
- Email уведомления
- Push уведомления (Firebase)
- Stripe интеграция
- Dashboard API
- Документация (Swagger)
- Docker готов
- Тесты
- CI/CD pipeline

---

## 📁 Структура проекта

```
risk-monitor/
├── lib/                          # Flutter приложение
│   ├── config/                   # Конфигурация и роуты
│   ├── core/                     # Темы, константы, утилиты
│   ├── data/                     # Модели, репозитории, сервисы
│   ├── presentation/             # UI, контроллеры, виджеты
│   ├── l10n/                     # Локализация
│   └── main.dart                 # Точка входа
│
├── backend/                      # FastAPI Backend
│   ├── app/
│   │   ├── models/              # Beanie модели
│   │   ├── schemas/             # Pydantic схемы
│   │   ├── routes/              # API endpoints
│   │   ├── services/            # Бизнес-логика
│   │   ├── middleware/          # Auth, errors
│   │   ├── utils/               # Утилиты
│   │   └── main.py              # FastAPI app
│   ├── tests/                   # Тесты
│   ├── docker-compose.yml       # Docker setup
│   └── README.md                # Документация
│
├── android/                      # Android нативный код
├── ios/                          # iOS нативный код
├── test/                         # Flutter тесты
├── BACKEND_INFO.md              # Информация о backend
└── README.md                     # Главный README
```

---

## 🚀 Быстрый старт

### Запуск Backend

```bash
cd backend
./quickstart.sh
```

Backend будет доступен на: http://localhost:8000

### Запуск Flutter App

```bash
# Установить зависимости
flutter pub get

# iOS pods (для iOS)
cd ios && pod install && cd ..

# Запустить приложение
flutter run
```

### Demo Login
- Email: `demo@riskmonitor.com`
- Password: `demo123456`

---

## 🔧 Технологический стек

### Frontend (Flutter)
- **Framework**: Flutter 3.x
- **State Management**: GetX
- **HTTP Client**: Dio
- **Local Storage**: SharedPreferences, Flutter Secure Storage
- **Push Notifications**: Firebase Cloud Messaging
- **Локализация**: flutter_localizations

### Backend (FastAPI)
- **Framework**: FastAPI 0.109.0
- **Database**: MongoDB 7.0
- **ORM**: Beanie 1.24.0
- **Auth**: JWT (PyJWT)
- **Email**: aiosmtplib
- **Payments**: Stripe
- **Push**: Firebase Admin SDK
- **Testing**: Pytest

### DevOps
- **Containerization**: Docker, Docker Compose
- **Reverse Proxy**: Nginx
- **CI/CD**: GitHub Actions
- **Monitoring**: Health checks, logging

---

## 📚 Документация

### Flutter App
- `README.md` - Основная документация
- `API_DOCUMENTATION.md` - API спецификация
- `FEATURES_CHECKLIST.md` - Список функций
- `FIREBASE_SETUP.md` - Настройка Firebase

### Backend
- `backend/README.md` - Основная документация
- `backend/API_GUIDE.md` - API endpoints
- `backend/FLUTTER_INTEGRATION.md` - Интеграция с Flutter
- `backend/DEPLOYMENT.md` - Деплой инструкции
- `backend/CONTRIBUTING.md` - Гайд для разработчиков

---

## 🔐 Безопасность

### Реализованные меры:
- ✅ JWT токены (Access + Refresh)
- ✅ Secure token storage (Flutter Secure Storage)
- ✅ Password hashing (bcrypt)
- ✅ HTTPS ready
- ✅ CORS configuration
- ✅ Rate limiting
- ✅ Input validation (Pydantic)
- ✅ SQL/NoSQL injection prevention
- ✅ Role-based access control

---

## 🧪 Тестирование

### Flutter
```bash
flutter test
```

### Backend
```bash
cd backend
pytest --cov=app
```

### Integration Testing
- Postman коллекция в `backend/postman_collection.json`
- Mock сервисы для тестирования без backend

---

## 🌐 API Endpoints

### Основные группы:
- `/api/v1/auth/*` - Аутентификация
- `/api/v1/users/*` - Пользователи
- `/api/v1/establishments/*` - Заведения
- `/api/v1/risks/*` - Риски
- `/api/v1/alerts/*` - Алерты
- `/api/v1/actions/*` - Действия
- `/api/v1/subscriptions/*` - Подписки
- `/api/v1/payments/*` - Платежи
- `/api/v1/dashboard/*` - Dashboard

**Полная документация**: http://localhost:8000/api/v1/docs

---

## 📱 Основные функции

### Для пользователей:
1. **Управление заведениями**
   - Создание/редактирование заведений
   - Отслеживание лицензий
   - Управление персоналом

2. **Мониторинг рисков**
   - Каталог рисков (регуляторные, финансовые, поставки, репутация)
   - Фильтрация по категориям и серьезности
   - Рекомендации по митигации

3. **Система алертов**
   - Создание и отслеживание алертов
   - Приоритизация
   - Комментарии и обсуждения
   - Push и email уведомления

4. **Трекинг действий**
   - Планирование задач
   - Назначение ответственных
   - Отслеживание дедлайнов
   - Статусы выполнения

5. **Аналитика**
   - Dashboard с ключевыми метриками
   - Анализ рисков
   - Отчеты по заведениям
   - Статистика по алертам

6. **Подписки**
   - Месячные/годовые планы
   - Stripe интеграция
   - История платежей
   - Автопродление

---

## 🎨 Дизайн

- Material Design 3
- Темная/светлая тема
- Адаптивный layout
- Цветовая схема:
  - Primary: Blue (#2563EB)
  - Critical: Red (#DC2626)
  - Warning: Yellow (#F59E0B)
  - Success: Green (#10B981)

---

## 🌍 Локализация

Поддерживаемые языки:
- Русский (ru)
- English (en)

Файлы локализации: `lib/l10n/`

---

## 🚢 Деплой

### Backend

**Docker Compose:**
```bash
cd backend
docker-compose -f docker-compose.prod.yml up -d
```

**Облачные платформы:**
- AWS ECS/Fargate
- Google Cloud Run
- DigitalOcean App Platform
- Heroku

### Flutter App

**Android:**
```bash
flutter build apk --release
flutter build appbundle --release
```

**iOS:**
```bash
flutter build ios --release
```

Подробности в `DEPLOYMENT.md`

---

## 📊 Мониторинг

### Backend
- Health endpoint: `/health`
- Structured logging
- Sentry готов
- Prometheus metrics готов

### Mobile App
- Crashlytics (Firebase)
- Analytics (Firebase)
- Performance monitoring

---

## 🔄 Будущие улучшения

### Возможные доработки:
- [ ] Расширенная аналитика с графиками
- [ ] Экспорт отчетов (PDF)
- [ ] Интеграция с календарем
- [ ] Командная работа (multiple users per establishment)
- [ ] Чат-поддержка
- [ ] Интеграция с банковскими API
- [ ] Machine Learning для предсказания рисков
- [ ] WebApp версия
- [ ] Desktop приложение (Flutter Desktop)

---

## 📞 Контакты и поддержка

- **Email**: support@riskmonitor.com
- **GitHub**: Issues для bug reports и feature requests
- **Documentation**: См. README файлы в соответствующих директориях

---

## 📝 Лицензия

MIT License

Copyright (c) 2024 Risk Monitor

См. `LICENSE` файл для деталей.

---

## 🤝 Вклад в проект

Мы приветствуем вклад в проект!

1. Fork репозиторий
2. Создайте feature branch
3. Commit изменения
4. Push в branch
5. Создайте Pull Request

См. `CONTRIBUTING.md` для деталей.

---

## ✅ Готовность к продакшену

### Backend: ✅ Production Ready
- Все эндпоинты реализованы
- Тесты написаны
- Docker готов
- Документация полная
- CI/CD настроен

### Flutter App: ✅ Production Ready
- Все основные функции реализованы
- UI/UX отполирован
- Локализация готова
- Тесты написаны
- Ready для сборки

---

## 🎓 Обучающие материалы

### Flutter:
- https://flutter.dev/docs
- https://pub.dev/packages/get (GetX)
- https://pub.dev/packages/dio

### Backend:
- https://fastapi.tiangolo.com/
- https://www.mongodb.com/docs/
- https://beanie-odm.dev/

---

## 🏆 Заключение

**Risk Monitor** - это полностью функциональное, production-ready решение для управления рисками в HoReCa сегменте.

- ✅ Backend API полностью реализован и задокументирован
- ✅ Flutter приложение готово для iOS и Android
- ✅ Интеграция между frontend и backend проработана
- ✅ Все основные функции реализованы
- ✅ Готов к деплою и использованию

**Начните прямо сейчас:**
```bash
# Запустите backend
cd backend && ./quickstart.sh

# В другом терминале запустите Flutter app
flutter run
```

---

**Приятного использования! 🚀**
