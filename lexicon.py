
import re


# =====================================================
# GeoMorph — ქართული მორფოლოგიური ანალიზატორი
# არსებითი სახელები + ზმნების პირველი მოდული
# =====================================================

GEORGIAN_PATTERN = re.compile(r"^[ა-ჰ]+$")


# =====================================================
# 1. არსებითი სახელების მორფოლოგიური წესები
# =====================================================

PLURAL_RULES = {
    "ებით": ("PL", "INS", ["ებ", "ით"]),
    "ებმა": ("PL", "ERG", ["ებ", "მა"]),
    "ების": ("PL", "GEN", ["ებ", "ის"]),
    "ებად": ("PL", "ADV", ["ებ", "ად"]),
    "ებს": ("PL", "DAT", ["ებ", "ს"]),
    "ებო": ("PL", "VOC", ["ებ", "ო"]),
    "ები": ("PL", "NOM", ["ებ", "ი"]),
}

SINGULAR_RULES = {
    "მა": ("ERG", "მა"),
    "მ": ("ERG", "მ"),
    "ის": ("GEN", "ის"),
    "ით": ("INS", "ით"),
    "ად": ("ADV", "ად"),
    "ს": ("DAT", "ს"),
    "ო": ("VOC", "ო"),
}

NOMINATIVE_ENDINGS = ("ი", "ა", "ე", "ო")


# ზოგიერთი ფუძის საწყისი ფორმის დაზუსტება
KNOWN_LEMMAS_BY_STEM = {
    "მეგობრ": "მეგობარი",
}


# =====================================================
# 2. ქართული გრამატიკული სახელწოდებები
# =====================================================

CASE_NAMES = {
    "NOM": "სახელობითი",
    "ERG": "მოთხრობითი",
    "DAT": "მიცემითი",
    "GEN": "ნათესაობითი",
    "INS": "მოქმედებითი",
    "ADV": "ვითარებითი",
    "VOC": "წოდებითი",
}

NUMBER_NAMES = {
    "SG": "მხოლობითი",
    "PL": "მრავლობითი",
}

POS_NAMES = {
    "N": "არსებითი სახელი",
    "V": "ზმნა",
}

PERSON_NAMES = {
    "1": "პირველი პირი",
    "2": "მეორე პირი",
    "3": "მესამე პირი",
}

TENSE_NAMES = {
    "PRESENT": "აწმყო",
    "IMPERFECT": "წარსული (უწყვეტელი)",
    "AORIST": "წარსული (აორისტი)",
    "FUTURE": "მომავალი",
}

MOOD_NAMES = {
    "INDICATIVE": "თხრობითი",
}

VOICE_NAMES = {
    "ACTIVE": "მოქმედებითი",
}

ASPECT_NAMES = {
    "IMPERFECTIVE": "უსრული",
    "PERFECTIVE": "სრული",
}

SCREEVE_NAMES = {
    "PRESENT": "აწმყოს მწკრივი",
    "IMPERFECT": "უწყვეტლის მწკრივი",
    "AORIST": "აორისტის მწკრივი",
    "FUTURE": "მომავლის მწკრივი",
}


# =====================================================
# 3. ზმნების ფორმების პირველი საცდელი მოდელი
# =====================================================

VERB_FORMS = {}


def add_verb_forms(
    lemma,
    stem,
    tense,
    screeve,
    aspect,
    forms
):
    """
    ზმნის ფორმებს უკავშირებს გრამატიკულ მახასიათებლებს.

    forms-ის თითოეული ელემენტია:
    (სიტყვა, პირი, რიცხვი)
    """

    for word, person, number in forms:

        VERB_FORMS[word] = {
            "lemma": lemma,
            "stem": stem,
            "person": person,
            "number": number,
            "tense": tense,
            "screeve": screeve,
            "aspect": aspect,
            "mood": "INDICATIVE",
            "voice": "ACTIVE",
        }


# -----------------------------------------------------
# ზმნა: წერა
# -----------------------------------------------------

add_verb_forms(
    lemma="წერა",
    stem="წერ",
    tense="PRESENT",
    screeve="PRESENT",
    aspect="IMPERFECTIVE",
    forms=[
        ("ვწერ", "1", "SG"),
        ("წერ", "2", "SG"),
        ("წერს", "3", "SG"),
    ]
)

add_verb_forms(
    lemma="წერა",
    stem="წერ",
    tense="IMPERFECT",
    screeve="IMPERFECT",
    aspect="IMPERFECTIVE",
    forms=[
        ("ვწერდი", "1", "SG"),
        ("წერდი", "2", "SG"),
        ("წერდა", "3", "SG"),
    ]
)

