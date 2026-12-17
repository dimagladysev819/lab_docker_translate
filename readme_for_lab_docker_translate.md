# lab_docker_translate

Практична робота №3 з контейнеризації застосунку на Python за допомогою Docker, роботи з віртуальним середовищем (`gladyshev`) та бібліотекою `googletrans==3.1.0a0`.

**Виконав:** Гладишев Дмитро Сергійович (група КН-23к-1, коледж «КРОК»)  
**Перевірив:** Кириченко Віктор Вікторович

## Склад проєкту

* `translator.py` — модуль перекладу з функціями `TransLate(str, lang)`, `LangDetect(txt)` та `CodeLang(lang)`, а також демонстраційним та інтерактивним режимами запуску.
* `requirements.txt` — перелік залежностей проєкту (`googletrans==3.1.0a0`).
* `Dockerfile` — конфігурація для збірки образу на базі `python:3.11-slim`.
* `.gitignore` — список винятків для віртуального середовища (`gladyshev/`), кешу Python та службових файлів.

## Налаштування віртуального середовища та локальний запуск

1. Створіть віртуальне середовище з використанням Python 3.11:
   ```bash
   py -3.11 -m venv gladyshev
   ```
2. Активуйте середовище (Windows PowerShell):
   ```powershell
   .\gladyshev\Scripts\Activate.ps1
   ```
3. Встановіть залежності та запустіть скрипт:
   ```bash
   pip install -r requirements.txt
   python translator.py
   ```

## Запуск у Docker

```bash
docker build -t lab_docker_translate .
docker run --rm lab_docker_translate
```