
from flask import Flask, render_template, request, jsonify

from lexicon import (
    analyze_word,
    analyze_morphemes,
    get_rule_count,
    explain_grammatical_codes
)


# =====================================================
# GeoMorph — Flask აპლიკაცია
# =====================================================

app = Flask(__name__)

RULE_COUNT = get_rule_count()


# =====================================================
# მთავარი გვერდი
# =====================================================

@app.route("/", methods=["GET", "POST"])
def home():

    word = ""
    results = []
    error = None

    if request.method == "POST":

        word = request.form.get("word", "").strip()

        if not word:

            error = "გთხოვთ, შეიყვანოთ სიტყვა."

        else:

            try:

                # სიტყვის მორფოლოგიური ანალიზი
                results = analyze_word(word)

                if not results:

                    error = (
                        "სიტყვის მორფოლოგიური ანალიზი "
                        "ვერ შესრულდა. სცადეთ სხვა სიტყვა."
                    )

                else:

                    for result in results:

                        # მორფემული ანალიზი
                        result["morpheme_details"] = (
                            analyze_morphemes(result)
                        )

                        # გრამატიკული კოდები
                        codes = result.get("features", [])

                        # ინგლისური და ქართული განმარტებები
                        result["code_explanations"] = (
                            explain_grammatical_codes(codes)
                        )

            except Exception:

                app.logger.exception(
                    "მორფოლოგიური ანალიზის შეცდომა"
                )

                error = (
                    "ანალიზის შესრულებისას მოხდა შეცდომა."
                )

        # AJAX მოთხოვნა
        is_ajax = (
            request.headers.get("X-Requested-With")
            == "XMLHttpRequest"
        )

        if is_ajax:

            html = render_template(
                "_results.html",
                results=results,
                word=word,
                error=error
            )

            return jsonify({
                "html": html,
                "rule_count": RULE_COUNT
            })

    # ჩვეულებრივი გვერდის ჩატვირთვა
    return render_template(
        "index.html",
        results=results,
        word=word,
        error=error,
        rule_count=RULE_COUNT
    )


# =====================================================
# აპლიკაციის გაშვება
# =====================================================

if __name__ == "__main__":

    print("=" * 50)
    print("GeoMorph — ქართული მორფოლოგიური ანალიზატორი")
    print("=" * 50)

    print(
        "მორფოლოგიური წესების რაოდენობა:",
        RULE_COUNT
    )

    print("სერვერი: http://127.0.0.1:5000")

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )
