from pathlib import Path
import csv
import json


SOURCE = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\source_strings.tsv")
TRANSLATIONS = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\uk_translations.json")


VALUES = {
    "TWO": "ДВІЙКА",
    "THREE": "ТРІЙКА",
    "FOUR": "ЧЕТВІРКА",
    "FIVE": "П'ЯТІРКА",
    "SIX": "ШІСТКА",
    "SEVEN": "СІМКА",
    "EIGHT": "ВІСІМКА",
    "NINE": "ДЕВ'ЯТКА",
    "TEN": "ДЕСЯТКА",
    "JACK": "ВАЛЕТ",
    "QUEEN": "ДАМА",
    "KING": "КОРОЛЬ",
    "ACE": "ТУЗ",
}

SUITS = {
    "HEARTS": "ЧИРВИ",
    "DIAMONDS": "БУБНИ",
    "SPADES": "ПІКИ",
    "CLUBS": "ТРЕФИ",
}

EXACT = {
    "4WD": "ПОВНИЙ ПРИВІД",
    "WEIGHT": "ВАГА",
    "TEST CAR": "ТЕСТ АВТО",
    "JOIN GAME": "ПРИЄДНАТИСЯ",
    "RACEMAP": "КАРТА ГОНКИ",
    "RESET TO DEFAULTS": "СКИНУТИ ДО СТАНДАРТНИХ",
    "CONTROLLER": "КОНТРОЛЕР",
    "PLAYER SETUP": "НАЛАШТУВАННЯ ГРАВЦЯ",
    "Track information:": "Інформація про трасу:",
    "Delete Profile? All game progress will be lost!": "Видалити профіль? Увесь прогрес буде втрачено!",
    "SELECT GENDER": "ОБЕРІТЬ СТАТЬ",
    "CONTINUE CAREER": "ПРОДОВЖИТИ КАР'ЄРУ",
    "Results:": "Результати:",
    "SINGLE STUNT": "ОДИНОЧНИЙ ТРЮК",
    "SINGLE EVENT": "ОДИНОЧНА ПОДІЯ",
    "DESCRIPTION": "ОПИС",
    "SELECT CAR": "ОБЕРІТЬ АВТО",
    "ACCEPT BUDDY REQUEST": "ПРИЙНЯТИ ЗАПИТ У ДРУЗІ",
    "Cancel Game Invite": "Скасувати запрошення",
    "Send Buddy Request": "Надіслати запит у друзі",
    "CUP PRIZES": "ПРИЗИ КУБКА",
    "1ST": "1-ШЕ",
    "2ND": "2-ГЕ",
    "3RD": "3-ТЄ",
    "TH": "-ТЕ",
    "YOU PLACED": "ВИ ПОСІЛИ",
    "BETTER LUCK NEXT TIME!": "ПОЩАСТИТЬ НАСТУПНОГО РАЗУ!",
    "PLACE!": "МІСЦЕ!",
    "BATTED": "ВІДБИТО",
    "RINGS": "КІЛЬЦЯ",
    "COOLDOWN!": "ОХОЛОДЖЕННЯ!",
    "FIELD GOAL!": "ГОЛ!",
    "DUNK": "ДАНК",
    "SLAMDUNK": "СЛЕМ-ДАНК",
    "THUNDER DUNK!": "ГРОМОВИЙ ДАНК!",
    "CHARITY STRIPE": "ЛІНІЯ ШТРАФНОГО",
    "HOME RUN!": "ХОУМ-РАН!",
    "GOAL!": "ГОЛ!",
    "JOKER": "ДЖОКЕР",
    "SINGLE": "ОДИНАРНИЙ",
    "DOUBLE": "ПОДВІЙНИЙ",
    "TRIPLE": "ПОТРІЙНИЙ",
    "INNER BULLSEYE": "ВНУТРІШНЄ ЯБЛУЧКО",
    "OUTER BULLSEYE": "ЗОВНІШНЄ ЯБЛУЧКО",
    "STRIKE!": "СТРАЙК!",
    "SPARE": "СПЕА",
    "PLAYER %d NAME": "ІМ'Я ГРАВЦЯ %d",
    "TUTORIAL": "НАВЧАННЯ",
    "NEW LAP RECORD!": "НОВИЙ РЕКОРД КОЛА!",
    "HEIGHT": "ВИСОТА",
    "TARGET": "ЦІЛЬ",
    "CONNECT": "З'ЄДНАТИ",
    "STRAIGHT": "СТРІТ",
    "FLUSH": "ФЛЕШ",
    "CAR CAM": "КАМЕРА АВТО",
    "DRIVER CAM": "КАМЕРА ВОДІЯ",
    "IS WRECKED": "РОЗБИТО",
    "YOU'RE WRECKED!": "ВАС РОЗБИТО!",
    "FINAL LAP!": "ОСТАННЄ КОЛО!",
    "FAST FORWARD": "ПРИСКОРИТИ",
    "BACK TO LOBBY": "НАЗАД У ЛОБІ",
    "START NEXT ROUND": "ПОЧАТИ НАСТУПНИЙ РАУНД",
    "SLOW MOTION": "СПОВІЛЬНЕННЯ",
    "NEXT PLAYER": "НАСТУПНИЙ ГРАВЕЦЬ",
    "START RACE": "ПОЧАТИ ГОНКУ",
    "CREATE PROFILE": "СТВОРИТИ ПРОФІЛЬ",
    "REWARD:": "НАГОРОДА:",
    "RAN OUT OF TIME": "ЧАС ВИЧЕРПАНО",
    "OUT OF TIME": "ЧАС ВИЙШОВ",
    "RETRY STUNT": "ПОВТОРИТИ ТРЮК",
    "RETRY DERBY": "ПОВТОРИТИ ДЕРБІ",
    "STUNT RESULTS": "РЕЗУЛЬТАТИ ТРЮКУ",
    "DERBY RESULTS": "РЕЗУЛЬТАТИ ДЕРБІ",
    "EVENT RESULTS": "РЕЗУЛЬТАТИ ПОДІЇ",
    "START DERBY": "ПОЧАТИ ДЕРБІ",
    "START STUNT": "ПОЧАТИ ТРЮК",
    "CONTINUE STUNT": "ПРОДОВЖИТИ ТРЮК",
    "CONTINUE DERBY": "ПРОДОВЖИТИ ДЕРБІ",
    "QUIT RACE": "ВИЙТИ З ГОНКИ",
    "QUIT DERBY": "ВИЙТИ З ДЕРБІ",
    "QUIT STUNT": "ВИЙТИ З ТРЮКУ",
    "CONTINUE CUP": "ПРОДОВЖИТИ КУБОК",
    "BACK TO MENU": "НАЗАД У МЕНЮ",
    "COLOUR": "КОЛІР",
    "Enter Code": "Введіть код",
    "SPACE": "ПРОБІЛ",
    "SELECT EVENT": "ОБЕРІТЬ ПОДІЮ",
    "SELECT DERBY": "ОБЕРІТЬ ДЕРБІ",
    "PINS": "КЕГЛІ",
    "CURRENT STANDINGS": "ПОТОЧНА ТАБЛИЦЯ",
    "CHAT": "ЧАТ",
    "VOICE SETTINGS": "НАЛАШТУВАННЯ ГОЛОСУ",
}


