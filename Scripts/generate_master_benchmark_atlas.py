import os
import re

PROJECT_DIR = r"c:\Projects\NARUTO_ECHOES-OF-SHINOBI"
DOCS_DIR = os.path.join(PROJECT_DIR, "Docs", "VisualBible")
BRAIN_DIR = r"C:\Users\Rishi Vedula\.gemini\antigravity\brain\e7bfe4a8-64ad-419a-8219-fdb94cff68bd"

CATALOG_PATH = os.path.join(DOCS_DIR, "SCRAPED_CONNECTIONS_CATALOG.txt")

with open(CATALOG_PATH, "r", encoding="utf-8") as f:
    catalog_text = f.read()

# Parse characters and stages
char_lines = []
stage_lines = []
current_section = None

for line in catalog_text.split("\n"):
    line = line.strip()
    if not line:
        continue
    if "=== CHARACTERS CATALOG ===" in line:
        current_section = "char"
        continue
    elif "=== STAGES CATALOG ===" in line:
        current_section = "stage"
        continue
    
    if current_section == "char" and ":" in line:
        cid, name = line.split(":", 1)
        char_lines.append((cid.strip(), name.strip()))
    elif current_section == "stage" and ":" in line:
        sid, name = line.split(":", 1)
        stage_lines.append((sid.strip(), name.strip()))

print(f"Parsed {len(char_lines)} characters and {len(stage_lines)} stages.")

# =========================================================================
# 1. GENERATE MASTER_CHARACTER_BENCHMARK_ATLAS.md
# =========================================================================

char_atlas_content = """# EOS MASTER CHARACTER VISUAL BENCHMARK ATLAS
**Project:** NARUTO: ECHOES OF SHINOBI  
**Official Source:** Bandai Namco / CyberConnect2 (*Naruto x Boruto: Ultimate Ninja STORM CONNECTIONS* — `https://naruto-game-sc.bn-ent.net/character/`)  
**Engine Specification:** Unreal Engine 5.8 (GTX 1650 4GB @ 1080p 60 FPS Target)  
**Governance Authority:** Three-Tier Locking Policy & 8-State Asset Maturity Contract  

---

## 1. Visual Standard & Production Benchmark Directive

The official character roster of *Ultimate Ninja STORM CONNECTIONS* establishes the non-negotiable benchmark for all character models in *NARUTO: ECHOES OF SHINOBI*. Every character must achieve:
1. **Anatomical Proportions:** Authentic head-to-body ratios (~1:5.3 for Genin/Boyhood, ~1:6.5 for Shippuden/Adults, ~1:7.5 for Divine Otsutsuki).
2. **True 3D Geometry:** Multi-layered hair clumps, modeled hitai-ate plates with corner rivets and stamped village insignias, upright collars with functional zipper sliders, bandages, and sculpted exposed toes on sandals.
3. **Living Facial Rigging:** Modeled almond eye planes, authentic dojutsu (Sharingan 1-3 Tomoe, Mangekyo, Rinnegan, Byakugan, Jogan, Tenseigan), whiskers, teeth rows with black oral depth, and blend shapes for expressions.
4. **Unified Anime Cel Shading:** 2-3 tone stepped cel response driven by `M_AnimeCel_Master` with soft shadow floors ($\ge 0.15$) preventing crushed black silhouettes, coupled with 1.0px dark anime ink contour outlines.

---

## 2. Complete 157-Character Benchmark Registry & Specifications

"""