add_verb_forms(
    lemma="წერა",
    stem="წერ",
    tense="AORIST",
    screeve="AORIST",
    aspect="PERFECTIVE",
    forms=[
        ("დავწერე", "1", "SG"),
        ("დაწერე", "2", "SG"),
        ("დაწერა", "3", "SG"),
    ]
)

add_verb_forms(
    lemma="წერა",
    stem="წერ",
    tense="FUTURE",
    screeve="FUTURE",
    aspect="PERFECTIVE",
    forms=[
        ("დავწერ", "1", "SG"),
        ("დაწერ", "2", "SG"),
        ("დაწერს", "3", "SG"),
    ]
)


# -----------------------------------------------------
# ზმნა: კეთება
# -----------------------------------------------------

add_verb_forms(
    lemma="კეთება",
    stem="აკეთებ",
    tense="PRESENT",
    screeve="PRESENT",
    aspect="IMPERFECTIVE",
    forms=[
        ("ვაკეთებ", "1", "SG"),
        ("აკეთებ", "2", "SG"),
        ("აკეთებს", "3", "SG"),
    ]
)

add_verb_forms(
    lemma="კეთება",
    stem="აკეთებ",
    tense="IMPERFECT",
    screeve="IMPERFECT",
    aspect="IMPERFECTIVE",
    forms=[
        ("ვაკეთებდი", "1", "SG"),
        ("აკეთებდი", "2", "SG"),
        ("აკეთებდა", "3", "SG"),
    ]
)

add_verb_forms(
    lemma="კეთება",
    stem="აკეთებ",
    tense="AORIST",
    screeve="AORIST",
    aspect="PERFECTIVE",
    forms=[
        ("გავაკეთე", "1", "SG"),
        ("გააკეთე", "2", "SG"),
        ("გააკეთა", "3", "SG"),
    ]
)

add_verb_forms(
    lemma="კეთება",
    stem="აკეთებ",
    tense="FUTURE",
    screeve="FUTURE",
    aspect="PERFECTIVE",
    forms=[
        ("გავაკეთებ", "1", "SG"),
        ("გააკეთებ", "2", "SG"),
        ("გააკეთებს", "3", "SG"),
    ]
)


# -----------------------------------------------------
# ზმნა: კითხვა
# -----------------------------------------------------

add_verb_forms(
    lemma="კითხვა",
    stem="კითხულობ",
    tense="PRESENT",
    screeve="PRESENT",
    aspect="IMPERFECTIVE",
    forms=[
        ("ვკითხულობ", "1", "SG"),
        ("კითხულობ", "2", "SG"),
        ("კითხულობს", "3", "SG"),
    ]
)

add_verb_forms(
    lemma="კითხვა",
    stem="კითხულობ",
    tense="IMPERFECT",
    screeve="IMPERFECT",
    aspect="IMPERFECTIVE",
    forms=[
        ("ვკითხულობდი", "1", "SG"),
        ("კითხულობდი", "2", "SG"),
        ("კითხულობდა", "3", "SG"),
    ]
)

add_verb_forms(
    lemma="კითხვა",
    stem="კითხულობ",
    tense="AORIST",
    screeve="AORIST",
    aspect="PERFECTIVE",
    forms=[
        ("წავიკითხე", "1", "SG"),
        ("წაიკითხე", "2", "SG"),
        ("წაიკითხა", "3", "SG"),
    ]
)

add_verb_forms(
    lemma="კითხვა",
    stem="კითხულობ",
    tense="FUTURE",
    screeve="FUTURE",
    aspect="PERFECTIVE",
    forms=[
        ("წავიკითხავ", "1", "SG"),
        ("წაიკითხავ", "2", "SG"),
        ("წაიკითხავს", "3", "SG"),
    ]
)


# =====================================================
# 4. წესებისა და ფორმების რაოდენობა
# =====================================================

def get_rule_count():
    return (
        len(PLURAL_RULES)
        + len(SINGULAR_RULES)
        + len(NOMINATIVE_ENDINGS)
        + len(VERB_FORMS)
    )


def get_lexicon_size():
    return get_rule_count()


def load_lexicon():
    """
    გარე ლექსიკონი არ იტვირთება.
    გამოიყენება წესები და საცდელი ზმნური პარადიგმები.
    """
    return True


# =====================================================
# 5. არსებითი სახელის საწყისი ფორმის აღდგენა
# =====================================================

def guess_lemma(stem):

    if not stem:
        return ""

    if stem in KNOWN_LEMMAS_BY_STEM:
        return KNOWN_LEMMAS_BY_STEM[stem]

    if stem.endswith(("ა", "ე", "ი", "ო")):
        return stem

    return stem + "ი"


