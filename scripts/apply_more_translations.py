from pathlib import Path
import csv
import json


SOURCE = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\source_strings.tsv")
TRANSLATIONS = Path(r"C:\Users\Youzi\Documents\FlatOut2_UA_POC\uk_translations.json")


EXACT = {
    "SELECT ACCOUNT": "ОБЕРІТЬ ОБЛІКОВКУ",
    "CREATE NEW ACCOUNT": "СТВОРИТИ НОВУ ОБЛІКОВКУ",
    "ACCOUNT OPTIONS": "НАЛАШТУВАННЯ ОБЛІКОВКИ",
    "ONLINE LOGIN": "ОНЛАЙН-ВХІД",
    "LOGIN": "ВХІД",
    "GAMESPY MAIN": "ГОЛОВНЕ МЕНЮ GAMESPY",
    "ENTER E-MAIL": "ВВЕДІТЬ E-MAIL",
    "ENTER PASSWORD": "ВВЕДІТЬ ПАРОЛЬ",
    "CONFIRM PASSWORD": "ПІДТВЕРДІТЬ ПАРОЛЬ",
    "CREATE ACCOUNT": "СТВОРИТИ ОБЛІКОВКУ",
    "ENTER NEW PROFILE": "ВВЕДІТЬ НОВИЙ ПРОФІЛЬ",
    "CHANGE OPTIONS": "ЗМІНИТИ НАЛАШТУВАННЯ",
    "ONLINE OPTIONS": "ОНЛАЙН-НАЛАШТУВАННЯ",
    "SELECT LOGIN": "ОБЕРІТЬ ЛОГІН",
    "INPUT PASSWORD FOR": "ВВЕДІТЬ ПАРОЛЬ ДЛЯ",
    "ENTER YOUR E-MAIL ADDRESS": "ВВЕДІТЬ ВАШУ E-MAIL АДРЕСУ",
    "NEW GAMESPY ID ACCOUNT": "НОВА ОБЛІКОВКА GAMESPY ID",
    "HI <account name>": "ПРИВІТ, <account name>",
    "PROFILES": "ПРОФІЛІ",
    "BUDDIES": "ДРУЗІ",
    "BUDDIES LIST": "СПИСОК ДРУЗІВ",
    "DISCONNECT": "ВІД'ЄДНАТИСЯ",
    "SELECT FRIEND": "ОБЕРІТЬ ДРУГА",
    "SELECT BUDDY": "ОБЕРІТЬ ДРУГА",
    "ADD FRIEND": "ДОДАТИ ДРУГА",
    "ADD BUDDY": "ДОДАТИ ДРУГА",
    "SEND FRIEND REQUEST WITH VOICE": "ЗАПИТ У ДРУЗІ З ГОЛОСОМ",
    "MONEY": "ГРОШІ",
    "CURRENT CAR": "ПОТОЧНЕ АВТО",
    "CURRENT CLASS": "ПОТОЧНИЙ КЛАС",
    "CUPS PASSED": "ПРОЙДЕНО КУБКІВ",
    "CARS UNLOCKED": "ВІДКРИТО АВТО",
    "GAME PROGRESS": "ПРОГРЕС ГРИ",
    "TAGS": "МІТКИ",
    "AS HUNTER": "ЯК МИСЛИВЕЦЬ",
    "WRECK": "РОЗБИТТЯ",
    "CRASH": "АВАРІЯ",
    "BONUS": "БОНУС",
    "TOTAL": "ЗАГАЛОМ",
    "RESETS": "СКИДАННЯ",
    "ROW": "РЯД",
    "VALUE": "ЗНАЧЕННЯ",
    "SUIT": "МАСТЬ",
    "BEST": "НАЙКРАЩИЙ",
    "FIND RANKED GAMES": "ЗНАЙТИ РЕЙТИНГОВІ ІГРИ",
    "TRACK INFO": "ІНФО ПРО ТРАСУ",
    "EVENT HELP": "ДОВІДКА ПОДІЇ",
    "COMPARE": "ПОРІВНЯТИ",
    "RANKINGS": "РЕЙТИНГИ",
    "SHOW ALL": "ПОКАЗАТИ ВСІХ",
    "SHOW FRIENDS": "ПОКАЗАТИ ДРУЗІВ",
    "JUMP TO PLAYER": "ДО ГРАВЦЯ",
    "FEEDBACK": "ВІДГУК",
    "ENTER GAMERTAG": "ВВЕДІТЬ GAMERTAG",
    "FEEDBACK TO": "ВІДГУК ДЛЯ",
    "XBOX DASHBOARD": "ПАНЕЛЬ XBOX",
    "RETRY": "ПОВТОРИТИ",
    "CONTINUE WITHOUT SAVING": "ПРОДОВЖИТИ БЕЗ ЗБЕРЕЖЕННЯ",
    "DECLINE": "ВІДХИЛИТИ",
    "ABORT": "ПЕРЕРВАТИ",
    "VIBRATION": "ВІБРАЦІЯ",
    "HUD": "HUD",
    "SHOW BONUSES": "ПОКАЗУВАТИ БОНУСИ",
    "SHOW INTRODUCTIONS": "ПОКАЗУВАТИ ВСТУПИ",
    "KMH": "КМ/Г",
    "ALL": "УСЕ",
    "SPEEDOMETER": "СПІДОМЕТР",
    "STATS": "СТАТИСТИКА",
    "NONE": "НЕМАЄ",
    "MASTER VOLUME": "ЗАГАЛЬНА ГУЧНІСТЬ",
    "CHANNELS": "КАНАЛИ",
    "STEREO": "СТЕРЕО",
    "MONO": "МОНО",
    "PRESET 1": "ПРЕСЕТ 1",
    "PRESET 2": "ПРЕСЕТ 2",
    "PRESET 3": "ПРЕСЕТ 3",
    "PRESET 4": "ПРЕСЕТ 4",
    "Derby": "Дербі",
    "Race": "Гонка",
    "Street": "Вулиця",
    "Grand Finals": "Гранд-фінал",
    "LEVEL 1": "РІВЕНЬ 1",
    "LEVEL 2": "РІВЕНЬ 2",
    "LEVEL 3": "РІВЕНЬ 3",
    "CLASS SELECTION": "ВИБІР КЛАСУ",
    "CUP SELECTION": "ВИБІР КУБКА",
    "Career Progress": "Прогрес кар'єри",
    "Derby Class:": "Клас дербі:",
    "Race Class:": "Гоночний клас:",
    "Street Class:": "Вуличний клас:",
    "Last Completed Race/Event": "Остання завершена гонка/подія",
    "Class:": "Клас:",
    "Level:": "Рівень:",
    "Track:": "Траса:",
    "Completed:": "Завершено:",
    "Event:": "Подія:",
    "CUP INFO": "ІНФО КУБКА",
    "NEXT RACE": "НАСТУПНА ГОНКА",
    "COMPLETED": "ЗАВЕРШЕНО",
    "CUP MENU": "МЕНЮ КУБКА",
    "FINAL RESULTS": "ФІНАЛЬНІ РЕЗУЛЬТАТИ",
    "RACE TROPHIES": "ГОНОЧНІ ТРОФЕЇ",
    "CUP REWARD": "НАГОРОДА КУБКА",
    "CAREER STATISTICS": "СТАТИСТИКА КАР'ЄРИ",
    "RACE POSITION": "ПОЗИЦІЯ В ГОНЦІ",
    "CUP POINTS": "ОЧКИ КУБКА",
    "BEST LAP TIME": "НАЙКРАЩИЙ ЧАС КОЛА",
    "RACE REWARDS": "НАГОРОДИ ГОНКИ",
    "DERBY CLASS": "КЛАС ДЕРБІ",
    "STREET CLASS": "ВУЛИЧНИЙ КЛАС",
    "RACING CLASS": "ГОНОЧНИЙ КЛАС",
    "RWD": "ЗАДНІЙ ПРИВІД",
    "FWD": "ПЕРЕДНІЙ ПРИВІД",
}