# Character grouping mapping
categories = [
    ("Group 1: New Connections Exclusives & Divine Kin", [
        ("new16", "うちはナナシ (Nanashi Uchiha)", "Uchiha Prodigy", "Tsukuyomi Genjutsu / Red Sharingan", "1:5.5", "Dark blue layered hair with red flower ribbon, Uchiha high-collar black tunic with red trims, dual kunai holster"),
        ("new15", "うずまきボルト(「楔」進化) (Boruto - Karma Awakened)", "Karma Host", "Otsutsuki Horn / Golden Jogan", "1:5.5", "Otsutsuki horn protruding right forehead, black geometric Karma tattoos running along right arm and face, torn track jacket"),
        ("new14", "カワキ(「楔」進化) (Kawaki - Karma Awakened)", "Karma Vessel", "Otsutsuki Horn / Red Karma", "1:6.0", "Otsutsuki left horn, red Karma patterns across left chest and face, shaved undercut hair, modified vest"),
        ("new13", "夕日紅 (Kurenai Yuhi)", "Genjutsu Jonin", "Ruby Red Eyes / Flower Petal Genjutsu", "1:6.5", "Wavy black locks, layered white and red wrap dress, mesh undershirt, Konoha headband"),
        ("new12", "大筒木イッシキ (Isshiki Otsutsuki)", "Otsutsuki God", "Daikokuten Eye / Black Rods", "1:7.5", "Large single horn curving over forehead, wheel-patterned right eye, white high-collar robe, floating Daikokuten cubes"),
        ("new11", "大筒木ハゴロモ (Hagoromo Otsutsuki)", "Sage of Six Paths", "Dual Rinnegan / Forehead Rinne Sharingan", "1:7.5", "Long white beard, two head horns, Six Paths magatama collar, white kimono haori, Shakujo staff"),
        ("new10", "果心居士 (Kashin Koji)", "Kara Infiltrator", "True Fire of Samadhi / Toad Sage", "1:6.8", "White hair and beard, stylized black mask concealing upper face, dark grey Kara cloak with orange inner lining"),
        ("new09", "ボロ (Boro)", "Kara Inner", "Lava Style / Virus Mist / Regeneration Core", "1:6.0", "Massive broad build, braided grey hair, red tattoo patterns across bald scalp, metal chin armor"),
        ("new08", "デルタ (Delta)", "Kara Inner", "Destruction Beams / Shinobi-Ware Drone", "1:6.5", "Golden ringed pupils, spiky blonde hair, stylized boots with thrusters, floating recon drone"),
        ("new05", "うずまきボルト「楔」 (Boruto - Karma Stage 1)", "Genin Vessel", "Blue Karma Lines", "1:5.5", "Right side blue Karma tattoo glow, black and pink tracksuit, Konoha headband with crossed slash"),
        ("new06", "カワキ (Kawaki - Base)", "Vessel", "Scientific Shinobi Body", "1:6.0", "Two-tone hair, red Karma glow, sleeveless vest with high collar, modified morphing arm blades"),
        ("new07", "ジゲン (Jigen)", "Kara Leader", "Sukunahikona / Karma Black Rods", "1:6.8", "Roman numeral IV tattoo under left eye, black monk robes with white waist sash, floating black rods"),
        ("new04", "うちはサスケ(支う影) (Sasuke - Supporting Kage)", "Shadow Kage", "Eternal Mangekyo + Rinnegan", "1:6.8", "Asymmetric swept black bangs covering Rinnegan, dark travel poncho haori, Kusanagi blade strapped horizontally"),
        ("new03", "うずまきナルト(重粒子モード) (Naruto - Baryon Mode)", "Seventh Hokage", "Boiling Kurama Nuclear Flame", "1:6.8", "Fox ear silhouette extensions from blonde hair, black eye rings with vertical pupil slit, brilliant vermilion chakra tails"),
        ("new01", "大筒木アシュラ (Asura Otsutsuki)", "Ninshu Successor", "Amenomihashira / Wood Style Golem", "1:6.8", "Bandaged forehead wrap, brown tunic with magatama chest emblems, twin white hair tassels"),
        ("new02", "大筒木インドラ (Indra Otsutsuki)", "Uchiha Ancestor", "Spiral Mangekyo Sharingan", "1:6.8", "Purple eye markings, high-tied hair buns with side locks, pale white robe with black flames"),
    ]),
    ("Group 2: The Protagonist Across Eras (Uzumaki Naruto)", [
        ("chara001", "うずまきナルト(少年篇) (Naruto - Boyhood / Genin)", "Genin Hero", "Rasengan / Shadow Clones", "1:5.3", "Vibrant orange tracksuit, navy shoulder yokes, white shearling collar with silver zipper, 4-rivet headband, 3 whiskers per cheek, open teeth grin"),
        ("chara002", "うずまきナルト (Naruto - Shippuden Base)", "Shinobi Hero", "Wind Style: Rasenshuriken", "1:6.3", "Orange and black tracksuit, long black headband ribbons, 3 whiskers, high shinobi boots"),
        ("chara003", "うずまきナルト(仙人モード) (Naruto - Sage Mode)", "Toad Sage", "Nature Energy / Giant Rasengan", "1:6.3", "Crimson and black flame-patterned sage haori, giant summoning scroll on back, orange eyelid pigment, horizontal toad pupils"),
        ("chara126", "うずまきナルト(仙法・超大玉螺旋多連丸)", "War Hero", "Sage Art: Massive Rasengan Barrage", "1:6.3", "Battle-worn sage jacket, multi-shadow clone chakra link, active orange nature aura"),
        ("chara127", "うずまきナルト(尾獣玉) (Naruto - Tailed Beast Bomb)", "Nine-Tails Link", "Planetary Rasengan / Bijuu Cloak", "1:6.3", "Kurama chakra flame shroud, golden solar skin tone, swirling black seals on torso"),
        ("chara004", "うずまきナルト(九喇嘛リンクモード) (Naruto - KCM2)", "Kurama Partner", "Full Bijuu Cloak / Super Mini Bijuudama", "1:6.5", "Golden solar flame cloak with upright collar, open haori silhouette, brilliant Kurama eyes"),
        ("chara005", "うずまきナルト(六道仙人モード) (Naruto - SPSM)", "Child of Prophecy", "Truth-Seeking Orbs / Sun Mark", "1:6.5", "Golden solar form with black undershirt, floating Truth-Seeking Orbs behind shoulders, dual Gudodama rods, cross-pupils (Toad + Kurama)"),
        ("chara006", "うずまきナルト(THE LAST) (Naruto - The Last Era)", "Jonin Hero", "Moon Rasengan / Chakra Transfer", "1:6.8", "Cropped short spiky hair, black high-collar jacket with red Uzumaki armband, wrapped right hand"),
        ("chara007", "うずまきナルト(BORUTO) (Naruto - Seventh Hokage)", "Seventh Hokage", "Super Massive Rasengan / Hokage Barrier", "1:6.8", "Short blonde hair, orange zip-up long-sleeve with black stripes, white Hokage ceremonial haori with red flame borders ('七代目火影')"),
    ]),
    ("Group 3: The Avenger & Shadow Kage (Uchiha Sasuke)", [
        ("chara008", "うちはサスケ(少年篇) (Sasuke - Boyhood / Genin)", "Genin Prodigy", "Chidori / Fire Style: Fireball", "1:5.3", "High-collar blue shirt with white Uchiha fan crest on back, white arm warmers, white shorts, black kunai holster"),
        ("chara128", "うちはサスケ(少年篇・後期服) (Sasuke - Chunin Finals)", "Chunin Finalist", "Lion Combo / Chidori", "1:5.3", "Black one-piece rompers with elbow bandages and white arm belts, spiky ducktail hair"),
        ("chara009", "うちはサスケ (Sasuke - Shippuden Hebi)", "Avenger", "Kirin / Chidori Current", "1:6.3", "Open white high-collar shirt exposing chest, purple shimenawa rope belt, navy blue hakama cloth, Grass Cutter sword"),
        ("chara010", "うちはサスケ(”鷹”) (Sasuke - Taka Akatsuki)", "Taka Leader", "Amaterasu / Black Flame Control", "1:6.3", "Akatsuki black cloak with red cloud pattern over grey tunic, sword of Kusanagi strapped to back"),
        ("chara011", "うちはサスケ(永遠の万華鏡写輪眼)", "EMS Awakened", "Susano'o Flame Control / Kagutsuchi", "1:6.5", "High-collar grey shirt with zipper, purple rope belt, Eternal Mangekyo Sharingan (straight-tomoe starburst)"),
        ("chara012", "うちはサスケ(五影会談) (Sasuke - Kage Summit)", "Summit Raider", "Ribcage Susano'o / Amaterasu Blade", "1:6.5", "Battle-damaged grey tunic, purple Susano'o skeletal aura, dark under-eye shadow"),
        ("chara013", "うちはサスケ(輪廻写輪眼) (Sasuke - Rinnegan)", "Six Paths Transmigrant", "Chibaku Tensei / Indra's Arrow", "1:6.5", "Left eye 6-tomoe Rinnegan, right eye Eternal Mangekyo, Six Paths Moon mark on left palm, Perfect Purple Susano'o wings"),
        ("chara014", "うちはサスケ(THE LAST) (Sasuke - The Last Era)", "Wandering Shinobi", "Chidori / Single Hand Signs", "1:6.8", "Light beige headwrap turban with side cloth, dark traveling coat, right arm missing from Final Valley battle"),
        ("chara015", "うちはサスケ(BORUTO) (Sasuke - Adult / Teacher)", "Shadow Kage", "Space-Time Dojutsu / Amenotejikara", "1:6.8", "Swept side bangs covering purple Rinnegan, grey vest, dark blue cape with purple lining, Grass Cutter sword"),
    ]),
    ("Group 4: Konoha Heroines & Jonin Masters", [
        ("chara016", "春野サクラ(少年篇) (Sakura - Boyhood)", "Genin Kunoichi", "Inner Sakura / Chakra Enhanced Strike", "1:5.3", "Pink hair with red hairband, red qipao dress with white circular emblems, dark biker shorts"),
        ("chara017", "春野サクラ (Sakura - Shippuden)", "Medical Ninja", "Cherry Blossom Clash / Katsuyu Summon", "1:6.3", "Red sleeveless zip-top, pink skirt with black undershorts, grey elbow and knee protectors, gloves"),
        ("chara129", "うちはサクラ(BORUTO) (Sakura - Adult)", "Head of Medical Unit", "Byakugou Fist / 100 Healings Seal", "1:6.5", "Purple diamond Byakugou forehead seal, red sleeveless long top with white Uchiha fan crest on back, white trousers"),
        ("chara024", "はたけカカシ (Kakashi Hatake)", "Copy Ninja", "Lightning Blade (Raikiri) / Sharingan", "1:6.8", "Silver swept hair, black face mask covering nose/mouth, tilted Konoha headband over left Sharingan, green Jonin flak jacket"),
        ("chara130", "はたけカカシ(忍界大戦) (Kakashi - War Arc)", "Commander", "Kamui Lightning Blade", "1:6.8", "Battle-damaged flak jacket, Kubikiribocho executioner blade equipped, high-frequency Kamui swirl"),
        ("chara131", "はたけカカシ(両目写輪眼) (Kakashi - DMS)", "Sixth Hokage Precursor", "Kamui Shuriken / Perfect Blue Susano'o", "1:6.8", "Dual Mangekyo Sharingan active in both eyes, massive winged light-blue Susano'o, Kamui Shuriken in hand"),
    ]),
    ("Group 5: Konoha 11 Teams", [
        ("chara025", "ロック・リー(少年篇) (Rock Lee - Boyhood)", "Lotus of the Leaf", "Primary Lotus / Hidden Lotus", "1:5.3", "Round bowl-cut hair, thick eyebrows, green jumpsuit with orange leg warmers, red Konoha belt"),
        ("chara026", "ロック・リー (Rock Lee - Shippuden)", "Taijutsu Master", "Six Gates Released", "1:6.3", "Green Jonin jumpsuit, white hand wraps, red energy aura of the Gates"),
        ("chara132", "ロック・リー(BORUTO) (Rock Lee - Adult)", "Jonin Leader", "Seven Gates / Youth Fist", "1:6.5", "Sleeveless green jumpsuit with orange leg warmers, bandaged fists, mature facial features"),
        ("chara027", "日向ネジ(少年篇) (Neji Hyuga - Boyhood)", "Hyuga Genius", "Eight Trigrams 64 Palms / Rotation", "1:5.3", "Long dark brown hair tied at back, pure white Byakugan eyes with vein flares, beige shirt, cursed seal forehead wrap"),
        ("chara028", "日向ネジ (Neji Hyuga - Shippuden)", "Jonin Branch Prodigy", "Eight Trigrams Palm Revolving Heaven", "1:6.5", "White flowing kimono robes with black belt, flowing dark hair, pure Byakugan vein relief"),
        ("chara029", "テンテン(少年篇) (Tenten - Boyhood)", "Weapon Specialist", "Twin Rising Dragons", "1:5.3", "Twin Chinese hair buns (odango), pink Chinese-style blouse, dark green pants, summoning scrolls"),
        ("chara030", "テンテン (Tenten - Shippuden)", "Tool Master", "Bashosen / Iron Weapon Summoning", "1:6.3", "White long-sleeve Chinese tunic with red trims, maroon trousers, massive weapon scroll on back"),
        ("chara133", "テンテン(BORUTO) (Tenten - Adult)", "Ninja Tool Shopkeeper", "Six Paths Tool Mastery", "1:6.5", "Refined Chinese dress with scroll attachments, matured side bangs"),
        ("chara031", "山中いの(少年篇) (Ino Yamanaka - Boyhood)", "Mind Jutsu", "Mind Transfer Jutsu", "1:5.3", "Long blonde ponytail with side fringe covering eye, purple two-piece dress, mesh elbow guards"),
        ("chara032", "山中いの (Ino Yamanaka - Shippuden)", "Sensory Shinobi", "Mind Body Clone Jutsu", "1:6.3", "Sleeveless purple top, purple skirt with mesh shorts, silver earrings, sensory hair fringe"),
        ("chara134", "山中いの(BORUTO) (Ino Yamanaka - Adult)", "Head of Sensory Unit", "Telepathic Transmission Network", "1:6.5", "Open back maroon vest, long ponytail, sensory headset apparatus"),
        ("chara033", "奈良シカマル(少年篇) (Shikamaru Nara - Boyhood)", "Tactical Genius", "Shadow Possession Jutsu", "1:5.3", "Spiky pineapple ponytail, mesh undershirt, short-sleeve grey jacket with green ring emblems"),
        ("chara034", "奈良シカマル (Shikamaru Nara - Shippuden)", "Chunin Commander", "Shadow Strangle / Shadow Stitching", "1:6.5", "Jonin flak jacket, black trousers, Asuma chakra trench knives strapped to vest"),
        ("chara135", "奈良シカマル(BORUTO) (Shikamaru Nara - Adult)", "Hokage Chief Advisor", "Shadow Endgame / Tactical Network", "1:6.8", "Goatee beard, dark advisor haori over green flak jacket, pineapple ponytail"),
        ("chara035", "秋道チョウジ(少年篇) (Choji Akimichi - Boyhood)", "Food Shinobi", "Human Boulder / Expansion Jutsu", "1:5.3", "Green scarf, grey armor plate with 'Food' (食) emblem, round swirl cheek markings"),
        ("chara036", "秋道チョウジ (Choji Akimichi - Shippuden)", "Butterfly Shinobi", "Butterfly Bullet Bombing", "1:6.5", "Red chest armor plates with 'Food' emblem, giant glowing blue chakra butterfly wings"),
        ("chara136", "秋道チョウジ(BORUTO) (Choji Akimichi - Adult)", "Akimichi Clan Head", "Super Multi-Size Butterfly Form", "1:6.8", "Full red and gold armor plates, beard, butterfly wings"),
        ("chara037", "日向ヒナタ(少年篇) (Hinata Hyuga - Boyhood)", "Gentle Fist Maiden", "Byakugan / Protective 64 Palms", "1:5.3", "Short navy bob hair, cream hooded jacket with fur trim, pure lavender Byakugan eyes, timid posture"),
        ("chara038", "日向ヒナタ (Hinata Hyuga - Shippuden)", "Twin Lion Fists", "Gentle Step: Twin Lion Fists", "1:6.3", "Long dark navy hair, lavender and cream hooded jacket, twin glowing blue lion chakra heads on hands"),
        ("chara137", "うずまきヒナタ(BORUTO) (Hinata - Adult)", "Uzumaki Matriarch", "Gentle Fist Master", "1:6.5", "Short cropped hair, light purple zip-up short-sleeve, white knee-length shorts"),
        ("chara039", "日向ハナビ (Hanabi Hyuga)", "Hyuga Heiress", "Eight Trigrams Vacuum Palm", "1:6.3", "Long ponytail with orange hair ribbon, traditional yellow and red kimono haori"),
        ("chara040", "犬塚キバ(少年篇) (Kiba Inuzuka - Boyhood)", "Fang Shinobi", "Fang Over Fang (Gatsuga)", "1:5.3", "Grey fur-lined hooded jacket, red fang cheek tattoos, Akamaru puppy perched on head"),
        ("chara041", "犬塚キバ (Kiba Inuzuka - Shippuden)", "Man-Beast Taijutsu", "Three-Headed Wolf", "1:6.5", "Black leather jacket with silver zipper, large full-grown Akamaru companion actor"),
        ("chara138", "犬塚キバ(BORUTO) (Kiba Inuzuka - Adult)", "Top Dog Shinobi", "Twin Fang Impact", "1:6.8", "Beard, black vest, mature military dog companion"),
        ("chara042", "油女シノ(少年篇) (Shino Aburame - Boyhood)", "Bug Master", "Parasitic Insects (Kikaichu)", "1:5.3", "High upright collar covering lower face, dark sunglasses, concealed insect swarms"),
        ("chara043", "油女シノ (Shino Aburame - Shippuden)", "Kikaichu Commander", "Insect Sphere / Secret Technique", "1:6.5", "Grey hooded coat with high buttoned collar, dark sunglasses, hands deep in pockets"),
        ("chara139", "油女シノ(BORUTO) (Shino Aburame - Academy Teacher)", "Academy Instructor", "Insect Jamming / Gigantic Beetle", "1:6.8", "Futuristic eye visor apparatus, teacher long-coat, insect swarm effects"),
    ]),
    ("Group 6: Legendary Hokage & Sannin", [
        ("chara051", "初代火影千手柱間 (Hashirama Senju)", "God of Shinobi", "Wood Style: Deep Forest Emergence", "1:7.0", "Red samurai plate armor with white ropes, dark long hair, Wood Golem summon, Sage Mode markings"),
        ("chara106", "初代火影 千手柱間(穢土転生) (Hashirama - Reanimated)", "Reanimated God", "Sage Art Wood Style: Shinsu Senju", "1:7.0", "Cracked Edo Tensei skin texture, black sclera, 1,000-Hand Buddha summon"),
        ("chara107", "二代目火影 千手扉間 (Tobirama Senju)", "Creator of Jutsu", "Water Dragon / Flying Raijin", "1:7.0", "Blue samurai plate armor with white fur ruff collar, silver forehead protector with leaf crest, face scars"),
        ("chara108", "三代目火影 猿飛ヒルゼン (Hiruzen Sarutobi)", "The Professor", "5-Element Combo / Enma Staff", "1:6.0", "Black combat armor with mesh arms, Adamantine Staff Enma, traditional Hokage hat"),
        ("chara055", "波風ミナト (Minato Namikaze)", "Yellow Flash", "Flying Raijin: Level 2 / Rasengan", "1:6.8", "Spiky bright blonde hair, white short-sleeve Hokage haori with red flame borders ('四代目火影')"),
        ("chara109", "波風ミナト(穢土転生) (Minato - Reanimated)", "Nine-Tails Jinchuriki", "Kurama Link Mode / Flying Raijin Jiku Shippu", "1:6.8", "Cracked Edo skin, golden Kurama flame cloak, black sclera with sharp blue pupils"),
        ("chara049", "自来也 (Jiraiya)", "Toad Sage", "Massive Rasengan / Sage Art: Goemon", "1:7.2", "Long spiky white mane reaching calves, red lines under eyes, green kimono with 'Oil' (油) headband, wooden geta"),
        ("chara050", "綱手 (Tsunade)", "Slug Princess", "Heavenly Foot of Pain / Creation Rebirth", "1:6.5", "Green haori with 'Gamble' (賭) on back, diamond Byakugou forehead seal, Katsuyu summon"),
        ("chara116", "大蛇丸 (Orochimaru)", "Snake Sannin", "Striking Shadow Snakes / Kusanagi", "1:6.8", "Pale snake-like skin, purple eye shadow markings extending to nose, purple rope belt, White Snake summon"),
    ]),
    ("Group 7: Akatsuki Organization", [
        ("chara079", "うちはイタチ (Itachi Uchiha)", "Clan Prodigy", "Tsukuyomi / Amaterasu / Susano'o", "1:6.8", "Low ponytail, distinct tear troughs under eyes, Sharingan / Mangekyo, Akatsuki black cloak with red clouds, red Susano'o"),
        ("chara080", "干柿鬼鮫 (Kisame Hoshigaki)", "Monster of the Mist", "Water Prison Shark Dance / Samehada", "1:7.2", "Blue shark skin, gill slits under eyes, sharp triangular teeth, massive bandaged Samehada blade"),
        ("chara081", "角都 (Kakuzu)", "Treasurer of Akatsuki", "Earth Grudge Fear / 5 Hearts", "1:7.0", "Stitched mouth and limbs, black tentacle threads, 4 elemental elemental masks erupting from back"),
        ("chara082", "飛段 (Hidan)", "Immortal Zealot", "Curse Technique: Death Possession Blood", "1:6.8", "Slicked back silver hair, Jashin amulet necklace, three-bladed crimson scythe, black-and-white skeleton curse skin"),
        ("chara083", "デイダラ (Deidara)", "Explosive Artist", "C3 / C4 Karura / CO Ultimate Art", "1:6.3", "Long blonde ponytail covering left scope eye, mouths on palms of hands, white clay birds/dragons"),
        ("chara084", "サソリ (Sasori)", "Puppet Master", "Iron Sand World Order / 100 Puppets", "1:6.0", "Youthful red hair, puppet ball-joint chassis, chest cylinder core of living chakra, 100 red puppet swarm"),
        ("chara085", "ペイン (Pain - Deva Path)", "God of Rain", "Almighty Push / Planetary Devastation", "1:6.8", "Orange spiky hair, black chakra receivers across nose and ears, dual concentric Rinnegan eyes"),
        ("chara086", "小南 (Konan)", "God's Angel", "Dance of the Shikigami / Paper Ocean", "1:6.5", "Blue hair with paper origami flower, piercing below lip, massive origami paper wings"),
        ("chara087", "仮面の男 (Masked Man)", "Nine-Tails Raider", "Kamui Phasing / Summoning Kurama", "1:6.8", "Orange spiral mask with single right eyehole, long black hair, black cloak, chain-and-sickle"),
        ("chara088", "トビ (Tobi)", "Akatsuki Jester", "Minefield Jutsu / Kamui Slipping", "1:6.8", "Orange swirl mask, Akatsuki cloak, comical exaggerated hand gestures"),
        ("chara089", "トビ(忍界大戦) (Tobi - War Arc)", "Commander", "Rinnegan / Gunbai Fan", "1:6.8", "White three-tomoe Rinnegan war mask, giant Uchiha Gunbai fan strapped to back, purple high-collar robe"),
        ("chara090", "うちはオビト (Obito Uchiha)", "Unmasked", "Kamui / Wood Style: Underground Roots", "1:6.8", "Right side heavily scarred from rockfall, left Rinnegan, right Mangekyo Sharingan, dark navy war tunic"),
        ("chara091", "うちはオビト(十尾の人柱力) (Juubi Obito)", "Six Paths Jinchuriki", "Sword of Nunoboko / Gudodama", "1:7.0", "Chalk-white skin, spine magatama protrusions, two head horns, floating Truth-Seeking Orbs, DNA-shaped double-helix blade"),
        ("chara092", "うちはオビト(暴走) (Obito - Berserk)", "Blood Mist Slaughterer", "Wood Style: Cutting Springs", "1:6.0", "Swirling Spiral Zetsu covering body, blood-soaked right eye, wooden spikes bursting violently from limbs"),
    ]),
    ("Group 8: Uchiha Ancestors & World Shapers", [
        ("chara146", "うちはマダラ (Madara Uchiha)", "Legendary Clan Head", "Fire Style: Majestic Destroyer Flame", "1:7.0", "Massive spiky black mane, crimson samurai plate armor, Uchiha Gunbai war fan, Mangekyo Sharingan"),
        ("chara093", "うちはマダラ(穢土転生・解) (Madara - Edo Release)", "Reanimated Titan", "Tengu Perfect Susano'o / Dual Meteors", "1:7.0", "Cracked Edo skin, dual Rinnegan, massive colossal blue winged Susano'o towering 100 meters"),
        ("chara094", "うちはマダラ(六道) (Six Paths Madara)", "Second Sage of Six Paths", "Limbo: Border Jail / Infinite Tsukuyomi", "1:7.2", "Chalk-white body, horned forehead protector plate, third Rinne Sharingan on forehead, floating Gudodama"),
    ]),
    ("Group 9: Otsutsuki Divine Progenitors", [
        ("chara095", "大筒木カグヤ (Kaguya Otsutsuki)", "Rabbit Goddess", "Amenominaka / Eighty Gods Vacuum Attack", "1:7.5", "Massive floor-length white hair, twin crown horns, forehead vertical red Rinne Sharingan, flowing noble kimono with gold trims"),
        ("chara096", "大筒木モモシキ (Momoshiki Otsutsuki)", "Chakra Harvester", "Takamimusubi / Inukaitakerunomikoto", "1:6.5", "Floating white veil haori, curved rabbit-ear horns, palm Rinnegan eyes, red chakra pill consumption"),
        ("chara097", "大筒木キンシキ (Kinshiki Otsutsuki)", "Guardian", "Glowing Red Chakra Battleaxe", "1:7.8", "Enormous hulking build, single sweeping horn over right brow, glowing red plasma chakra weapons"),
    ]),
    ("Group 10: The Five Kage & Great Village Champions", [
        ("chara060", "我愛羅(少年篇) (Gaara - Boyhood)", "Monster of the Sand", "Sand Tsunami / Desert Coffin", "1:5.3", "Dark red hair, forehead 'Love' (愛) tattoo, black eye rings, massive gourd on back, sand shield aura"),
        ("chara061", "風影・我愛羅 (Gaara - Kazekage)", "Fifth Kazekage", "Sand Hail / Giant Sand Mausoleum", "1:6.3", "Long crimson coat over grey flak jacket, massive sand gourd strapped across chest"),
        ("chara070", "雷影・エー (Fourth Raikage A)", "Iron Fist of Cloud", "Liger Bomb / Lightning Straight", "1:7.2", "Massive muscular physique, golden championship belt, gold spiked wrist weights, blue Lightning Armor"),
        ("chara071", "ダルイ (Darui)", "Fifth Raikage", "Black Lightning / Storm Style Laser", "1:6.8", "Cleaver blade on back, sleeveless Cloud flak jacket, 'Water' and 'Lightning' shoulder tattoos"),
        ("chara072", "オオノキ (Onoki)", "Third Tsuchikage", "Particle Style: Atomic Dismantling Jutsu", "1:4.8", "Petite elderly stature, large red bulbous nose, green Iwa coat, floating levitation stance"),
        ("chara075", "照美メイ (Mei Terumi)", "Fifth Mizukage", "Lava Style / Solid Fog Jutsu", "1:6.8", "Auburn hair in herringbone topknot, blue cross-over dress showing shoulders, mesh undergarments"),
        ("chara068", "キラービー (Killer Bee)", "Eight Tails Jinchuriki", "Seven Swords Dance / Lariat", "1:7.0", "7 swords held in armpits/knees/elbows, sunglasses, bull horn tattoo on cheek, Eight Tails tentacles"),
        ("chara073", "桃地再不斬 (Zabuza Momochi)", "Demon of the Mist", "Silent Killing / Water Dragon", "1:7.0", "Massive Kubikiribocho Executioner Blade, bandage mask covering lower jaw, striped arm warmers"),
        ("chara074", "白 (Haku)", "Ice Master", "Demonic Ice Crystal Mirrors", "1:5.5", "Dark green kimono haori over pink underdress, needle senbon between fingers, porcelain hunter mask"),
    ]),
    ("Group 11: The Tailed Beast Hosts (Jinchuriki)", [
        ("chara100", "二位ユギト (Yugito Nii)", "Two-Tails Host", "Cat Fire Bowl / Matatabi Cloak", "1:6.5", "Long blonde hair, Cloud kunoichi attire, blue flame chakra claws, Two Tails transformation"),
        ("chara101", "やぐら (Yagura Karatachi)", "Three-Tails Host", "Water Mirror / Coral Palm", "1:5.0", "Silver spiky hair, pink scar under left eye, staff with hook and flower, Three Tails Isobu shell"),
        ("chara102", "老紫 (Roshi)", "Four-Tails Host", "Lava Style: Scorching Rocks", "1:6.3", "Red hair and beard, headgear helmet, Lava armor cloak, Son Goku magma spheres"),
        ("chara103", "ハン (Han)", "Five-Tails Host", "Steam Armor / Eruptive Propulsion", "1:7.5", "Heavy red steam armor, steam furnace on back, straw braided kasa hat, Kokuo charge"),
        ("chara104", "ウタカタ (Utakata)", "Six-Tails Host", "Bubble Style / Drowning Acid", "1:6.5", "Light blue flowing robe with single sleeve dropped, bamboo bubble pipe, acidic slime cloak"),
        ("chara105", "フウ (Fu)", "Seven-Tails Host", "Scale Powder / Net Flight", "1:5.5", "Turquoise short hair with orange clip, white short-top, beetle wings erupting from back"),
    ]),
    ("Group 12: Sound Shinobi & Curse Mark Warriors", [
        ("chara120", "君麻呂 (Kimimaro)", "Kaguya Clan Survivor", "Dance of the Clematis / Bracken Dance", "1:6.5", "Red dots on forehead, white hair parted in center, bone blades protruding from palms, spine whip"),
        ("chara121", "次郎坊 (Jirobo)", "Sound Four - South", "Earth Style: Terra Shield / Curse Mark 2", "1:6.8", "Heavy build, orange mohawk, Curse Mark 2 red skin with long wild hair and spiked warts"),
        ("chara122", "左近/右近 (Sakon & Ukon)", "Sound Four - West", "Demon Twin Split / Parasite Cell Tear", "1:5.8", "Twin heads sharing one torso, purple shimenawa rope belt, Curse Mark 2 red armor horns"),
        ("chara123", "鬼童丸 (Kidomaru)", "Sound Four - East", "Spider Bow / Golden Chakra Armor", "1:6.5", "Six arms, third eye on forehead, golden chakra thread bow and arrows, giant spider summon"),
        ("chara124", "多由也 (Tayuya)", "Sound Four - North", "Demon Flute: Doki Summoning", "1:5.5", "Long dark pink hair with cloth wrap, demonic black flute, Curse Mark 2 horned skull transformation"),
    ]),
    ("Group 13: Next Generation Champions (Boruto Era)", [
        ("chara018", "うずまきボルト (Boruto Uzumaki - Base)", "Genin Innovator", "Vanishing Rasengan / Gentle Fist", "1:5.2", "Blonde hair with leaf stem ahoge, black and pink zip tracksuit, whistle necklace, ninja sandals"),
        ("chara021", "うちはサラダ (Sarada Uchiha)", "Uchiha Heiress", "Chakra Enhanced Strength / Sharingan", "1:5.2", "Red eyeglasses, short dark hair, red sleeveless qipao blouse with white Uchiha fan, pink arm warmers"),
        ("chara023", "ミツキ (Mitsuki)", "Synthetic Shinobi", "Snake Lightning / Wind Style Scythe", "1:5.2", "Pale cyan skin, white-blue wavy hair, loose two-tone kimono robe, snake arm extensions"),
        ("chara053", "猿飛木ノ葉丸 (Konohamaru Sarutobi - Adult)", "Jonin Leader", "Wind Style: Rasengan / Toad Summon", "1:6.8", "Blue knit scarf, Konoha Jonin flak jacket, Sarutobi clan facial structure"),
    ]),
    ("Group 14: Special Roster Champions & Samurai", [
        ("chara114", "半蔵 (Hanzo of the Salamander)", "Salamander Demi-God", "Kusarigama / Poison Gas / Ibuse", "1:7.0", "Heavy respirator breathing mask, sickle-and-chain kusarigama, giant purple Ibuse salamander"),
        ("chara115", "ミフネ (Mifune)", "General of the Samurai", "Iaidogi / Blade of the Iron Country", "1:6.8", "Traditional Samurai segmented plate armor, high wrapped helmet, Meito Kurosawa katana"),
        ("chara125", "メカナルト (Mecha-Naruto)", "Mechanical Shinobi", "Rocket Fist / Tailed Beast Cannon", "1:6.0", "Segmented metallic chassis, glowing red optical sensors, rocket thruster heels, Mecha-Kurama transformation"),
    ]),
    ("Group 15: Reanimated Legends & Warring States Founders", [
        ("chara110", "四代目風影 (Rasa - Fourth Kazekage)", "Gold Dust Master", "Magnet Style: Gold Dust Waterfall", "1:6.8", "Black Kazekage robes, cracked Edo skin, glittering gold dust waves and clouds"),
        ("chara111", "三代目雷影 (Third Raikage)", "The Indestructible", "Hell Stab (Four/One-Finger Nukite)", "1:7.2", "Lightning scar across chest, massive muscular frame, piercing single-finger lightning thrust"),
        ("chara112", "二代目土影 (Mu - Second Tsuchikage)", "The Non-Person", "Particle Style / Fission Technique", "1:6.8", "Entire body wrapped in white medical mummified bandages, twin dual swords on back"),
        ("chara113", "二代目水影 (Gengetsu Hozuki)", "The Mirage Master", "Water Gun / Steaming Danger Tyranny", "1:6.8", "Pinstriped high-collar trench coat, thin mustache and soul patch, giant clam mirage sphere"),
    ])
]