# =====================================================
# 6. არსებითი სახელის მორფემული ანალიზი
# =====================================================

def make_morpheme_details(segments):

    descriptions = {
        "ებ": "მრავლობითი რიცხვის მაწარმოებელი",
        "მა": "მოთხრობითი ბრუნვის ნიშანი",
        "მ": "მოთხრობითი ბრუნვის ნიშანი",
        "ს": "მიცემითი ბრუნვის ნიშანი",
        "ის": "ნათესაობითი ბრუნვის ნიშანი",
        "ით": "მოქმედებითი ბრუნვის ნიშანი",
        "ად": "ვითარებითი ბრუნვის ნიშანი",
        "ო": "წოდებითი ბრუნვის ნიშანი",
        "ი": "სახელობითი ბრუნვის დაბოლოება",
        "ა": "სახელობითი ფორმის დაბოლოება",
        "ე": "სახელობითი ფორმის დაბოლოება",
    }

    details = []

    for index, form in enumerate(segments):

        if index == 0:
            description = "სიტყვის ფუძე"
        else:
            description = descriptions.get(form, "მორფემა")

        details.append({
            "form": form,
            "description": description
        })

    return details


# =====================================================
# 7. არსებითი სახელის ანალიზის შედეგი
# =====================================================

def create_noun_analysis(
    word,
    stem,
    lemma,
    number,
    case,
    segments,
    confidence="სავარაუდო"
):

    return {
        "word": word,
        "lemma": lemma,
        "stem": stem,
        "pos": "N",
        "part_of_speech": POS_NAMES["N"],
        "number": number,
        "number_name": NUMBER_NAMES[number],
        "case": case,
        "case_name": CASE_NAMES[case],
        "markers": segments[1:],
        "features": ["N", number, case],
        "morphemes": segments,
        "morpheme_details": make_morpheme_details(segments),
        "confidence": confidence,
        "note": (
            "არსებითი სახელი გაანალიზებულია "
            "დაბოლოებებზე დაფუძნებული წესებით. "
            "ზოგიერთ შემთხვევაში საწყისი ფორმა სავარაუდოა."
        )
    }


# =====================================================
# 8. არსებითი სახელის ანალიზატორი
# =====================================================

def analyze_noun(word):

    # მრავლობითი რიცხვი

    for ending in sorted(PLURAL_RULES, key=len, reverse=True):

        if word.endswith(ending):

            stem = word[:-len(ending)]

            if len(stem) < 2:
                continue

            number, case, suffix_parts = PLURAL_RULES[ending]

            return [
                create_noun_analysis(
                    word=word,
                    stem=stem,
                    lemma=guess_lemma(stem),
                    number=number,
                    case=case,
                    segments=[stem] + suffix_parts
                )
            ]

    # მხოლობითი რიცხვი

    for ending in sorted(SINGULAR_RULES, key=len, reverse=True):

        if word.endswith(ending):

            stem = word[:-len(ending)]

            if len(stem) < 2:
                continue

            case, suffix = SINGULAR_RULES[ending]

            return [
                create_noun_analysis(
                    word=word,
                    stem=stem,
                    lemma=guess_lemma(stem),
                    number="SG",
                    case=case,
                    segments=[stem, suffix]
                )
            ]

    # სახელობითი ბრუნვა

    if word.endswith(NOMINATIVE_ENDINGS):

        stem = word[:-1]

        if len(stem) < 2:
            return []

        ending = word[-1]

        return [
            create_noun_analysis(
                word=word,
                stem=stem,
                lemma=word,
                number="SG",
                case="NOM",
                segments=[stem, ending],
                confidence="საშუალო"
            )
        ]

    return []


# =====================================================
# 9. ზმნის ანალიზის შედეგი
# =====================================================

