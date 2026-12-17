from googletrans import Translator, LANGUAGES


def _resolve_lang_code(lang_input: str) -> str | None:
    """Приводить код або назву мови до ключа, сумісного з googletrans.LANGUAGES."""
    cleaned = lang_input.strip().lower().replace("_", "-")
    if cleaned in LANGUAGES:
        return cleaned

    lang_map = {
        "zh": "zh-cn",
        "zh-tw": "zh-tw",
        "iw": "he",
    }
    mapped = lang_map.get(cleaned)
    if mapped and mapped in LANGUAGES:
        return mapped
    return None


def CodeLang(lang: str) -> str:
    """Повертає код мови за її назвою або назву мови за її кодом."""
    if not isinstance(lang, str) or not lang.strip():
        return "Помилка: вкажіть коректну назву або код мови."

    query = lang.strip()
    resolved = _resolve_lang_code(query)
    if resolved is not None:
        return LANGUAGES[resolved].capitalize()

    target_lower = query.lower()
    for code, title in LANGUAGES.items():
        if title.lower() == target_lower:
            return code

    return f"Помилка: мову або код '{lang}' не знайдено."


def LangDetect(txt: str):
    """Визначає мову переданого тексту та рівень достовірності (confidence)."""
    if not isinstance(txt, str) or not txt.strip():
        return "Помилка: відсутній текст для аналізу мови."

    try:
        client = Translator()
        return client.detect(txt)
    except Exception as err:
        return f"Помилка під час визначення мови: {err}"


def TransLate(str: str, lang: str) -> str:
    """Перекладає рядок str на мову lang (назва мови або код)."""
    if not isinstance(str, str) or not str.strip():
        return "Помилка: порожній текст неможливо перекласти."
    if not isinstance(lang, str) or not lang.strip():
        return "Помилка: не задано цільову мову."

    dest_code = _resolve_lang_code(lang)
    if dest_code is None:
        lower_name = lang.strip().lower()
        for code, title in LANGUAGES.items():
            if title.lower() == lower_name:
                dest_code = code
                break

    if dest_code is None:
        return f"Помилка: невідома цільова мова '{lang}'."

    try:
        client = Translator()
        translated = client.translate(str, dest=dest_code)
        return translated.text
    except Exception as err:
        return f"Помилка під час перекладу: {err}"


def run_demo() -> None:
    """Демонстраційний запуск основних функцій."""
    sample_text = "Сьогодні гарна погода для прогулянки."
    target_lang = "en"
    print(sample_text)
    print(LangDetect(sample_text))
    print(TransLate(sample_text, target_lang))
    print(CodeLang("de"))
    print(CodeLang("German"))


def run_interactive() -> None:
    """Інтерактивний режим перекладу для користувача."""
    print("\n=== Перекладач тексту ===")
    text = input("Введіть текст: ").strip()
    if not text:
        print("Введено порожній рядок.")
        return

    lang = input("Введіть мову або код (наприклад, English, en, German, de): ").strip()
    print("Визначення мови:", LangDetect(text))
    print("Переклад:", TransLate(text, lang))


if __name__ == "__main__":
    run_demo()
    # run_interactive()