IDS = {
    "1907": "ВІТАЄМО!\nВИ ФІНІШУВАЛИ НА",
    "1910": "Ви точно хочете продати",
    "1925": "Вибачте, ви не можете брати участь у цьому класі, бо у вас немає відповідного авто. Продовжуйте поточний клас і заробіть більше грошей, щоб купити потрібну машину.",
    "1926": "Вибачте, ви не можете брати участь у цьому класі, доки не зміните поточне авто. У вашому гаражі є відповідна машина. Перейти до гаража?",
    "1927": "Вибачте, ви не можете брати участь у цьому класі, доки не купите відповідне авто. У вас достатньо грошей. Перейти до автосалону?",
    "2141": "Ласкаво просимо до дербі! Заробляйте очки за зіткнення, розбиття суперників і виживання. Не забудьте вдарити щось до завершення таймера контакту, інакше вас дискваліфікують!",
    "2182": "Не можна продати останнє авто.",
    "2196": "Не можна продати авто, яке ви зараз використовуєте в кубку.",
}


def card_translation(text: str) -> str | None:
    if " OF " not in text:
        return None
    value, suit = text.split(" OF ", 1)
    if value in VALUES and suit in SUITS:
        return f"{VALUES[value]} {SUITS[suit]}"
    return None


def main() -> None:
    translations = json.loads(TRANSLATIONS.read_text(encoding="utf-8"))
    with SOURCE.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            text = row["English"].strip()
            if text in EXACT:
                translations[row["Id"]] = EXACT[text]
            card = card_translation(text)
            if card:
                translations[row["Id"]] = card
    translations.update(IDS)

    TRANSLATIONS.write_text(
        json.dumps(dict(sorted(translations.items(), key=lambda item: int(item[0]))), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {TRANSLATIONS}")
    print(f"Translations: {len(translations)}")


if __name__ == "__main__":
    main()