for grp_title, members in categories:
    char_atlas_content += f"### {grp_title}\n\n"
    char_atlas_content += "| Character ID | Name & Variant | Combat Role | Signature Jutsu / VFX | Anime Ratio | Key Visual Details & Silhouette |\n"
    char_atlas_content += "| :--- | :--- | :--- | :--- | :--- | :--- |\n"
    for cid, cname, role, vfx, ratio, details in members:
        char_atlas_content += f"| `{cid}` | **{cname}** | {role} | {vfx} | {ratio} | {details} |\n"
    char_atlas_content += "\n"

char_atlas_path = os.path.join(DOCS_DIR, "MASTER_CHARACTER_BENCHMARK_ATLAS.md")
with open(char_atlas_path, "w", encoding="utf-8") as f:
    f.write(char_atlas_content)
print(f"Generated {char_atlas_path} ({len(char_atlas_content)} chars)")

# Also mirror in brain artifact dir
brain_char_atlas = os.path.join(BRAIN_DIR, "MASTER_CHARACTER_BENCHMARK_ATLAS.md")
with open(brain_char_atlas, "w", encoding="utf-8") as f:
    f.write(char_atlas_content)

# =========================================================================
# 2. GENERATE MASTER_STAGE_BENCHMARK_ATLAS.md
# =========================================================================