def create_verb_analysis(word, data):

    person = data["person"]
    number = data["number"]
    tense = data["tense"]
    screeve = data["screeve"]
    aspect = data["aspect"]
    mood = data["mood"]
    voice = data["voice"]

    return {
        "word": word,
        "lemma": data["lemma"],
        "stem": data["stem"],
        "pos": "V",
        "part_of_speech": POS_NAMES["V"],

        "person": person,
        "person_name": PERSON_NAMES[person],

        "number": number,
        "number_name": NUMBER_NAMES[number],

        "tense": tense,
        "tense_name": TENSE_NAMES[tense],

        "mood": mood,
        "mood_name": MOOD_NAMES[mood],

        "voice": voice,
        "voice_name": VOICE_NAMES[voice],

        "aspect": aspect,
        "aspect_name": ASPECT_NAMES[aspect],

        "screeve": screeve,
        "screeve_name": SCREEVE_NAMES[screeve],

        "features": [
            "V", person, number, tense, mood, voice, aspect, screeve
        ],

        # ამ ეტაპზე ზმნის მორფემული დაყოფა
        # სრულად არ განისაზღვრება.
        "morphemes": [word],

        "morpheme_details": [
            {
                "form": word,
                "description": (
                    "მთლიანი ზმნური ფორმა; "
                    "დეტალური მორფემული დაყოფა "
                    "შემდგომ ეტაპზე დაემატება."
                )
            }
        ],

        "confidence": "საცდელი",

        "note": (
            "ზმნის ფორმა ამოცნობილია GeoMorph-ის "
            "საცდელი ზმნური პარადიგმის მიხედვით. "
            "პირისა და დროის ზოგი ფორმა კონტექსტის "
            "გარეშე შეიძლება ორაზროვანი იყოს."
        )
    }


# =====================================================
# 10. ზმნის ანალიზატორი
# =====================================================

def analyze_verb(word):

    data = VERB_FORMS.get(word)

    if not data:
        return []

    return [
        create_verb_analysis(word, data)
    ]


# =====================================================
# 11. საერთო მორფოლოგიური ანალიზატორი
# =====================================================

def analyze_word(word):

    if not isinstance(word, str):
        return []

    word = word.strip().lower()

    if not word:
        return []

    if not GEORGIAN_PATTERN.fullmatch(word):
        return []

    # ჯერ ზმნის ზუსტად ცნობილი ფორმების შემოწმება
    verb_results = analyze_verb(word)

    if verb_results:
        return verb_results

    # შემდეგ არსებითი სახელის წესები
    return analyze_noun(word)


# =====================================================
# 12. მორფემული ანალიზის თავსებადობის ფუნქცია
# =====================================================

def analyze_morphemes(entry):

    if not isinstance(entry, dict):
        return []

    return entry.get("morpheme_details", [])


# ძველ app.py-სთან თავსებადობა.
# კოდების განმარტებები ინტერფეისში აღარ გამოიყენება.

def explain_grammatical_codes(codes):
    return []


# =====================================================
# 13. ტესტირება
# =====================================================

if __name__ == "__main__":

    print("=" * 55)
    print("GeoMorph — ქართული მორფოლოგიური ანალიზატორი")
    print("=" * 55)

    print("ამოცნობის ფორმებისა და დაბოლოებების რაოდენობა:", get_rule_count())

    test_words = [
        "წიგნი",
        "წიგნმა",
        "წიგნს",
        "წიგნის",
        "წიგნით",
        "წიგნები",
        "წიგნებმა",
        "წიგნებს",
        "წიგნების",
        "წიგნებით",
        "კაცმა",
        "ქალმა",
        "ქალებს",
        "მეგობრები",
        "მატარებელი",

        "ვწერ",
        "წერ",
        "წერს",
        "ვწერდი",
        "წერდა",
        "დავწერე",
        "დაწერა",
        "დავწერ",
        "დაწერს",

        "ვაკეთებ",
        "აკეთებს",
        "ვაკეთებდი",
        "გავაკეთე",
        "გააკეთა",
        "გავაკეთებ",
        "გააკეთებს",

        "ვკითხულობ",
        "კითხულობს",
        "ვკითხულობდი",
        "წავიკითხე",
        "წაიკითხა",
        "წავიკითხავ",
        "წაიკითხავს",
    ]

    for word in test_words:

        print("\n" + "-" * 45)
        print("შეყვანილი სიტყვა:", word)

        analyses = analyze_word(word)

        if not analyses:
            print("ანალიზი ვერ შესრულდა.")
            continue

        for result in analyses:

            print("საწყისი ფორმა:", result["lemma"])
            print("ფუძე:", result["stem"])
            print("მეტყველების ნაწილი:", result["part_of_speech"])

            print("რიცხვი:", result["number_name"])

            if result["pos"] == "N":

                print("ბრუნვა:", result["case_name"])

            elif result["pos"] == "V":

                print("პირი:", result["person_name"])
                print("დრო:", result["tense_name"])
                print("კილო:", result["mood_name"])
                print("გვარი:", result["voice_name"])
                print("ასპექტი:", result["aspect_name"])
                print("მწკრივი:", result["screeve_name"])

            print("მორფემები:")

            for part in result["morpheme_details"]:
                print(
                    " ",
                    part["form"],
                    "—",
                    part["description"]
                )
