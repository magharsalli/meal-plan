"""Single source of truth for the site content (English strings + structure).

Run:  python tools/content.py   -> writes data/site.json and data/i18n/en.json
French/Arabic live in data/i18n/fr.json and data/i18n/ar.json (same keys).
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = {}  # i18n key -> English text


def t(key, text):
    S[key] = text
    return key


# ---------------------------------------------------------------- ingredients
# id: (aisle, kcal, protein, net carbs, fat, fibre) per 100 g, english name
ING = {
    "fromage_blanc": ("dairy", 46, 7.5, 4, 0.2, 0, "Fromage blanc 0%"),
    "egg": ("dairy", 140, 12.5, 0.5, 10, 0, "Eggs"),
    "cottage": ("dairy", 100, 11, 3, 4.5, 0, "Cottage cheese"),
    "grana": ("dairy", 390, 33, 0, 28, 0, "Grated Grana Padano"),
    "emmental": ("dairy", 380, 28, 0, 30, 0, "Grated emmental"),
    "tofu": ("protein", 125, 13, 1.5, 7.5, 1, "Firm tofu"),
    "tvp": ("protein", 340, 50, 15, 1.5, 17, "Textured soy protein (TVP), dry"),
    "lentil": ("protein", 340, 24, 46, 1.5, 12, "Green lentils, dry"),
    "chickpea": ("protein", 130, 7.5, 17, 2.5, 7, "Chickpeas, canned (drained)"),
    "oats": ("grains", 370, 13, 58, 7, 10, "Rolled oats"),
    "bulgur": ("grains", 350, 12, 64, 1.5, 10, "Bulgur, dry"),
    "pasta": ("grains", 350, 13, 62, 2.5, 8, "Wholewheat pasta, dry"),
    "couscous": ("grains", 355, 12, 68, 1.8, 6, "Semi-wholewheat couscous, dry"),
    "bread": ("grains", 250, 9, 42, 4, 6, "Wholegrain sandwich bread"),
    "brick": ("grains", 300, 8, 62, 1.5, 2, "Brick pastry sheets"),
    "tomato_pulp": ("pantry", 22, 1.1, 3.5, 0.2, 1.2, "Canned diced tomatoes"),
    "tomato_paste": ("pantry", 85, 4.5, 14, 0.4, 4, "Tomato paste"),
    "harissa": ("pantry", 70, 3, 8, 3, 5, "Harissa"),
    "capers": ("pantry", 23, 2.4, 1.7, 0.9, 3, "Capers"),
    "oil": ("pantry", 900, 0, 0, 100, 0, "Olive oil"),
    "walnut": ("pantry", 690, 15, 7, 65, 6.5, "Walnuts"),
    "stock": ("pantry", 250, 10, 30, 10, 0, "Vegetable stock cube"),
    "cumin": ("spices", 375, 18, 34, 22, 10, "Ground cumin"),
    "carvi": ("spices", 330, 20, 12, 15, 38, "Caraway (carvi)"),
    "coriander": ("spices", 300, 12, 13, 18, 42, "Ground coriander"),
    "paprika": ("spices", 280, 14, 20, 13, 35, "Paprika"),
    "ras": ("spices", 300, 12, 30, 12, 30, "Ras el hanout"),
    "mint_dried": ("spices", 280, 20, 20, 6, 40, "Dried mint"),
    "cinnamon": ("spices", 250, 4, 30, 1.2, 53, "Ground cinnamon"),
    "oregano": ("spices", 270, 9, 26, 4, 42, "Dried oregano"),
    "strawberry_frozen": ("frozen", 32, 0.7, 6, 0.3, 2, "Frozen strawberries"),
    "spinach_frozen": ("frozen", 23, 2.9, 1.5, 0.4, 2.2, "Frozen chopped spinach"),
    "couscous_veg_frozen": ("frozen", 30, 1.2, 5, 0.2, 2.3, "Frozen couscous vegetables"),
    "broccoli_frozen": ("frozen", 34, 2.8, 4, 0.4, 2.6, "Frozen broccoli"),
    "cauliflower_frozen": ("frozen", 25, 1.9, 3, 0.3, 2, "Frozen cauliflower florets"),
    "butternut": ("produce", 45, 1, 10, 0.1, 2, "Butternut squash"),
    "carrot": ("produce", 36, 0.8, 6.5, 0.3, 2.7, "Carrots"),
    "turnip": ("produce", 22, 0.8, 3.5, 0.2, 2, "Turnips"),
    "cabbage": ("produce", 28, 1.5, 4, 0.2, 2.5, "Savoy cabbage"),
    "leek": ("frozen", 30, 1.5, 4.5, 0.3, 2.2, "Frozen sliced leeks"),
    "onion": ("produce", 34, 1.2, 6, 0.2, 1.8, "Onions"),
    "lemon": ("produce", 29, 1, 6, 0.3, 2.8, "Lemons"),
    "parsley": ("produce", 36, 3, 4, 0.8, 3.3, "Flat parsley"),
    "garlic": ("produce", 130, 6, 26, 0.5, 2, "Garlic"),
    "clementine": ("produce", 47, 0.9, 10, 0.2, 1.7, "Clementines"),
    "orange": ("produce", 47, 0.9, 9.5, 0.1, 2.2, "Oranges"),
    "pear": ("produce", 57, 0.4, 12, 0.1, 3.1, "Pears"),
    "fennel": ("produce", 25, 1.2, 3, 0.2, 3, "Fennel"),
    "radish": ("produce", 16, 0.7, 2, 0.1, 1.6, "Radishes"),
    "celery": ("produce", 16, 0.7, 2, 0.2, 1.6, "Celery sticks"),
    "tomato": ("produce", 18, 0.9, 3, 0.2, 1.2, "Tomatoes"),
    "pepper": ("produce", 26, 1, 4.5, 0.3, 1.8, "Peppers"),
    "courgette": ("produce", 17, 1.2, 2.2, 0.3, 1, "Courgettes"),
    "aubergine": ("produce", 25, 1, 3, 0.2, 3, "Aubergine"),
    "cucumber": ("produce", 13, 0.6, 2, 0.1, 0.7, "Cucumbers"),
    "cherry_tomato": ("produce", 20, 1, 3.5, 0.2, 1.3, "Cherry tomatoes"),
    "mint_fresh": ("produce", 44, 3.3, 5, 0.7, 6.8, "Fresh mint"),
    "nectarine": ("produce", 44, 1, 9, 0.3, 1.7, "Nectarines / peaches"),
    "apricot": ("produce", 48, 1.4, 9, 0.4, 2, "Apricots"),
    "watermelon": ("produce", 30, 0.6, 7.5, 0.2, 0.4, "Watermelon"),
}
for k, v in ING.items():
    t(f"i.{k}", v[6])
for a, n in {"dairy": "Dairy & eggs", "protein": "Protein", "grains": "Grains & bread", "produce": "Fruit & vegetables",
             "frozen": "Frozen", "pantry": "Pantry", "spices": "Spices"}.items():
    t(f"aisle.{a}", n)

# Super U-only mode: TVP is not sold there -> per gram of TVP use lentils + tofu
SUBS = {"tvp": [["lentil", 0.85], ["tofu", 1.7]]}

# ---------------------------------------------------------------- recipes
R = []


def recipe(id, season, kind, name, desc, ings, steps, uses=(), time=10, batch_portions=None,
           storage=None, steps_superu=None, fresh_only=False, keeps_days=None, freezes=None):
    r = dict(id=id, season=season, kind=kind, ingredients=[list(x) for x in ings], uses=[list(u) for u in uses],
             time=time, name=t(f"r.{id}.name", name), desc=t(f"r.{id}.desc", desc),
             steps=[t(f"r.{id}.s{i+1}", s) for i, s in enumerate(steps)])
    if steps_superu:
        r["steps_superu"] = [t(f"r.{id}.su{i+1}", s) for i, s in enumerate(steps_superu)]
    if batch_portions:
        r["batch_portions"] = batch_portions
    if storage:
        r["storage"] = t(f"r.{id}.storage", storage)
    if keeps_days:
        r["keeps_days"] = keeps_days
    if freezes is not None:
        r["freezes"] = freezes
    r["fresh_only"] = fresh_only
    R.append(r)


# ---- bases (batch components), quantities per portion
recipe("chorba", "winter", "base", "Lentil chorba",
       "Spicy Tunisian lentil and frik soup, the backbone of winter lunches.",
       [("lentil", 85), ("bulgur", 10), ("oil", 3), ("onion", 40), ("carrot", 60), ("celery", 30), ("leek", 20),
        ("tomato_paste", 15), ("harissa", 5), ("cumin", 1), ("coriander", 1), ("garlic", 3), ("stock", 3),
        ("lemon", 10), ("parsley", 5)],
       ["Rinse the lentils.",
        "Dice the onion, carrot, celery and leek. Soften them in the oil for 5 min with the garlic.",
        "Stir in the tomato paste, harissa, cumin and coriander; cook 1 min.",
        "Add lentils, bulgur, crumbled stock cube and 450 ml water per portion. Simmer 30 min, stirring now and then.",
        "Serve with lemon juice and chopped parsley (add these when serving, not before storing)."],
       time=40, keeps_days=4, freezes=True,
       storage="Fridge 4 days, freezer 3 months. Reheat until it bubbles.")
recipe("tvp_mince", "both", "base", "Spicy TVP mince (kefta-style)",
       "Cheap, high-protein soy mince in a harissa-tomato sauce. Goes into bowls and pasta.",
       [("tvp", 60), ("oil", 4), ("onion", 50), ("garlic", 5), ("tomato_pulp", 100), ("tomato_paste", 20),
        ("harissa", 8), ("cumin", 1), ("carvi", 1), ("paprika", 1), ("stock", 3)],
       ["Dissolve the stock cube in boiling water (130 ml per portion) and pour it over the TVP. Leave 10 min.",
        "Fry the chopped onion and garlic in the oil for 4 min.",
        "Add tomato paste, harissa, cumin, carvi and paprika; stir 1 min.",
        "Add the soaked TVP and the diced tomatoes. Cook 10 min until thick and fairly dry."],
       steps_superu=[
        "Simmer the lentils in plenty of water for 20 min, then drain. (No TVP at Super U: lentils + tofu replace it.)",
        "Fry the chopped onion and garlic in the oil for 4 min, then add the crumbled tofu and brown it 5 min.",
        "Add tomato paste, harissa, cumin, carvi and paprika; stir 1 min.",
        "Add the lentils, the diced tomatoes and the stock cube. Cook 10 min until thick."],
       time=25, keeps_days=4, freezes=True, storage="Fridge 4 days, freezer 3 months.")
recipe("omek_houria", "winter", "base", "Omek houria",
       "Tunisian mashed carrot salad with harissa, garlic and caraway. Served cold.",
       [("carrot", 170), ("garlic", 3), ("harissa", 8), ("carvi", 1), ("oil", 3), ("lemon", 10)],
       ["Peel and slice the carrots. Steam or boil them 15 min until very soft.",
        "Drain well and mash roughly with a fork.",
        "Mix in crushed garlic, harissa, carvi, oil and lemon juice. Salt to taste."],
       time=20, keeps_days=4, freezes=True, storage="Fridge 4 days; freezes well.")
recipe("roast_veg", "winter", "base", "Harissa roasted cauliflower & butternut",
       "One oven tray, used in the winter salads.",
       [("cauliflower_frozen", 150), ("butternut", 100), ("harissa", 5), ("cumin", 1)],
       ["Heat the oven to 220 °C. Peel and dice the butternut.",
        "Toss the cauliflower florets (straight from frozen) and butternut with harissa, cumin and a pinch of salt.",
        "Spread on a lined tray and roast 30 min, turning once."],
       time=35, keeps_days=5, freezes=False, storage="Fridge 5 days.")
recipe("markat", "winter", "base", "Markat sabanikh (spinach & chickpea stew)",
       "Tunisian spinach stew with chickpeas and soy, adapted to be lean and quick.",
       [("spinach_frozen", 300), ("chickpea", 130), ("tvp", 30), ("tomato_pulp", 100), ("tomato_paste", 15),
        ("onion", 40), ("oil", 4), ("harissa", 5), ("garlic", 3), ("coriander", 1)],
       ["Soak the TVP in boiling water 10 min.",
        "Fry the onion and garlic in the oil 4 min. Add tomato paste, harissa and coriander.",
        "Add the frozen spinach, diced tomatoes, chickpeas and TVP. Simmer 15 min, uncovered, until thick."],
       steps_superu=[
        "Cook the lentils 20 min and drain (they replace the TVP).",
        "Fry the onion and garlic in the oil 4 min. Add the crumbled tofu, tomato paste, harissa and coriander.",
        "Add the frozen spinach, diced tomatoes, chickpeas and lentils. Simmer 15 min until thick."],
       time=25, keeps_days=4, freezes=True, storage="Fridge 4 days, freezer 3 months.")
recipe("couscous_broth", "winter", "base", "Winter couscous broth",
       "Spicy vegetable and chickpea broth (marqa) for a quick couscous.",
       [("couscous_veg_frozen", 220), ("butternut", 100), ("onion", 30), ("tomato_paste", 15),
        ("harissa", 5), ("ras", 2), ("chickpea", 80), ("oil", 2), ("stock", 3)],
       ["Cut the butternut into large chunks.",
        "Fry the onion in the oil 3 min, add tomato paste, harissa and ras el hanout.",
        "Add the frozen couscous vegetables, butternut, chickpeas, stock cube and 300 ml water per portion. Simmer 25 min."],
       time=35, keeps_days=4, freezes=True, storage="Fridge 4 days, freezer 3 months.")
recipe("tajine_spinach", "winter", "base", "Tajine tunisien with spinach",
       "Baked Tunisian egg-and-cheese 'tajine' (like a thick frittata), lightened with cottage cheese.",
       [("egg", 165), ("cottage", 180), ("spinach_frozen", 200), ("onion", 50), ("parsley", 10),
        ("emmental", 10), ("oil", 3), ("carvi", 1)],
       ["Thaw the spinach (microwave 3 min) and squeeze out the water.",
        "Soften the chopped onion in the oil 4 min.",
        "Beat the eggs with cottage cheese, emmental, parsley, carvi, salt and pepper. Stir in onion and spinach.",
        "Pour into a small oiled dish and bake 25 min at 180 °C (or cook covered in a pan on low heat 12 min)."],
       time=35, keeps_days=4, freezes=True, storage="Fridge 4 days; freezes by the slice.")
recipe("tajine_courgette", "summer", "base", "Tajine tunisien with courgette",
       "The summer version of the baked egg tajine.",
       [("egg", 165), ("cottage", 180), ("courgette", 250), ("onion", 50), ("parsley", 10),
        ("emmental", 10), ("oil", 3), ("carvi", 1)],
       ["Grate the courgette, salt it and squeeze out the water after 5 min.",
        "Soften the chopped onion in the oil 4 min.",
        "Beat the eggs with cottage cheese, emmental, parsley, carvi, salt and pepper. Stir in onion and courgette.",
        "Pour into a small oiled dish and bake 25 min at 180 °C (or cook covered in a pan on low heat 12 min)."],
       time=35, keeps_days=4, freezes=True, storage="Fridge 4 days; freezes by the slice.")
recipe("bulgur", "both", "base", "Bulgur", "Plain bulgur for the bowls.",
       [("bulgur", 50)],
       ["Pour boiling salted water over the bulgur (twice its volume). Cover and leave 15 min. Fluff with a fork."],
       time=15, keeps_days=4, freezes=True, storage="Fridge 4 days, freezer 3 months.")
recipe("tofu_feta", "both", "base", "Tofu 'feta'",
       "Tofu cubes marinated like feta: salty, lemony, herby.",
       [("tofu", 100), ("lemon", 10), ("mint_dried", 0.5), ("oregano", 0.3)],
       ["Pat the tofu dry and cut into small cubes.",
        "Toss with lemon juice, dried mint, oregano, a good pinch of salt and chilli flakes. Keep in a closed box."],
       time=5, keeps_days=5, freezes=False, storage="Fridge 5 days.")
recipe("boiled_egg", "both", "base", "Hard-boiled eggs", "For the salads.",
       [("egg", 55)],
       ["Lower the eggs into boiling water, cook 10 min, cool in cold water. Keep them in their shell."],
       time=12, keeps_days=7, freezes=False, storage="Fridge 7 days in the shell.")
recipe("oat_jar", "both", "base", "Breakfast jar (dry mix)",
       "Pre-portioned oats, walnuts, fruit and cinnamon. Add fromage blanc the night before.",
       [("oats", 30), ("walnut", 8), ("strawberry_frozen", 100), ("cinnamon", 1)],
       ["Put oats, chopped walnuts and cinnamon into a jar. Keep the frozen fruit in the freezer until the evening before."],
       time=2, keeps_days=30, freezes=False, storage="Dry mix keeps for weeks.")
recipe("dip", "both", "base", "Spicy fromage blanc dip",
       "Garlic-cumin-harissa dip for vegetable sticks.",
       [("fromage_blanc", 250), ("garlic", 2), ("cumin", 0.5), ("harissa", 3)],
       ["Mix the fromage blanc with crushed garlic, cumin, harissa and salt. Keep in a closed box."],
       time=3, keeps_days=5, freezes=False, storage="Fridge until the fromage blanc's date (max 5 days once mixed).")
recipe("lentil_salad_base", "summer", "base", "Cooked lentils & bulgur (for the salad)",
       "Lentils cooked al dente with a little bulgur, cooled, for the cold Tunisian lentil salad.",
       [("lentil", 85), ("bulgur", 15)],
       ["Simmer the lentils 20 min in salted water until just tender. Add the bulgur for the last 8 min.",
        "Drain, spread out to cool quickly, then box."],
       time=25, keeps_days=4, freezes=True, storage="Fridge 4 days, freezer 3 months.")
recipe("mechouia", "summer", "base", "Salade mechouia",
       "Grilled pepper, tomato and onion salad, smoky and spicy.",
       [("pepper", 100), ("tomato", 80), ("onion", 20), ("garlic", 3), ("oil", 4), ("carvi", 1), ("coriander", 1),
        ("lemon", 5), ("harissa", 3)],
       ["Grill the peppers, tomatoes, onion and garlic under the oven grill (250 °C) for 25 min, turning once.",
        "Put the peppers in a closed box for 5 min, then peel the peppers and tomatoes roughly.",
        "Chop everything finely and mix with oil, carvi, coriander, lemon and harissa."],
       time=35, keeps_days=4, freezes=True, storage="Fridge 4 days; freezes fine.")
recipe("chakchouka_base", "summer", "base", "Chakchouka sauce",
       "Pepper-tomato-onion stew; eggs and tofu are added when you eat it.",
       [("pepper", 150), ("tomato", 200), ("onion", 50), ("garlic", 5), ("oil", 5), ("harissa", 8), ("carvi", 1)],
       ["Slice the peppers and onion, dice the tomatoes.",
        "Fry onion and garlic in the oil 3 min, add peppers 5 min, then tomatoes, harissa and carvi.",
        "Simmer 15 min until soft and jammy."],
       time=25, keeps_days=4, freezes=True, storage="Fridge 4 days, freezer 3 months.")
recipe("felfel_mahchi", "summer", "base", "Felfel mahchi (stuffed peppers)",
       "Tunisian stuffed peppers with spiced soy and bulgur, baked in tomato sauce.",
       [("pepper", 300), ("tvp", 40), ("bulgur", 25), ("egg", 55), ("tomato_pulp", 100), ("onion", 30),
        ("parsley", 10), ("oil", 5), ("harissa", 5), ("cumin", 1)],
       ["Soak the TVP and the bulgur together in boiling water for 10 min; drain.",
        "Mix with chopped onion, parsley, egg, harissa, cumin and salt.",
        "Cut the tops off the peppers, remove seeds, fill them.",
        "Stand them in a dish with the diced tomatoes and oil, cover with foil and bake 35 min at 190 °C."],
       steps_superu=[
        "Cook the lentils 20 min and drain; soak the bulgur 10 min in boiling water.",
        "Mix lentils, bulgur, crumbled tofu, chopped onion, parsley, egg, harissa, cumin and salt.",
        "Cut the tops off the peppers, remove seeds, fill them.",
        "Stand them in a dish with the diced tomatoes and oil, cover with foil and bake 35 min at 190 °C."],
       time=50, keeps_days=4, freezes=True, storage="Fridge 4 days, freezer 3 months.")

# ---- breakfasts
recipe("bf_jar", "both", "breakfast", "Overnight fromage blanc & oat jar",
       "High-protein breakfast prepared the night before in 1 minute.",
       [("fromage_blanc", 350)], ["The evening before: add the fromage blanc and a handful of frozen fruit to the jar, stir, close, fridge.",
                                  "In the morning: stir and eat."],
       uses=[("oat_jar", 1)], time=1)
recipe("bf_scramble_w", "winter", "breakfast", "Spinach & tomato tofu scramble",
       "Ojja-style scramble: tofu and egg in a spicy tomato-spinach sauce.",
       [("egg", 55), ("tofu", 150), ("bread", 25), ("spinach_frozen", 100), ("tomato_pulp", 100), ("oil", 3),
        ("harissa", 5), ("cumin", 0.5)],
       ["Heat the oil, add spinach, diced tomatoes, harissa and cumin; cook 3 min.",
        "Crumble in the tofu, crack in the egg and stir 2 min until just set.",
        "Eat with the bread."], time=7, fresh_only=True)
recipe("bf_scramble_s", "summer", "breakfast", "Pepper & tomato tofu scramble",
       "Summer version of the ojja-style scramble.",
       [("egg", 55), ("tofu", 150), ("bread", 30), ("pepper", 80), ("tomato", 80), ("oil", 3), ("harissa", 5),
        ("cumin", 0.5)],
       ["Dice the pepper and tomato; cook them in the oil with harissa and cumin 3 min.",
        "Crumble in the tofu, crack in the egg and stir 2 min until just set.",
        "Eat with the bread."], time=7, fresh_only=True)

# ---- lunches
recipe("lu_chorba", "winter", "lunch", "Chorba + carrot-mint fromage blanc",
       "Reheated chorba with a cool, minty fromage blanc side.",
       [("fromage_blanc", 250), ("carrot", 100), ("mint_dried", 0.5)],
       ["Reheat the chorba until boiling; add lemon and parsley.",
        "Grate the carrot into the fromage blanc with dried mint and a pinch of salt."],
       uses=[("chorba", 1)], time=5)
recipe("lu_bowl_w", "winter", "lunch", "Bulgur, spicy mince & omek houria bowl",
       "Bulgur, kefta-style mince and carrot salad with a garlic fromage blanc sauce.",
       [("fromage_blanc", 100), ("garlic", 1), ("lemon", 5)],
       ["Reheat the bulgur and the mince (2 min microwave).",
        "Add the cold omek houria.",
        "Top with fromage blanc mixed with garlic, lemon and salt."],
       uses=[("bulgur", 1), ("tvp_mince", 1), ("omek_houria", 1)], time=4)
recipe("lu_winter_salad", "winter", "lunch", "Warm winter salad",
       "Chickpeas, roasted harissa vegetables, tofu feta and egg.",
       [("chickpea", 160), ("lemon", 15), ("oil", 5), ("harissa", 5), ("parsley", 7)],
       ["Rinse the chickpeas.",
        "Combine with roasted vegetables (warm them 1 min if you like), tofu feta and the sliced egg.",
        "Dress with lemon, oil, harissa, parsley and salt."],
       uses=[("roast_veg", 1), ("tofu_feta", 1), ("boiled_egg", 1)], time=4)
recipe("lu_lentil_salad", "summer", "lunch", "Cold Tunisian lentil salad + cucumber fromage blanc",
       "Lentils and bulgur with tomato, cucumber, herbs and harissa dressing.",
       [("tomato", 100), ("cucumber", 100), ("onion", 20), ("parsley", 10), ("mint_fresh", 3), ("oil", 7),
        ("lemon", 15), ("harissa", 5), ("fromage_blanc", 250)],
       ["Dice tomato, half the cucumber and the onion; chop parsley and mint.",
        "Mix with the lentils, oil, lemon, harissa and salt.",
        "Grate the rest of the cucumber into the fromage blanc with a little mint and salt."],
       uses=[("lentil_salad_base", 1)], time=6)
recipe("lu_bowl_s", "summer", "lunch", "Bulgur, spicy mince & mechouia bowl",
       "Bulgur, kefta-style mince and grilled pepper salad with garlic fromage blanc.",
       [("fromage_blanc", 100), ("garlic", 1), ("lemon", 5)],
       ["Reheat the bulgur and the mince (2 min microwave).",
        "Add the cold mechouia.",
        "Top with fromage blanc mixed with garlic, lemon and salt."],
       uses=[("bulgur", 1), ("tvp_mince", 1), ("mechouia", 1)], time=4)
recipe("lu_salade_tunisienne", "summer", "lunch", "Salade tunisienne",
       "Chickpeas, tomato, cucumber, pepper, tofu feta and egg with capers and harissa.",
       [("chickpea", 160), ("tomato", 120), ("cucumber", 100), ("pepper", 50), ("onion", 20), ("parsley", 10),
        ("capers", 5), ("oil", 5), ("lemon", 15), ("harissa", 5)],
       ["Dice the tomato, cucumber, pepper and onion very small (Tunisian style).",
        "Add the chickpeas, tofu feta, capers, parsley and the egg in quarters.",
        "Dress with lemon, oil, harissa and salt."],
       uses=[("tofu_feta", 1), ("boiled_egg", 1)], time=6)

# ---- snacks
recipe("sn_fruit_w", "winter", "snack", "Fromage blanc & citrus",
       "Fromage blanc with cinnamon and clementines (or an orange or a pear).",
       [("fromage_blanc", 250), ("clementine", 120), ("cinnamon", 0.5)],
       ["Sprinkle cinnamon on the fromage blanc; eat with the fruit."], time=1)
recipe("sn_fruit_s", "summer", "snack", "Fromage blanc & summer fruit",
       "Fromage blanc with a nectarine, 3 apricots or a slice of watermelon.",
       [("fromage_blanc", 250), ("nectarine", 150), ("cinnamon", 0.5)],
       ["Slice the fruit over the fromage blanc."], time=1)
recipe("sn_dip_w", "winter", "snack", "Spicy dip & winter crudités",
       "The batch dip with carrot, fennel and radish sticks.",
       [("carrot", 50), ("fennel", 75), ("radish", 60)],
       ["Cut the vegetables into sticks and dip."], uses=[("dip", 1)], time=3)
recipe("sn_dip_s", "summer", "snack", "Spicy dip & summer crudités",
       "The batch dip with cucumber, pepper and cherry tomatoes.",
       [("cucumber", 70), ("pepper", 50), ("cherry_tomato", 60)],
       ["Cut the vegetables into sticks and dip."], uses=[("dip", 1)], time=3)

# ---- dinners winter
recipe("di_ojja", "winter", "dinner", "Spinach ojja with tofu",
       "Eggs poached in a spicy tomato-spinach sauce with tofu cubes.",
       [("tomato_pulp", 400), ("spinach_frozen", 150), ("onion", 40), ("garlic", 5), ("oil", 5), ("harissa", 10),
        ("carvi", 1), ("egg", 110), ("tofu", 150), ("bread", 20)],
       ["Fry onion and garlic in the oil 3 min, add harissa and carvi.",
        "Add the diced tomatoes and spinach; simmer 5 min.",
        "Add the tofu cubes, make 2 hollows, crack in the eggs, cover and cook 5 min.",
        "Eat with the bread."], time=15, fresh_only=True)
recipe("di_lablabi", "winter", "dinner", "Light lablabi",
       "Tunisia's winter street-food chickpea soup: cumin, garlic, harissa, egg, a little bread.",
       [("chickpea", 220), ("garlic", 5), ("cumin", 2), ("oil", 5), ("egg", 55), ("bread", 20), ("harissa", 5),
        ("capers", 5), ("lemon", 10), ("stock", 3), ("fromage_blanc", 150)],
       ["Simmer the chickpeas 5 min in 400 ml water with crushed garlic, cumin and the stock cube.",
        "Meanwhile boil the egg 6 min (soft).",
        "Tear the bread into the bowl, ladle chickpeas and broth over it.",
        "Top with the egg, oil, harissa, capers, cumin and lemon. Fromage blanc with cumin on the side."],
       time=10, fresh_only=True)
recipe("di_makarouna_w", "winter", "dinner", "Spicy makarouna with broccoli",
       "Wholewheat pasta with the kefta-style mince and broccoli.",
       [("pasta", 50), ("broccoli_frozen", 250), ("grana", 10), ("harissa", 5)],
       ["Boil the pasta; add the broccoli for the last 4 min.",
        "Reheat the mince with the extra harissa and a splash of pasta water.",
        "Toss everything together and top with the cheese."],
       uses=[("tvp_mince", 1)], time=12)
recipe("di_tajine_w", "winter", "dinner", "Spinach tajine tunisien + salad",
       "A thick slice of the baked tajine with a lemony endive salad.",
       [("carrot", 100), ("lemon", 5)],
       ["Reheat the tajine 2 min in the microwave or 5 min in a covered pan.",
        "Serve with grated carrot dressed with lemon, salt and a pinch of carvi."],
       uses=[("tajine_spinach", 1)], time=5)
recipe("di_markat", "winter", "dinner", "Markat sabanikh",
       "Spinach and chickpea stew with a cumin fromage blanc on the side.",
       [("fromage_blanc", 150), ("cumin", 0.5)],
       ["Reheat the stew until bubbling.",
        "Serve with the fromage blanc sprinkled with cumin."],
       uses=[("markat", 1)], time=5)
recipe("di_brik_w", "winter", "dinner", "Oven briks + carrot-orange salad",
       "Two crisp baked briks with egg, tofu and capers, with a Tunisian carrot-orange salad.",
       [("brick", 30), ("egg", 110), ("tofu", 100), ("parsley", 5), ("capers", 5), ("harissa", 5), ("oil", 5),
        ("carrot", 150), ("orange", 60), ("carvi", 0.5), ("lemon", 5), ("fromage_blanc", 150), ("cinnamon", 0.5)],
       ["Heat the oven or air fryer to 200 °C.",
        "On each brick sheet put crumbled tofu, parsley, capers and harissa, make a hollow and crack in an egg.",
        "Fold into a triangle, brush with oil, bake 8-10 min until golden (yolk stays soft).",
        "Salad: grated carrot, orange pieces, carvi, lemon, a pinch of chilli.",
        "Dessert: fromage blanc with cinnamon."], time=15, fresh_only=True)
recipe("di_couscous_w", "winter", "dinner", "Express winter couscous with harissa tofu",
       "Couscous with the winter vegetable broth and browned harissa tofu.",
       [("couscous", 30), ("tofu", 200), ("oil", 3), ("harissa", 5)],
       ["Pour an equal volume of boiling salted water over the couscous; cover 5 min, fluff.",
        "Brown the tofu cubes in the oil with harissa, 5 min.",
        "Reheat the broth; ladle it over the couscous and top with the tofu."],
       uses=[("couscous_broth", 1)], time=10)

# ---- dinners summer
recipe("di_chakchouka", "summer", "dinner", "Chakchouka with tofu & eggs",
       "Summer pepper stew with eggs and tofu cooked in it.",
       [("tofu", 150), ("egg", 110), ("bread", 25)],
       ["Heat the chakchouka sauce in a pan.",
        "Add the tofu cubes, make 2 hollows, crack in the eggs, cover and cook 5 min.",
        "Eat with the bread."], uses=[("chakchouka_base", 1)], time=8)
recipe("di_felfel", "summer", "dinner", "Felfel mahchi + fromage blanc",
       "Stuffed peppers, reheated, with a cool fromage blanc on the side.",
       [("fromage_blanc", 150), ("mint_fresh", 2)],
       ["Reheat the peppers covered (microwave 3 min or oven 10 min).",
        "Serve with fromage blanc and chopped mint."], uses=[("felfel_mahchi", 1)], time=5)
recipe("di_makarouna_s", "summer", "dinner", "Spicy makarouna with courgette",
       "Wholewheat pasta with the kefta-style mince and courgette.",
       [("pasta", 50), ("courgette", 250), ("grana", 10), ("harissa", 5)],
       ["Boil the pasta; add the sliced courgette for the last 3 min.",
        "Reheat the mince with the extra harissa and a splash of pasta water.",
        "Toss everything together and top with the cheese."],
       uses=[("tvp_mince", 1)], time=12)
recipe("di_tajine_s", "summer", "dinner", "Courgette tajine tunisien + tomato salad",
       "A thick slice of the baked tajine with a tomato-onion salad.",
       [("tomato", 150), ("onion", 15), ("lemon", 5)],
       ["Reheat the tajine 2 min in the microwave or 5 min in a covered pan.",
        "Slice the tomato and onion; season with lemon, salt and a pinch of carvi."],
       uses=[("tajine_courgette", 1)], time=5)
recipe("di_kafteji", "summer", "dinner", "Light kafteji",
       "Tunisia's chopped vegetable-and-egg dish, pan-cooked instead of fried, with tofu.",
       [("pepper", 120), ("courgette", 120), ("tomato", 80), ("onion", 30), ("egg", 55), ("tofu", 200), ("oil", 5),
        ("harissa", 10), ("carvi", 1), ("fromage_blanc", 150), ("mint_fresh", 2)],
       ["Dice the pepper, courgette, tomato and onion; cook them in the oil 7 min, covered.",
        "Add harissa, carvi and the crumbled tofu; cook 2 min.",
        "Crack in the egg and scramble 1 min.",
        "Chop everything together on the board (that's the kafteji way). Fromage blanc with mint on the side."], time=12, fresh_only=True)
recipe("di_brik_s", "summer", "dinner", "Oven briks + salade tunisienne",
       "Two crisp baked briks with egg, tofu and capers, with a small chopped salad.",
       [("brick", 30), ("egg", 110), ("tofu", 100), ("parsley", 10), ("capers", 5), ("harissa", 5), ("oil", 5),
        ("tomato", 100), ("cucumber", 80), ("onion", 20), ("lemon", 5), ("fromage_blanc", 200), ("cinnamon", 0.5)],
       ["Heat the oven or air fryer to 200 °C.",
        "On each brick sheet put crumbled tofu, parsley, capers and harissa, make a hollow and crack in an egg.",
        "Fold into a triangle, brush with oil, bake 8-10 min until golden (yolk stays soft).",
        "Salad: dice tomato, cucumber and onion; dress with lemon and salt.",
        "Dessert: fromage blanc with cinnamon."], time=15, fresh_only=True)
recipe("di_couscous_s", "summer", "dinner", "Cold couscous salad with grilled harissa tofu",
       "A Tunisian-style tabbouleh: couscous, chickpeas, tomato, cucumber, mint and grilled tofu.",
       [("couscous", 35), ("chickpea", 120), ("tofu", 200), ("tomato", 120), ("cucumber", 100), ("mint_fresh", 3),
        ("parsley", 10), ("oil", 7), ("lemon", 15), ("harissa", 5)],
       ["Pour an equal volume of boiling salted water over the couscous; cover 5 min, fluff, let cool.",
        "Brown the tofu cubes with harissa in part of the oil, 5 min.",
        "Dice tomato and cucumber; chop the herbs.",
        "Mix everything with chickpeas, the rest of the oil, lemon and salt."], time=12, fresh_only=True)

# clean zero-quantity placeholder
for r in R:
    r["ingredients"] = [x for x in r["ingredients"] if x[1] > 0]

# ---------------------------------------------------------------- plans (Sun..Sat)
PLAN = {
    "winter": [
        ["bf_jar", "lu_chorba", "sn_fruit_w", "di_ojja"],
        ["bf_scramble_w", "lu_bowl_w", "sn_dip_w", "di_lablabi"],
        ["bf_jar", "lu_winter_salad", "sn_fruit_w", "di_makarouna_w"],
        ["bf_scramble_w", "lu_chorba", "sn_dip_w", "di_tajine_w"],
        ["bf_jar", "lu_winter_salad", "sn_fruit_w", "di_markat"],
        ["bf_scramble_w", "lu_bowl_w", "sn_dip_w", "di_brik_w"],
        ["bf_jar", "lu_chorba", "sn_dip_w", "di_couscous_w"],
    ],
    "summer": [
        ["bf_jar", "lu_lentil_salad", "sn_fruit_s", "di_chakchouka"],
        ["bf_scramble_s", "lu_bowl_s", "sn_dip_s", "di_felfel"],
        ["bf_jar", "lu_salade_tunisienne", "sn_fruit_s", "di_makarouna_s"],
        ["bf_scramble_s", "lu_lentil_salad", "sn_dip_s", "di_tajine_s"],
        ["bf_jar", "lu_salade_tunisienne", "sn_fruit_s", "di_kafteji"],
        ["bf_scramble_s", "lu_bowl_s", "sn_dip_s", "di_brik_s"],
        ["bf_jar", "lu_lentil_salad", "sn_dip_s", "di_couscous_s"],
    ],
}
MOVE = ["walk", "walk", "strength", "walk", "walk", "walk", "strength"]
t("move.walk", "20-min brisk walk (within 30 min after the most carb-heavy meal)")
t("move.strength", "Strength session (40 min) + 20-min walk")

# ---------------------------------------------------------------- batch guides
GUIDE = {}


def guide(season, steps):
    out = []
    for i, st in enumerate(steps):
        clock, text = st[0], st[1]
        g = {"clock": clock, "text": t(f"g.{season}.{i+1}", text), "recipes": list(st[2]) if len(st) > 2 else []}
        if len(st) > 3 and st[3]:
            g["text_superu"] = t(f"g.{season}.{i+1}.su", st[3])
        out.append(g)
    GUIDE[season] = out


guide("winter", [
    ("0:00", "Get out: 2 pots, 1 large frying pan, 1 baking tray, 1 small oven dish, boxes and freezer bags with labels. Heat the oven to 220 °C and boil a full kettle."),
    ("0:05", "Pour boiling stock over the TVP and leave it to soak.", ["tvp_mince"],
     "Start the lentils for the mince and the markat: one pot, plenty of water, 20 min."),
    ("0:08", "Peel and dice the butternut (all of it: some goes on the tray, some in the couscous broth). Toss the tray part with the frozen cauliflower, harissa and cumin. Roast 30 min.", ["roast_veg"]),
    ("0:15", "Carrots for omek houria: peel, slice, put on to boil/steam 15 min.", ["omek_houria"]),
    ("0:18", "Chorba: dice onion, carrot, celery, leek; soften in pot 1, add spices, lentils, bulgur, stock and water. Simmer 30 min.", ["chorba"]),
    ("0:25", "TVP mince in the large pan: onion, garlic, spices, then TVP and tomatoes, 10 min. Box it.", ["tvp_mince"],
     "Lentil-tofu mince in the large pan: onion, garlic, crumbled tofu 5 min, spices, then drained lentils and tomatoes, 10 min. Box it."),
    ("0:35", "Drain and mash the carrots with garlic, harissa, carvi, oil and lemon (omek houria). Box it.", ["omek_houria"]),
    ("0:40", "Same pan, no washing needed: markat sabanikh (onion, spices, spinach, tomatoes, chickpeas, soaked TVP), 15 min.", ["markat"],
     "Same pan, no washing needed: markat sabanikh (onion, tofu, spices, spinach, tomatoes, chickpeas, lentils), 15 min."),
    ("0:40", "Take the tray out. Turn the oven down to 180 °C."),
    ("0:45", "Couscous broth in pot 2: onion, tomato paste, harissa, ras el hanout, frozen couscous vegetables, butternut, chickpeas, water. Simmer 25 min.", ["couscous_broth"]),
    ("0:50", "Tajine: squeeze the thawed spinach, beat eggs + cottage cheese + emmental + parsley, pour into the oiled dish, bake 25 min.", ["tajine_spinach"]),
    ("0:55", "Kettle again: bulgur in a bowl, covered, 15 min. Put the eggs on to boil 10 min.", ["bulgur", "boiled_egg"]),
    ("1:05", "Tofu feta, breakfast jars, and the fromage blanc dip.", ["tofu_feta", "oat_jar", "dip"]),
    ("1:15", "Turn off the chorba and broth. Let everything cool (max 2 hours out of the fridge), then portion and label each box with the day."),
    ("1:30", "Fridge: everything eaten Sunday to Wednesday. Freezer: everything for Thursday to Saturday (see the table below). The night before, move the next day's box from freezer to fridge."),
])
guide("summer", [
    ("0:00", "Get out: 2 pots, 1 large frying pan, 1 baking tray, 2 oven dishes, boxes and freezer bags with labels. Turn the oven grill to 250 °C and boil a full kettle."),
    ("0:05", "Mechouia: peppers, tomatoes, onion and garlic under the grill 25 min, turn once.", ["mechouia"]),
    ("0:07", "Pour boiling stock over the TVP for the mince, and boiling water over the TVP + bulgur for the stuffed peppers.", ["tvp_mince", "felfel_mahchi"],
     "Lentils for the mince and the stuffed peppers: one pot, plenty of water, 20 min. Bulgur for the peppers: soak in boiling water."),
    ("0:10", "Lentils for the salad in pot 2: simmer 20 min, add the bulgur for the last 8 min.", ["lentil_salad_base"]),
    ("0:15", "Chakchouka sauce in the large pan: onion, garlic, peppers, tomatoes, harissa, carvi. Simmer 15 min. Box it.", ["chakchouka_base"]),
    ("0:30", "Take out the grilled vegetables, close them in a box 5 min. Oven down to 190 °C.", ["mechouia"]),
    ("0:32", "Stuffed peppers: mix the filling, fill the peppers, into a dish with tomatoes and oil, foil on, bake 35 min.", ["felfel_mahchi"]),
    ("0:35", "Drain the lentils + bulgur, spread on a tray to cool fast.", ["lentil_salad_base"]),
    ("0:38", "TVP mince in the large pan: onion, garlic, spices, then TVP and tomatoes, 10 min.", ["tvp_mince"],
     "Lentil-tofu mince in the large pan: onion, garlic, crumbled tofu 5 min, spices, then lentils and tomatoes, 10 min."),
    ("0:50", "Peel and chop the grilled vegetables; season the mechouia. Box it.", ["mechouia"]),
    ("0:55", "Courgette tajine: grate and squeeze the courgette, beat with eggs + cottage cheese + emmental + parsley; into the oven with the peppers for 25 min.", ["tajine_courgette"]),
    ("1:00", "Kettle: bulgur for the bowls, 15 min covered. Eggs on to boil 10 min.", ["bulgur", "boiled_egg"]),
    ("1:10", "Tofu feta, breakfast jars, and the fromage blanc dip.", ["tofu_feta", "oat_jar", "dip"]),
    ("1:25", "Let everything cool (max 2 hours out of the fridge), portion and label with the day."),
    ("1:40", "Fridge: everything eaten Sunday to Wednesday. Freezer: everything for Thursday to Saturday (see the table below). The night before, move the next day's box from freezer to fridge."),
])

# ---------------------------------------------------------------- UI strings
UI = {
    "site.title": "Tunisian batch-cooking meal plan",
    "site.tagline": "Vegetarian, high-protein, spicy, quick. Winter and summer versions.",
    "nav.home": "Home", "nav.plan": "Meal plan", "nav.recipes": "Recipes", "nav.batch": "Batch cooking",
    "nav.shopping": "Shopping list",
    "season.winter": "Winter", "season.summer": "Summer",
    "src.label": "Tofu & soy from", "src.asian": "Asian market", "src.superu": "Supermarket only",
    "src.help.asian": "Tofu and textured soy (TVP) bought at an Asian or organic shop; everything else at Super U.",
    "src.help.superu": "Everything at Super U. Super U doesn't sell TVP, so lentils + tofu replace it (a little less protein, a few more calories).",
    "batch.toggle": "I batch-cooked on Sunday",
    "batch.on": "Batch version: uses the components you prepared on Sunday.",
    "batch.off": "Cook-from-scratch version: makes everything for this one meal.",
    "batch.fresh_only": "Nothing to prepare ahead for this one: it's quick to make fresh.",
    "r.ingredients": "Ingredients", "r.steps": "Steps", "r.uses": "Uses from your batch",
    "r.portion": "portion", "r.portions": "portions", "r.min": "min", "r.time": "Time",
    "r.per_portion": "Per portion", "r.storage": "Storage", "r.make_first": "First make",
    "r.batch_qty": "Batch quantities", "r.used_in": "Used in", "r.back": "All recipes",
    "kind.base": "Batch components", "kind.breakfast": "Breakfasts", "kind.lunch": "Lunches",
    "kind.snack": "Snacks", "kind.dinner": "Dinners",
    "day.0": "Sunday", "day.1": "Monday", "day.2": "Tuesday", "day.3": "Wednesday", "day.4": "Thursday",
    "day.5": "Friday", "day.6": "Saturday",
    "meal.0": "Breakfast", "meal.1": "Lunch", "meal.2": "Snack", "meal.3": "Dinner",
    "plan.title": "Weekly meal plan", "plan.move": "Movement", "plan.avg": "Weekly average",
    "plan.intro": "Sunday is batch-cooking day. Per-day nutrition is calculated from the recipes (estimates, ±10%).",
    "n.kcal": "kcal", "n.protein": "Protein", "n.carbs": "Net carbs", "n.fat": "Fat", "n.fibre": "Fibre",
    "batch.title": "Sunday batch cooking, step by step",
    "batch.intro": "About 1 h 30 to 1 h 45, mostly waiting time. Tick the steps as you go (saved on this device).",
    "batch.reset": "Reset ticks", "batch.produces": "What you'll have at the end",
    "batch.where": "Where each portion goes", "batch.fridge": "Fridge", "batch.freezer": "Freezer",
    "batch.component": "Component", "batch.days": "Eaten on",
    "shop.title": "Shopping list", "shop.week": "Week",
    "shop.intro": "Prices from Super U Paris Clichy (coursesu.com), stored once on {date}. Pantry items, spices and frozen packs last several weeks, so they only appear in the weeks you need to restock. Fresh items are bought every week.",
    "shop.total": "Total this week", "shop.avg": "Average per week over {n} weeks",
    "shop.need": "Needed this week", "shop.buy": "Buy", "shop.price": "Price", "shop.stock": "Still in stock — nothing to buy",
    "shop.estimated": "estimated price", "shop.other_shop": "not at Super U",
    "shop.pack": "pack", "shop.lasts": "lasts ~{n} weeks", "shop.print": "Print",
    "shop.cycle": "The list repeats in a {n}-week cycle: week 1 is the big first shop.",
    "home.targets": "Daily targets", "home.targets.text": "About 1,700 kcal and 135-140 g protein a day, low-glycaemic carbs (≈150-165 g net), 40 g+ fibre, eggs capped at ~14 a week.",
    "home.how": "How it works",
    "home.how.1": "Sunday: follow the batch-cooking guide (≈1 h 45).",
    "home.how.2": "Weekdays: breakfasts and lunches take 1-6 minutes, dinners 5-15.",
    "home.how.3": "Each recipe has a switch: with your Sunday batch, or cooked from scratch.",
    "home.how.4": "Use the buttons at the top to switch season, language and where you buy tofu/soy.",
    "home.move": "Movement", "home.move.text": "A 20-minute brisk walk every day, right after the most carb-heavy meal, plus two 40-minute home strength sessions (Tuesday and Saturday).",
    "home.safety": "Food safety", "home.safety.text": "Cooked legumes, grains and soy keep 3-4 days in the fridge. Anything eaten from Thursday on is frozen on Sunday and moved to the fridge the night before.",
    "home.gaps": "Nutrients to watch", "home.gaps.text": "Vitamin D (October-March), vitamin B12 (borderline from dairy and eggs), long-chain omega-3. Iron absorbs better with lemon/peppers and without tea at meals.",
    "home.disclaimer": "Nutrition values are estimates from standard food tables. This is not medical advice.",
    "footer.prices": "Prices scraped once from coursesu.com on {date}; they will drift.",
    "batch.cupboard": "Cupboard (dry mix)",
    "batch.midweek": "Doesn't keep that long and doesn't freeze: make this portion on Wednesday evening (3 min).",
    "legend.batch": "from the Sunday batch (fridge)",
    "legend.freezer": "from the freezer: move it to the fridge the night before",
    "legend.fresh": "made fresh",
}
for k, v in UI.items():
    t(k, v)


# ---------------------------------------------------------------- piece counts
# ingredient: (average grams per piece, (en one, en other), (fr one, fr other), (ar unit, ar item))
AR_UNITS = {"hab": ("حبة", "حبتا", "حبات", "حبة"), "fass": ("فص", "فصا", "فصوص", "فصًا"),
            "ud": ("عود", "عودا", "أعواد", "عودًا"), "shariha": ("شريحة", "شريحتا", "شرائح", "شريحة")}
PIECES = {
    "walnut": (4, ("walnut", "walnuts"), ("noix", "noix"), ("hab", "جوز")),
    "carrot": (90, ("carrot", "carrots"), ("carotte", "carottes"), ("hab", "جزر")),
    "onion": (110, ("onion", "onions"), ("oignon", "oignons"), ("hab", "بصل")),
    "garlic": (3.5, ("garlic clove", "garlic cloves"), ("gousse d'ail", "gousses d'ail"), ("fass", "ثوم")),
    "lemon": (30, ("lemon (juice)", "lemons (juice)"), ("citron (jus)", "citrons (jus)"), ("hab", "ليمون (العصير)")),
    "clementine": (70, ("clementine", "clementines"), ("clémentine", "clémentines"), ("hab", "كليمنتين")),
    "orange": (150, ("orange", "oranges"), ("orange", "oranges"), ("hab", "برتقال")),
    "pear": (170, ("pear", "pears"), ("poire", "poires"), ("hab", "إجاص")),
    "fennel": (250, ("fennel bulb", "fennel bulbs"), ("bulbe de fenouil", "bulbes de fenouil"), ("hab", "بسباس")),
    "radish": (12, ("radish", "radishes"), ("radis", "radis"), ("hab", "فجل")),
    "celery": (40, ("celery stick", "celery sticks"), ("branche de céleri", "branches de céleri"), ("ud", "كرافس")),
    "tomato": (120, ("tomato", "tomatoes"), ("tomate", "tomates"), ("hab", "طماطم")),
    "pepper": (150, ("pepper", "peppers"), ("poivron", "poivrons"), ("hab", "فلفل")),
    "courgette": (250, ("courgette", "courgettes"), ("courgette", "courgettes"), ("hab", "كوسة")),
    "aubergine": (350, ("aubergine", "aubergines"), ("aubergine", "aubergines"), ("hab", "باذنجان")),
    "cucumber": (300, ("cucumber", "cucumbers"), ("concombre", "concombres"), ("hab", "خيار")),
    "cherry_tomato": (12, ("cherry tomato", "cherry tomatoes"), ("tomate cerise", "tomates cerises"), ("hab", "طماطم كرزية")),
    "nectarine": (140, ("nectarine", "nectarines"), ("nectarine", "nectarines"), ("hab", "نكتارين")),
    "apricot": (40, ("apricot", "apricots"), ("abricot", "abricots"), ("hab", "مشمش")),
    "watermelon": (250, ("slice of watermelon", "slices of watermelon"), ("tranche de pastèque", "tranches de pastèque"), ("shariha", "دلاع")),
    "butternut": (1200, ("butternut squash", "butternut squashes"), ("courge butternut", "courges butternut"), ("hab", "قرع")),
    "turnip": (150, ("turnip", "turnips"), ("navet", "navets"), ("hab", "لفت")),
    "strawberry_frozen": (12, ("strawberry", "strawberries"), ("fraise", "fraises"), ("hab", "فراولة")),
}
# how each item can sensibly be split (denominators); default halves/thirds/quarters
DIVIDE = {"radish": [1], "cherry_tomato": [1], "strawberry_frozen": [1], "garlic": [2],
          "walnut": [2], "clementine": [2], "apricot": [2], "nectarine": [2], "pear": [2], "watermelon": [2],
          "butternut": [2, 3, 4, 6, 8], "cucumber": [2, 3, 4, 6], "courgette": [2, 3, 4, 6], "aubergine": [2, 3, 4, 6]}
EXTRA = {"fr": {}, "ar": {}}
for k, (g, en, fr, ar) in PIECES.items():
    t(f"pc.{k}.one", en[0]); t(f"pc.{k}.other", en[1])
    EXTRA["fr"][f"pc.{k}.one"] = fr[0]; EXTRA["fr"][f"pc.{k}.other"] = fr[1]
    u = AR_UNITS[ar[0]]
    for form, word in zip(("one", "two", "few", "many"), u):
        EXTRA["ar"][f"pc.{k}.{form}"] = f"{word} {ar[1]}"

EXTRA["fr"]["src.superu"] = "Supermarché uniquement"
EXTRA["ar"]["src.superu"] = "السوبرماركت فقط"

# ---------------------------------------------------------------- write
os.makedirs(os.path.join(ROOT, "data", "i18n"), exist_ok=True)
site = {
    "ingredients": {k: {"aisle": v[0], "kcal": v[1], "p": v[2], "c": v[3], "f": v[4], "fib": v[5]} for k, v in ING.items()},
    "subs_superu": SUBS,
    "recipes": R,
    "plan": PLAN,
    "move": MOVE,
    "guide": GUIDE,
    "pieces": {k: [v[0], DIVIDE.get(k, [2, 3, 4])] for k, v in PIECES.items()},
}
json.dump(site, open(os.path.join(ROOT, "data", "site.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(S, open(os.path.join(ROOT, "data", "i18n", "en.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for lang, extra in EXTRA.items():  # hand-written piece names merged into the translated files
    p = os.path.join(ROOT, "data", "i18n", lang + ".json")
    d = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    d.update(extra)
    json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(R), "recipes,", len(S), "strings")