IDS = {
    "1740": "Ласкаво просимо до автосалону. Тут можна купити перше авто! Поки що вам доступні лише машини Derby, але заробивши більше грошей, ви зможете придбати авто класів Race і Street та брати участь у їхніх кубках.",
    "1741": "Ласкаво просимо до гаража! Тут можна заходити в різні гонки, переглядати й купувати авто в автосалоні, покращувати машини в майстерні або керувати власними авто.",
    "1742": "Тут можна покращити поточне авто, купуючи доступні деталі. Якщо деталі мають кілька рівнів, можна одразу придбати найкращий доступний, якщо вистачає грошей.",
    "1743": "Дешеві й міцні Derby-авто для першого класу перегонів FlatOut. Вони витримують серйозні удари й самі б'ють потужно, але не такі швидкі, як інші машини.",
    "1744": "Потужні гоночні авто середнього цінового діапазону дають найкраще співвідношення ціни й сили у важкому другому класі.",
    "1745": "Тюнінговані спорткари для найконкурентнішого рівня перегонів FlatOut. Найшвидші у своєму класі, але трохи менш міцні.",
    "1746": "АВТОСАЛОН DERBY",
    "1747": "АВТОСАЛОН RACE",
    "1748": "АВТОСАЛОН STREET",
    "1767": "Прогрес кар'єри",
    "1791": "Дербі",
    "1792": "Гонка",
    "1793": "Вулиця",
    "1794": "Гранд-фінал",
}


def main() -> None:
    translations = json.loads(TRANSLATIONS.read_text(encoding="utf-8"))
    with SOURCE.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            text = row["English"].strip()
            if text in EXACT:
                translations[row["Id"]] = EXACT[text]
    translations.update(IDS)

    TRANSLATIONS.write_text(
        json.dumps(dict(sorted(translations.items(), key=lambda item: int(item[0]))), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {TRANSLATIONS}")
    print(f"Translations: {len(translations)}")


if __name__ == "__main__":
    main()
