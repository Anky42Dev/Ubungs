def ask_for_number(prompt):
    """Спросить число, повторяя запрос до получения корректного float."""
    while True:
        text = input(prompt)

        if text == "в":
            return "в"

        try:
            return float(text)
        except ValueError:
            print(f"'{text}' — не число. Попробуйте ещё.")