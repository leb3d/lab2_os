# Lab 4 – Process Environment (Лабораторна робота №2)

Практичне дослідження взаємодії процесів з програмним оточенням у Linux:
параметри командного рядка, обробка опцій, змінні оточення, параметри системи.

## Структура проекту

```
lab4_os_project/
├── src/
│   ├── __init__.py
│   ├── config_path_resolver.py   # Завдання 1
│   └── system_info.py            # Завдання 2
├── tests/
│   ├── __init__.py
│   ├── test_config_path_resolver.py
│   └── test_system_info.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Завдання 1 – Визначення шляху до файлу конфігурації

Програма повертає шлях до конфіг-файлу з таким пріоритетом:
1. Опція командного рядка `-c` / `--config`
2. Змінна оточення `CONFIG_PATH`
3. Значення за замовчуванням `~/.config.yaml`

### Запуск

```bash
# З опцією командного рядка
python3 -m src.config_path_resolver -c /my/custom/config.yaml

# З змінною оточення
CONFIG_PATH=/env/config.yaml python3 -m src.config_path_resolver

# Значення за замовчуванням
python3 -m src.config_path_resolver
```

### Чому argparse?

Обрано `argparse` як найсучасніший і рекомендований стандартною бібліотекою
парсер: автоматично генерує довідку (`--help`), підтримує валідацію типів,
зручний API. Модулі `getopt` та `optparse` вважаються застарілими.

---

## Завдання 2 – Збір інформації про систему

Утиліта збирає системну інформацію згідно з вказаними опціями:

| Коротка | Довга         | Опис                        |
|---------|---------------|-----------------------------|
| `-o`    | `--os`        | Назва ОС                    |
| `-v`    | `--version`   | Версія ядра ОС              |
| `-p`    | `--processor` | Архітектура процесора       |
| `-k`    | `--kernels`   | Кількість логічних ядер     |
| `-f`    | `--file`      | Записати результат у файл   |

Якщо жодну інформаційну опцію не вказано — повертається повна інформація.

### Запуск

```bash
# Повна інформація на stdout
python3 -m src.system_info

# Тільки ОС та кількість ядер
python3 -m src.system_info -o -k

# Зберегти у файл
python3 -m src.system_info --os --version --file result.txt

# Всі поля у файл
python3 -m src.system_info -f result.txt
```

---

## Тестування

```bash
pytest tests/ -v
```

Використовується техніка **Monkey Patching** (`monkeypatch` fixture з pytest)
для імітації аргументів командного рядка, змінних оточення та системних функцій
без зміни реального середовища.

## Перевірка стилю

```bash
flake8 src/ tests/
```

Лінтер `flake8` показує 0 помилок.

## Встановлення залежностей

```bash
pip install -r requirements.txt
```