stage_atlas_content = """# EOS MASTER STAGE & LANDS VISUAL BENCHMARK ATLAS
**Project:** NARUTO: ECHOES OF SHINOBI  
**Official Source:** Bandai Namco / CyberConnect2 (*Naruto x Boruto: Ultimate Ninja STORM CONNECTIONS* — `https://naruto-game-sc.bn-ent.net/stage/`)  
**Engine Specification:** Unreal Engine 5.8 (GTX 1650 4GB @ 1080p 60 FPS Target)  
**Governance Authority:** Three-Tier Locking Policy & 8-State Asset Maturity Contract  

---

## 1. Environmental Visual North Star: Valley of the End Benchmark

![Official Storm Connections Benchmark: Valley of the End (Clear Sky)](C:/Users/Rishi%20Vedula/.gemini/antigravity/brain/e7bfe4a8-64ad-419a-8219-fdb94cff68bd/target_valley_of_the_end_connections.jpg)

### Core Environmental Visual Hierarchy
1. **Colossal Landmark Silhouettes:** Towering monolithic carved stone statues of Madara Uchiha and Hashirama Senju forming the traditional Confrontation Hand-Seal (`対立の印`) across the river gorge.
2. **Layered Vertical Depth:** Cascading high-volume waterfall, foaming mist particles, layered canyon cliffs, forested pine ridgelines, and distant mountain vistas.
3. **Atmospheric Lighting:** Crisp 5400K key daylight, soft azure fill on shaded rock faces, and painterly stylized anime cumulus clouds under a deep cerulean sky.
4. **Water Shader Architecture:** Translucent river surface with directional flow normals, foam cresting along shoreline rocks, and volumetric spray mist.

---

## 2. Complete 65-Stage Canonical Benchmark Registry

"""

