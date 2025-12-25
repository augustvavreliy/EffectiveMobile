# Техническое задание: AQA Python

# Автоматизация тестирования логина на сайте https://www.saucedemo.com/ с использованием Python и Playwright.

## Структура проекта с использованием POM

```
├── pages/                 # Классы для работы со страницами
│   ├── base_page.py      # Базовый класс для всех страниц
│   ├── login_page.py     # Логика страницы входа
│   └── inventory_page.py # Логика страницы с товарами
├── tests/                 # Собственно тесты
│   └── test_login.py     # 5 тестов входа в систему
├── allure-results/       # Результаты тестов для Allure отчетов
├── utils/                 # Вспомогательные штуки
│   └── constants.py      # Все URL'ы, пароли и сообщения
├── Dockerfile            # Запуск в контейнере
├── requirements.txt      # Зависимости Python
├── pytest.ini           # Настройки тестирования
└── conftest.py          # Фикстуры для pytest
```

## Как запустить

### Вариант 1: Локально

```bash
# Устанавливаем зависимости
pip install -r requirements.txt

# Playwright установит необходимые браузеры
playwright install

# Запускаем тесты
pytest
```

### Вариант 2: Docker

```bash
# Собираем образ (после обновлений Playwright/Allure пересобирай с --no-cache)
docker build --no-cache -t saucedemo-tests .

# Запускаем тесты и сохраняем отчеты на локальную машину
docker run --rm -v "$(pwd):/host-results" saucedemo-tests

```


## Allure

### Docker
При запуске в Docker отчет генерируется автоматически как один HTML файл с датой:

```bash
docker run --rm -v "${PWD}:/host-results" saucedemo-tests
# Создаст файл allure-report-20241225_143022.html
```

### Локально

```bash
# Запуск тестов
pytest --alluredir=allure-results

# Генерация одного HTML файла с датой
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
allure generate allure-results --clean --single-file --output "allure-report-${TIMESTAMP}"
mv "allure-report-${TIMESTAMP}/index.html" "allure-report-${TIMESTAMP}.html"

```


