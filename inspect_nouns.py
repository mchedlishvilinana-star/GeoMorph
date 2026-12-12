
from lexicon import load_lexicon, LEXICON

load_lexicon()

seen = set()
count = 0

print("არსებითი სახელების მონაცემების შემოწმება")
print("-" * 60)

for form, entries in LEXICON.items():

    for entry in entries:

        features = entry["features"].split(";")

        if "N" in features:

            count += 1

            feature_key = entry["features"]

            if feature_key not in seen:

                seen.add(feature_key)

                print(
                    f"ლემა: {entry['lemma']} | "
                    f"ფორმა: {form} | "
                    f"ნიშნები: {entry['features']}"
                )

print("-" * 60)
print("არსებითი სახელების ჩანაწერების რაოდენობა:", count)
print("განსხვავებული გრამატიკული კომბინაციები:", len(seen))