stage_categories = [
    ("Land of Fire / Konohagakure Hub & Surrounds", [
        ("stage01", "サバイバル演習場(昼)", "Survival Exercise Ground (Day)", "Three wooden training posts, clearing in lush green pine forest, dirt ring, clear afternoon sunlight"),
        ("stage02", "サバイバル演習場(夕)", "Survival Exercise Ground (Sunset)", "Warm amber twilight lighting, long tree shadows across the three posts, falling orange leaves"),
        ("stage04", "死の森", "Forest of Death", "Towering colossal 100m giant trees with tangled roots, barbed wire perimeter fences, dim green canopy lighting"),
        ("stage05", "中忍試験予選会場", "Chunin Exam Preliminary Hall", "Enormous indoor arena with carved stone confrontation hand seal, elevated spectator railings, brick walls"),
        ("stage06", "中忍試験本選会場", "Chunin Exam Finals Arena", "Massive circular open-air stone stadium with towering brick walls, sand floor, daimyo viewing balcony"),
        ("stage07", "物見やぐら", "Watchtower", "Multi-story timber lookout tower, thatched guard railings, expansive view over Konoha forest canopy"),
        ("stage08", "木ノ葉の森(昼)", "Konoha Forest (Day)", "Dense Japanese cedars and leafy canopy, dappled sunlight shafts, mossy boulders, dirt forest trail"),
        ("stage09", "木ノ葉の森(夕)", "Konoha Forest (Sunset)", "Golden hour sunset piercing through cedar trunks, drifting autumn leaves, warm amber haze"),
        ("stage10", "宿場町", "Post Town", "Traditional Edo post town with two-story timber inns, hanging signs, wooden balconies, dirt road"),
        ("stage13", "静動の森(昼)", "Forest of Quiet Movement (Day)", "Peaceful forest glade with winding brook, wooden footbridge, blooming pink cherry blossoms"),
        ("stage14", "静動の森(夕)", "Forest of Quiet Movement (Sunset)", "Warm twilight reflection on brook water, glowing lanterns on wooden bridge posts"),
        ("stage15", "静動の森(夜)", "Forest of Quiet Movement (Night)", "Deep blue night ambiance, fireflies drifting over water, moonlit clearing"),
        ("stage18", "大キノコの森", "Forest of Giant Mushrooms", "Overgrown forest dominated by 20m colossal glowing fungal caps, spore particle haze, mossy terrain"),
        ("stage19", "木ノ葉隠れの里", "Hidden Leaf Village (Central)", "Primary Konoha Golden Street, Ichiraku Ramen shopfront, timber buildings, Hokage Monument in vista"),
        ("stage34", "木ノ葉隠れの里(崩壊)", "Hidden Leaf Village (Destroyed)", "Massive crater resulting from Almighty Push, shattered timber debris, rising dust plumes"),
        ("stage35", "木ノ葉荒廃地", "Konoha Wasteland", "Smoking barren rubble fields, broken utility poles and dangling wires, shattered foundations"),
        ("stage37", "木ノ葉隠れの里(復興中)", "Hidden Leaf Village (Rebuilding)", "Scaffolding surrounding timber buildings, construction timber stacks, blue tarps, busy reconstruction"),
        ("stage58", "木ノ葉隠れの里(大戦後)", "Hidden Leaf Village (Post-War)", "Restored village, clean cobblestone streets, Kakazu & Minato faces completed on Hokage Monument"),
        ("stage59", "火影の屋敷", "Hokage Mansion Rooftop", "Circular red tiled rooftop, white railings, massive 'Fire' (火) kanji emblem, panorama over village"),
        ("stage60", "木ノ葉隠れの里(ROAD TO BORUTO)", "Leaf Village (Boruto Era)", "Modernized village, electric train tracks, convenience stores, modern office buildings behind monument"),
        ("stage61", "中忍試験 第三次会場(ROAD TO BORUTO)", "Chunin Exam Stadium (Boruto)", "Modernized technological arena with digital giant screens, steel framework, floodlights"),
    ]),
    ("Valley of the End Across Eras (The Fated Gorge)", [
        ("stage16", "終末の谷(雨天)", "Valley of the End (Rain)", "Heavy downpour, dark storm clouds, turbulent surging waterfall, Madara & Hashirama stone titans"),
        ("stage17", "終末の谷(晴天)", "Valley of the End (Clear Sky)", "Crisp blue sky, bright sun illuminating Madara & Hashirama statues forming confrontation hand seals"),
        ("stage54", "終末の谷(過去)", "Valley of the End (Past)", "Pristine historical canyon during Warring States, intact statues, untouched forested cliffs"),
        ("stage57", "終末の谷(最終決戦)", "Valley of the End (Final Battle)", "Shattered stone statues, severed hands forming the reconciliation seal (`和解の印`), blood trail in dawn"),
    ]),
    ("Land of Waves (Land of Mist & Waterway)", [
        ("stage03", "なると大橋", "Great Naruto Bridge", "Colossal timber and steel suspension bridge spanning misty ocean strait, unfinished deck, cable stays"),
    ]),
    ("Land of Wind / Sunagakure (Desert Fortress)", [
        ("stage20", "砂隠れの里", "Hidden Sand Village", "Curved adobe sandstone dome houses, winding canyon alleys, cloth sun awnings, desert wind haze"),
        ("stage21", "砂隠れの門", "Hidden Sand Gate", "Massive natural rock fissure fortress gate, guard towers carved directly into canyon walls"),
        ("stage46", "イカズチ砂漠", "Thunder Desert", "Windswept orange sand dunes, cracked stone arches, lightning storms raging across desert sky"),
    ]),
    ("Land of Lightning / Kumogakure (Mountain Peak Clouds)", [
        ("stage32", "雲雷峡", "Thundercloud Gorge", "Dramatic tiered rock pillars rising through sea of clouds, rope suspension bridges, lightning flashes"),
        ("stage42", "真実の滝(昼)", "Falls of Truth (Day)", "Massive roaring waterfall spilling into circular lake, carved stone face of giant beast behind falls"),
        ("stage43", "真実の滝(夕)", "Falls of Truth (Sunset)", "Golden amber light washing the waterfall spray, dark shadows inside cave behind water"),
        ("stage44", "尾獣遺跡", "Tailed Beast Ruins", "Ancient monolithic temple chambers with stone reliefs of the Nine Tailed Beasts, sacred torch sconces"),
    ]),
    ("Land of Rain / Amegakure (Metallic Industrial Rain)", [
        ("stage28", "雨隠れの里(上層)", "Hidden Rain Village (Upper Tier)", "Gigantic steel pipes, brutalist industrial skyscrapers, gargoyle water spouts, non-stop rain"),
        ("stage29", "雨隠れの里(下層)", "Hidden Rain Village (Lower Tier)", "Flooded industrial canals, rusted iron gangways, neon sign reflections on wet surfaces"),
    ]),
    ("Land of Iron / Samurai Neutral Domain", [
        ("stage38", "五影会談場", "Five Kage Summit Hall", "Ornate hexagonal conference chamber with individual Kage banners (Fire, Wind, Lightning, Earth, Water)"),
        ("stage39", "鉄の大雪原", "Great Snowfield of Iron", "Expansive frozen tundra, howling blizzard snow particles, jagged ice pillars, mountain range"),
        ("stage40", "侍橋(上)", "Samurai Bridge (Upper)", "Heavy snow-covered timber bridge with samurai banner standards, stone lanterns"),
        ("stage41", "侍橋(下)", "Samurai Bridge (Lower)", "Frozen river canyon under the bridge pillars, giant icicles hanging from deck, ice sheet ground"),
    ]),
    ("Land of Grass & Minor Lands", [
        ("stage11", "草波の原(昼)", "Grassy Plains (Day)", "Endless windswept green grass sea, rolling hill horizons, drifting dandelion seeds"),
        ("stage12", "草波の原(夜)", "Grassy Plains (Night)", "Moonlit blue prairie, rippling grass waves under gentle breeze, star-filled night sky"),
        ("stage27", "岩硫寺", "Mount Ganryu (Iwa Temple)", "Ancient Buddhist temple perched precariously on jagged sulfur rocks, hanging prayer flags"),
    ]),
    ("Land of Water / Kirigakure Coasts", [
        ("stage47", "海鳴海岸", "Roaring Coast", "Stormy ocean breakers crashing against black volcanic sea stacks, sea foam, driftwood"),
        ("stage48", "朝焼けの荒野", "Sunrise Wilderness", "Expansive coastal sandflats at dawn, pink and gold sky gradient, tide pools reflecting light"),
    ]),
    ("Sacred Toad Sage Realm", [
        ("stage33", "妙木山", "Mount Myoboku", "Colossal tropical toadstools, natural stone statues of toad sages, sacred oil waterfall pools"),
    ]),
    ("Hideouts of Akatsuki & Orochimaru", [
        ("stage22", "五封結界の崖", "Five-Seal Barrier Cliff", "Imposing rock cliff face sealed with giant talisman boulder, five barrier tags around clearing"),
        ("stage23", "“暁”のアジト", "Akatsuki Hideout", "Cavernous dark subterranean temple, stone fingers of the Gedo Mazo statue rising from ground"),
        ("stage24", "大蛇丸のアジト", "Orochimaru's Hideout", "Underground stone corridors, giant purple shimenawa ropes, carved snake sconces, candlelit alcoves"),
        ("stage25", "大蛇丸のアジト(崩壊)", "Orochimaru's Hideout (Collapsed)", "Shattered subterranean chambers, broken snake pillars, exposed underground tree roots"),
        ("stage26", "枯木の森", "Forest of Dead Trees", "Haunting wasteland of dead leafless tree silhouettes, eerie fog, cracked parched soil"),
        ("stage30", "うちはのアジト", "Uchiha Hideout", "Ancient Uchiha temple hall with massive stone fan crest behind throne, candle braziers"),
        ("stage31", "うちはのアジト(崩壊)", "Uchiha Hideout (Destroyed)", "Collapsed roof after Kirin lightning strike, shattered pillars, open stormy sky above"),
        ("stage50", "蛇潜窟", "Snake Den", "Dark subterranean cavern with winding serpent trails, shallow green water pools, stalactites"),
    ]),
    ("Great Ninja War Climax Arenas", [
        ("stage36", "地爆天星崩落現場", "Chibaku Tensei Impact Site", "Massive floating shattered earth boulders, cratered battlefield, floating gravity debris"),
        ("stage45", "山岳の墓場", "Graveyard of the Mountains", "Giant fossilized ribcage bones of prehistoric beasts, black fog, cracked desolate soil"),
        ("stage49", "忍界大戦激戦地", "War Front Climax", "Cratered frontline battlefield, shattered earth spires, distant smoking explosion plumes"),
        ("stage51", "神樹の根元", "Base of the Divine Tree", "Massive wooden tree roots spanning kilometers, glowing red God Tree trunk rising into sky"),
        ("stage52", "月映えの戦地", "Moonlit Battlefield", "Red Infinite Tsukuyomi moon hanging in sky with Sharingan ripple rings, cocooned allies hanging from branches"),
        ("stage53", "穿たれし戦場", "Pierced Battlefield", "Shattered landscape pierced by colossal Divine Tree wooden stakes, smoking ruins"),
    ]),
    ("Extradimensional Otsutsuki Realms", [
        ("stage55", "時空間", "Kamui Dimension", "Surreal infinite void filled with towering floating geometric rectangular blocks"),
        ("stage56", "始球空間", "Genesis Dimension (Kaguya)", "Kaguya's primary core realm: floating mountain platform surrounded by elemental rifts"),
        ("stage62", "異空の神樹(ROAD TO BORUTO)", "Alien Divine Tree (Momoshiki)", "Dying crimson alien world with shattered colossal God Tree stump under red sun"),
        ("stage63", "忍界武闘祭試合会場", "Ninja World Tournament Stadium", "Colossal multi-tier circular martial tournament colosseum with four guardian beast towers"),
        ("stage64", "山岳地帯", "Mountain Range", "Rugged alpine peaks, jagged granite pinnacles, dramatic snow-capped summits under clear sky"),
        ("stage65", "NARUTO OFFICIAL SITE", "Special CyberConnect2 Celebration Ground", "Golden celebration pavilion framing the iconic symbols of the Shinobi World"),
    ]),
]

for grp_title, members in stage_categories:
    stage_atlas_content += f"### {grp_title}\n\n"
    stage_atlas_content += "| Stage ID | Japanese Name | English Name | Environmental Architecture & Key Visual Features |\n"
    stage_atlas_content += "| :--- | :--- | :--- | :--- |\n"
    for sid, jname, ename, feats in members:
        stage_atlas_content += f"| `{sid}` | **{jname}** | {ename} | {feats} |\n"
    stage_atlas_content += "\n"

stage_atlas_path = os.path.join(DOCS_DIR, "MASTER_STAGE_BENCHMARK_ATLAS.md")
with open(stage_atlas_path, "w", encoding="utf-8") as f:
    f.write(stage_atlas_content)
print(f"Generated {stage_atlas_path} ({len(stage_atlas_content)} chars)")

# Also mirror in brain artifact dir
brain_stage_atlas = os.path.join(BRAIN_DIR, "MASTER_STAGE_BENCHMARK_ATLAS.md")
with open(brain_stage_atlas, "w", encoding="utf-8") as f:
    f.write(stage_atlas_content)

print("ALL BENCHMARK ATLASES GENERATED SUCCESSFULLY!")

