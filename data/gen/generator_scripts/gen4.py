import json

VARIANTS = [("correct", "correct"), ("paraphrase", "correct"), ("partial", "partially_correct"),
            ("wrong_fact", "incorrect"), ("extra_claim", "partially_correct"), ("off_topic", "incorrect"),
            ("padded", "correct")]

D = []

# 46
c_en = "The time required is expressed as the total number of state transitions, or steps, that the machine makes before it halts and outputs the answer."
c_ur = "درکار وقت کو اُن اسٹیٹ ٹرانزیشنز، یعنی اسٹیپس، کی کل تعداد کے طور پر ظاہر کیا جاتا ہے جو مشین رکنے اور جواب آؤٹ پٹ کرنے سے پہلے کرتی ہے۔"
c_rom = "Darkaar waqt ko un state transitions, yani steps, ki kul tadaad ke taur par zahir kiya jata hai jo machine rukne aur jawab output karne se pehle karti hai."
D.append(("uqa_56e1b62ecd28a01900c67aa3", [
 (c_en, c_ur, c_rom, ""),
 ("It is measured by counting how many state transitions (steps) the machine goes through until it stops and gives its output.",
  "اسے اس بات سے ناپا جاتا ہے کہ مشین رکنے اور اپنا آؤٹ پٹ دینے تک کتنی اسٹیٹ ٹرانزیشنز (اسٹیپس) سے گزرتی ہے۔",
  "Isay is baat se napa jata hai ke machine rukne aur apna output dene tak kitni state transitions (steps) se guzarti he.", ""),
 ("The time required is expressed as the amount of work that the machine does before it halts and outputs the answer.",
  "درکار وقت کو اُس کام کی مقدار کے طور پر ظاہر کیا جاتا ہے جو مشین رکنے اور جواب آؤٹ پٹ کرنے سے پہلے کرتی ہے۔",
  "Darkaar waqt ko us kaam ki miqdaar ke taur par zahir kiya jata hai jo machine rukne aur jawab output karne se pehle karti hai.",
  "made vague: 'state transitions, or steps' -> 'amount of work'"),
 ("The time required is expressed as the total number of tape cells that the machine uses before it halts and outputs the answer.",
  "درکار وقت کو اُن ٹیپ سیلز کی کل تعداد کے طور پر ظاہر کیا جاتا ہے جو مشین رکنے اور جواب آؤٹ پٹ کرنے سے پہلے استعمال کرتی ہے۔",
  "Darkaar waqt ko un tape cells ki kul tadaad ke taur par zahir kiya jata hai jo machine rukne aur jawab output karne se pehle istemaal karti hai.",
  "state transitions -> tape cells used"),
 (c_en + " Each of these transitions takes exactly one clock cycle on modern processors.",
  c_ur + " ان میں سے ہر ٹرانزیشن جدید پروسیسرز پر ٹھیک ایک کلاک سائیکل لیتی ہے۔",
  c_rom + " In mein se har transition jadeed processors par theek aik clock cycle leti hai.",
  "added unsupported claim: each transition takes one clock cycle on modern processors"),
 ("A decision problem can be solved in time f(n) if there exists a Turing machine operating in time f(n) that solves it.",
  "کسی ڈیسیژن پرابلم کو وقت f(n) میں حل کیا جا سکتا ہے اگر کوئی ایسی ٹورنگ مشین موجود ہو جو وقت f(n) میں کام کرتے ہوئے اسے حل کر دے۔",
  "Kisi decision problem ko waqt f(n) mein hal kiya ja sakta hai agar koi aisi Turing machine maujood ho jo waqt f(n) mein kaam karte hue isay hal kar de.",
  "talks about solvability of decision problems in time f(n)"),
 ("When we talk about the time a deterministic Turing machine needs, we are talking about a specific measure used in complexity theory. " + c_en +
  " In other words, every state transition the machine performs counts toward its running time. So, to restate the point, the time is simply the count of those state transitions, or steps, from the start until the machine stops and gives its answer.",
  "جب ہم اس وقت کی بات کرتے ہیں جس کی ایک ڈیٹرمنسٹک ٹورنگ مشین کو ضرورت ہوتی ہے، تو ہم کمپلیکسٹی تھیوری میں استعمال ہونے والے ایک مخصوص پیمانے کی بات کر رہے ہوتے ہیں۔ " + c_ur +
  " دوسرے لفظوں میں، مشین جو بھی اسٹیٹ ٹرانزیشن کرتی ہے وہ اس کے رننگ ٹائم میں شمار ہوتی ہے۔ تو بات کو دوبارہ کہیں تو، وقت بس اُن اسٹیٹ ٹرانزیشنز، یعنی اسٹیپس، کی گنتی ہے، شروع سے لے کر اس وقت تک جب مشین رک کر اپنا جواب دیتی ہے۔",
  "Jab hum us waqt ki baat karte hain jis ki aik deterministic Turing machine ko zaroorat hoti hai, to hum complexity theory mein istemaal hone wale aik makhsoos paimane ki baat kar rahe hote hain. " + c_rom +
  " Doosre lafzon mein, machine jo bhi state transition karti hai woh us ke running time mein shumaar hoti hai. To baat ko dobara kahein to, waqt bas un state transitions, yani steps, ki ginti hai, shuru se le kar us waqt tak jab machine ruk kar apna jawab deti hai.",
  ""),
]))

# 47
c_en = "Graham Twigg suggested that the cause of the disease was a form of anthrax."
c_ur = "گراہم ٹوِگ نے تجویز کیا کہ اس بیماری کی وجہ اینتھراکس کی ایک قسم تھی۔"
c_rom = "Graham Twigg ne tajweez kiya ke is bimari ki wajah anthrax ki aik qisam thi."
D.append(("uqa_5726534d708984140094c26d", [
 (c_en, c_ur, c_rom, ""),
 ("According to Twigg, a type of anthrax was behind the disease.",
  "ٹوِگ کے مطابق، اس بیماری کے پیچھے اینتھراکس کی ایک قسم تھی۔",
  "Twigg ke mutabiq, is bimari ke peechay anthrax ki aik qisam thi.", ""),
 ("Graham Twigg suggested that the cause of the disease was a different bacterial infection.",
  "گراہم ٹوِگ نے تجویز کیا کہ اس بیماری کی وجہ ایک مختلف بیکٹیریل انفیکشن تھا۔",
  "Graham Twigg ne tajweez kiya ke is bimari ki wajah aik mukhtalif bacterial infection tha.",
  "made vague: 'a form of anthrax' -> 'a different bacterial infection'"),
 ("Graham Twigg suggested that the cause of the disease was a form of typhus.",
  "گراہم ٹوِگ نے تجویز کیا کہ اس بیماری کی وجہ ٹائفس کی ایک قسم تھی۔",
  "Graham Twigg ne tajweez kiya ke is bimari ki wajah typhus ki aik qisam thi.",
  "anthrax -> typhus"),
 (c_en + " He argued that it spread mainly through contaminated wool sold across Europe.",
  c_ur + " ان کا کہنا تھا کہ یہ زیادہ تر یورپ بھر میں بیچی جانے والی آلودہ اون کے ذریعے پھیلی۔",
  c_rom + " Un ka kehna tha ke yeh zyada tar Europe bhar mein bechi jane wali aalooda oon ke zariye phaili.",
  "added unsupported claim: spread mainly through contaminated wool"),
 ("Scott and Duncan argued that the pandemic was a form of hemorrhagic plague similar to Ebola.",
  "اسکاٹ اور ڈنکن نے دلیل دی کہ یہ وبا ہیمرجک طاعون کی ایک قسم تھی جو ایبولا سے ملتی جلتی تھی۔",
  "Scott aur Duncan ne daleel di ke yeh waba hemorrhagic taoon ki aik qisam thi jo Ebola se milti julti thi.",
  "talks about Scott and Duncan's theory instead of Twigg's"),
 ("Many researchers have put forward alternatives to Y. pestis as the cause of the pandemic, and Graham Twigg is one of them. " + c_en +
  " In other words, rather than accepting the usual explanation, Twigg pointed to anthrax. To put it simply once more, his proposal was that a form of anthrax was responsible for the disease.",
  "بہت سے محققین نے اس وبا کی وجہ کے طور پر وائے پیسٹس کے متبادل پیش کیے ہیں، اور گراہم ٹوِگ ان میں سے ایک ہیں۔ " + c_ur +
  " دوسرے لفظوں میں، عام وضاحت کو قبول کرنے کے بجائے، ٹوِگ نے اینتھراکس کی طرف اشارہ کیا۔ ایک بار پھر سادہ الفاظ میں کہیں تو، ان کی تجویز یہ تھی کہ اس بیماری کی ذمہ دار اینتھراکس کی ایک قسم تھی۔",
  "Bohat se muhaqqiqeen ne is waba ki wajah ke taur par Y. pestis ke mutabadil pesh kiye hain, aur Graham Twigg un mein se aik hain. " + c_rom +
  " Doosre lafzon mein, aam wazahat ko qabool karne ke bajaye, Twigg ne anthrax ki taraf ishara kiya. Aik baar phir saada alfaaz mein kahein to, un ki tajweez yeh thi ke is bimari ki zimmedar anthrax ki aik qisam thi.",
  ""),
]))

# 48
c_en = "Between 1978 and 2008, entering students were required to complete a core curriculum of seven classes outside of their concentration."
c_ur = "1978 اور 2008 کے درمیان، داخلہ لینے والے طلباء کو اپنی کنسنٹریشن سے باہر سات کلاسوں پر مشتمل ایک کور کریکولم مکمل کرنا ہوتا تھا۔"
c_rom = "1978 aur 2008 ke darmiyan, dakhla lene wale talaba ko apni concentration se bahar saat classon par mushtamil aik core curriculum mukammal karna hota tha."
D.append(("uqa_5727d3843acd2414000ded69", [
 (c_en, c_ur, c_rom, ""),
 ("From 1978 to 2008, students had to take seven core curriculum classes outside their area of concentration.",
  "1978 سے 2008 تک، طلباء کو اپنی کنسنٹریشن کے شعبے سے باہر کور کریکولم کی سات کلاسیں لینی پڑتی تھیں۔",
  "1978 se 2008 tak, talaba ko apni concentration ke shobay se bahar core curriculum ki saat classein leni parti thin.", ""),
 (c_en.replace("seven", "several"),
  c_ur.replace("سات کلاسوں", "کئی کلاسوں"),
  c_rom.replace("saat classon", "kai classon"),
  "made vague: 'seven' -> 'several'"),
 (c_en.replace("seven", "eight"),
  c_ur.replace("سات کلاسوں", "آٹھ کلاسوں"),
  c_rom.replace("saat classon", "aath classon"),
  "seven -> eight"),
 (c_en + " These core classes had to be completed by the end of the second year.",
  c_ur + " یہ کور کلاسیں دوسرے سال کے آخر تک مکمل کرنی ہوتی تھیں۔",
  c_rom + " Yeh core classein doosre saal ke aakhir tak mukammal karni hoti thin.",
  "added unsupported claim: had to be completed by end of second year"),
 ("Since 2008, undergraduate students have been required to complete courses in eight General Education categories.",
  "2008 سے، انڈرگریجویٹ طلباء کو آٹھ جنرل ایجوکیشن کیٹیگریز میں کورسز مکمل کرنے ہوتے ہیں۔",
  "2008 se, undergraduate talaba ko aath General Education categories mein courses mukammal karne hote hain.",
  "talks about the post-2008 General Education requirement"),
 ("The four-year, full-time undergraduate program has had different requirements over the years, and this question concerns one specific period. " + c_en +
  " That is to say, during those years the number of required classes outside a student's concentration was seven. Restating it once more, for that whole period from 1978 to 2008, the core curriculum consisted of seven classes taken outside the concentration.",
  "چار سالہ، کل وقتی انڈرگریجویٹ پروگرام کی شرائط برسوں کے دوران مختلف رہی ہیں، اور یہ سوال ایک مخصوص دور سے متعلق ہے۔ " + c_ur +
  " یعنی ان برسوں میں کنسنٹریشن سے باہر لازمی کلاسوں کی تعداد سات تھی۔ ایک بار پھر دہرائیں تو، 1978 سے 2008 تک کے اس پورے دور میں، کور کریکولم کنسنٹریشن سے باہر لی جانے والی سات کلاسوں پر مشتمل تھا۔",
  "Chaar saala, kul waqti undergraduate program ki sharaait barson ke dauran mukhtalif rahi hain, aur yeh sawal aik makhsoos daur se mutaliq hai. " + c_rom +
  " Yani in barson mein concentration se bahar lazmi classon ki tadaad saat thi. Aik baar phir dohraein to, 1978 se 2008 tak ke is poore daur mein, core curriculum concentration se bahar li jane wali saat classon par mushtamil tha.",
  ""),
]))

# 49
c_en = "Pierre Bayle published his multi-volume masterpiece, the Historical and Critical Dictionary."
c_ur = "پیئر بیل نے اپنا کئی جلدوں پر مشتمل شاہکار، تاریخی اور تنقیدی لغت، شائع کیا۔"
c_rom = "Pierre Bayle ne apna kai jildon par mushtamil shahkaar, Tareekhi aur Tanqeedi Lughat, shaya kiya."
D.append(("uqa_571117d4a58dae1900cd6c0c", [
 (c_en, c_ur, c_rom, ""),
 ("Bayle's major publication was the Historical and Critical Dictionary, a masterpiece in several volumes.",
  "بیل کی بڑی اشاعت تاریخی اور تنقیدی لغت تھی، جو کئی جلدوں پر مشتمل ایک شاہکار ہے۔",
  "Bayle ki bari ishaat Tareekhi aur Tanqeedi Lughat thi, jo kai jildon par mushtamil aik shahkaar he.", ""),
 ("Pierre Bayle published his multi-volume masterpiece, a large reference dictionary.",
  "پیئر بیل نے اپنا کئی جلدوں پر مشتمل شاہکار، ایک بڑی حوالہ جاتی لغت، شائع کیا۔",
  "Pierre Bayle ne apna kai jildon par mushtamil shahkaar, aik bari hawala jaati lughat, shaya kiya.",
  "made vague: 'Historical and Critical Dictionary' -> 'a large reference dictionary'"),
 ("Pierre Bayle published his multi-volume masterpiece, the Philosophical Dictionary.",
  "پیئر بیل نے اپنا کئی جلدوں پر مشتمل شاہکار، فلسفیانہ لغت، شائع کیا۔",
  "Pierre Bayle ne apna kai jildon par mushtamil shahkaar, Falsafiyana Lughat, shaya kiya.",
  "Historical and Critical Dictionary -> Philosophical Dictionary"),
 (c_en + " He wrote the entire work in Latin so that it could reach scholars across Europe.",
  c_ur + " انہوں نے یہ پوری تصنیف لاطینی زبان میں لکھی تاکہ یہ پورے یورپ کے علماء تک پہنچ سکے۔",
  c_rom + " Unhon ne yeh poori tasneef Latini zabaan mein likhi taake yeh poore Europe ke ulama tak pohanch sake.",
  "added unsupported claim: written entirely in Latin"),
 ("Pierre Bayle was one of the most prominent Huguenot refugees in the Netherlands, and he taught in Rotterdam.",
  "پیئر بیل نیدرلینڈز میں سب سے نمایاں ہیوگناٹ پناہ گزینوں میں سے ایک تھے، اور انہوں نے روٹرڈیم میں پڑھایا۔",
  "Pierre Bayle Netherlands mein sab se numayan Huguenot panah guzeenon mein se aik thay, aur unhon ne Rotterdam mein parhaya.",
  "talks about Bayle's refugee status and teaching, not his books"),
 ("Pierre Bayle, who was a Huguenot refugee and taught in Rotterdam, is remembered above all for one major work. " + c_en +
  " In other words, the book in question is the Historical and Critical Dictionary, which ran to several volumes. To state it once more, the work Bayle published was his Historical and Critical Dictionary.",
  "پیئر بیل، جو ایک ہیوگناٹ پناہ گزین تھے اور روٹرڈیم میں پڑھاتے تھے، سب سے بڑھ کر اپنی ایک بڑی تصنیف کی وجہ سے یاد کیے جاتے ہیں۔ " + c_ur +
  " دوسرے لفظوں میں، زیرِ بحث کتاب تاریخی اور تنقیدی لغت ہے، جو کئی جلدوں پر مشتمل تھی۔ ایک بار پھر کہیں تو، بیل نے جو تصنیف شائع کی وہ ان کی تاریخی اور تنقیدی لغت تھی۔",
  "Pierre Bayle, jo aik Huguenot panah guzeen thay aur Rotterdam mein parhate thay, sab se barh kar apni aik bari tasneef ki wajah se yaad kiye jate hain. " + c_rom +
  " Doosre lafzon mein, zer-e-bahas kitaab Tareekhi aur Tanqeedi Lughat hai, jo kai jildon par mushtamil thi. Aik baar phir kahein to, Bayle ne jo tasneef shaya ki woh un ki Tareekhi aur Tanqeedi Lughat thi.",
  ""),
]))

# 50
c_en = "The other alleged errors were found to be generally unfounded and also marginal to the assessment."
c_ur = "دیگر مبینہ غلطیوں کو عام طور پر بے بنیاد اور جائزے کے لحاظ سے غیر اہم بھی قرار دیا گیا۔"
c_rom = "Deegar mubayyana ghaltiyon ko aam taur par be-buniyad aur jaizay ke lihaaz se ghair aham bhi qarar diya gaya."
D.append(("uqa_572941273f37b319004781b1", [
 (c_en, c_ur, c_rom, ""),
 ("The remaining claimed mistakes were judged to be mostly baseless and only peripheral to the assessment.",
  "باقی دعویٰ کردہ غلطیوں کو زیادہ تر بے بنیاد اور جائزے کے لیے محض ضمنی سمجھا گیا۔",
  "Baqi daawa karda ghaltiyon ko zyada tar be-buniyad aur jaizay ke liye mehz zimni samjha gaya.", ""),
 ("The other alleged errors were found to be generally unfounded.",
  "دیگر مبینہ غلطیوں کو عام طور پر بے بنیاد قرار دیا گیا۔",
  "Deegar mubayyana ghaltiyon ko aam taur par be-buniyad qarar diya gaya.",
  "removed element: 'marginal to the assessment'"),
 ("The other alleged errors were found to be generally well-founded and also marginal to the assessment.",
  "دیگر مبینہ غلطیوں کو عام طور پر درست اور جائزے کے لحاظ سے غیر اہم بھی قرار دیا گیا۔",
  "Deegar mubayyana ghaltiyon ko aam taur par durust aur jaizay ke lihaaz se ghair aham bhi qarar diya gaya.",
  "unfounded -> well-founded"),
 (c_en + " The review that reached this verdict was carried out by 12 independent scientists.",
  c_ur + " یہ فیصلہ دینے والا جائزہ 12 آزاد سائنسدانوں نے کیا تھا۔",
  c_rom + " Yeh faisla dene wala jaiza 12 azad sciencedanon ne kiya tha.",
  "added unsupported claim: review by 12 independent scientists"),
 ("Martin Parry said that what began with a single unfortunate error over Himalayan glaciers had become a clamour without substance.",
  "مارٹن پیری نے کہا کہ جو بات ہمالیائی گلیشیئرز کے بارے میں ایک بدقسمت غلطی سے شروع ہوئی تھی وہ ایک بے معنی شور بن گئی تھی۔",
  "Martin Parry ne kaha ke jo baat Himalayai glaciers ke baare mein aik badqismat ghalti se shuru hui thi woh aik be-maani shor ban gayi thi.",
  "talks about the Himalayan glacier error, not the verdict on other errors"),
 ("After the controversy over the IPCC report, attention turned to a number of other alleged mistakes beyond the first one. " + c_en +
  " Put differently, those additional claimed errors were, for the most part, baseless, and they did not matter much to the overall assessment. To repeat the verdict plainly, they were generally unfounded and also marginal to the assessment.",
  "آئی پی سی سی رپورٹ پر تنازع کے بعد، پہلی غلطی کے علاوہ کئی دیگر مبینہ غلطیوں کی طرف توجہ گئی۔ " + c_ur +
  " دوسرے الفاظ میں، وہ اضافی دعویٰ کردہ غلطیاں زیادہ تر بے بنیاد تھیں، اور مجموعی جائزے کے لیے ان کی کوئی خاص اہمیت نہیں تھی۔ فیصلے کو صاف الفاظ میں دہرائیں تو، وہ عام طور پر بے بنیاد اور جائزے کے لحاظ سے غیر اہم بھی تھیں۔",
  "IPCC report par tanaza ke baad, pehli ghalti ke ilawa kai deegar mubayyana ghaltiyon ki taraf tawajjo gayi. " + c_rom +
  " Doosre alfaaz mein, woh izafi daawa karda ghaltiyan zyada tar be-buniyad thin, aur majmooi jaizay ke liye un ki koi khaas ahmiyat nahin thi. Faislay ko saaf alfaaz mein dohraein to, woh aam taur par be-buniyad aur jaizay ke lihaaz se ghair aham bhi thin.",
  ""),
]))

# 51
c_en = "Legislation can be blocked by a majority in Parliament, a minority in the Council, and a majority in the Commission."
c_ur = "قانون سازی کو پارلیمنٹ میں اکثریت، کونسل میں اقلیت، اور کمیشن میں اکثریت کے ذریعے روکا جا سکتا ہے۔"
c_rom = "Qanoon saazi ko Parliament mein aksariyat, Council mein aqliyat, aur Commission mein aksariyat ke zariye roka ja sakta hai."
D.append(("uqa_572695285951b619008f774c", [
 (c_en, c_ur, c_rom, ""),
 ("Blocking legislation is possible through a Parliament majority, a Council minority, and a Commission majority.",
  "پارلیمنٹ کی اکثریت، کونسل کی اقلیت، اور کمیشن کی اکثریت کے ذریعے قانون سازی کو روکنا ممکن ہے۔",
  "Parliament ki aksariyat, Council ki aqliyat, aur Commission ki aksariyat ke zariye qanoon saazi ko rokna mumkin he.", ""),
 ("Legislation can be blocked by a majority in Parliament and a minority in the Council.",
  "قانون سازی کو پارلیمنٹ میں اکثریت اور کونسل میں اقلیت کے ذریعے روکا جا سکتا ہے۔",
  "Qanoon saazi ko Parliament mein aksariyat aur Council mein aqliyat ke zariye roka ja sakta hai.",
  "removed list item: 'a majority in the Commission'"),
 ("Legislation can be blocked by a majority in Parliament, a majority in the Council, and a majority in the Commission.",
  "قانون سازی کو پارلیمنٹ میں اکثریت، کونسل میں اکثریت، اور کمیشن میں اکثریت کے ذریعے روکا جا سکتا ہے۔",
  "Qanoon saazi ko Parliament mein aksariyat, Council mein aksariyat, aur Commission mein aksariyat ke zariye roka ja sakta hai.",
  "minority in the Council -> majority in the Council"),
 (c_en + " It can also be blocked by a ruling of the European Court of Justice.",
  c_ur + " اسے یورپی عدالتِ انصاف کے فیصلے کے ذریعے بھی روکا جا سکتا ہے۔",
  c_rom + " Isay Europi Adalat-e-Insaf ke faislay ke zariye bhi roka ja sakta hai.",
  "added unsupported claim: can be blocked by European Court of Justice ruling"),
 ("When the institutions cannot agree, a Conciliation Committee of MEPs, ministers and the Commission is convened to try to agree on a joint text.",
  "جب ادارے متفق نہ ہو سکیں تو ایم ای پیز، وزراء اور کمیشن پر مشتمل ایک مصالحتی کمیٹی بلائی جاتی ہے تاکہ ایک مشترکہ متن پر اتفاق کی کوشش کی جا سکے۔",
  "Jab idaray muttafiq na ho sakein to MEPs, wuzara aur Commission par mushtamil aik musalihati committee bulai jati hai taake aik mushtarka matan par ittifaq ki koshish ki ja sake.",
  "talks about the Conciliation Committee"),
 ("In the European Union, changing the law involves several institutions, and each of them has a role in the process. " + c_en +
  " In other words, there are three different points at which a proposal can be stopped. To repeat the answer, a majority in Parliament, a minority in the Council, and a majority in the Commission can each block legislation.",
  "یورپی یونین میں قانون کو تبدیل کرنے میں کئی ادارے شامل ہوتے ہیں، اور ان میں سے ہر ایک کا اس عمل میں کردار ہوتا ہے۔ " + c_ur +
  " دوسرے الفاظ میں، تین مختلف مقامات ہیں جہاں کسی تجویز کو روکا جا سکتا ہے۔ جواب کو دہرائیں تو، پارلیمنٹ میں اکثریت، کونسل میں اقلیت، اور کمیشن میں اکثریت، ان میں سے ہر ایک قانون سازی کو روک سکتی ہے۔",
  "Europi Union mein qanoon ko tabdeel karne mein kai idaray shamil hote hain, aur in mein se har aik ka is amal mein kirdaar hota hai. " + c_rom +
  " Doosre alfaaz mein, teen mukhtalif maqamaat hain jahan kisi tajweez ko roka ja sakta hai. Jawab ko dohraein to, Parliament mein aksariyat, Council mein aqliyat, aur Commission mein aksariyat, in mein se har aik qanoon saazi ko rok sakti hai.",
  ""),
]))

# 52
c_en = "The exceptions are certain entrenched provisions of the Victorian Constitution."
c_ur = "یہ مستثنیات وکٹوریہ کے آئین کی کچھ اینٹرنچڈ دفعات ہیں۔"
c_rom = "Yeh mustasniyat Victoria ke aaeen ki kuch entrenched dafaat hain."
D.append(("uqa_570d2f5bfed7b91900d45cd2", [
 (c_en, c_ur, c_rom, ""),
 ("Certain provisions of Victoria's constitution that are known as entrenched provisions are the exception.",
  "وکٹوریہ کے آئین کی وہ مخصوص دفعات جنہیں اینٹرنچڈ دفعات کہا جاتا ہے، استثنا ہیں۔",
  "Victoria ke aaeen ki woh makhsoos dafaat jinhein entrenched dafaat kaha jata hai, istisna hain.", ""),
 ("The exceptions are certain special provisions of the Victorian Constitution.",
  "یہ مستثنیات وکٹوریہ کے آئین کی کچھ خاص دفعات ہیں۔",
  "Yeh mustasniyat Victoria ke aaeen ki kuch khaas dafaat hain.",
  "made vague: 'entrenched' -> 'special'"),
 ("The exceptions are certain transitional provisions of the Victorian Constitution.",
  "یہ مستثنیات وکٹوریہ کے آئین کی کچھ عبوری دفعات ہیں۔",
  "Yeh mustasniyat Victoria ke aaeen ki kuch uboori dafaat hain.",
  "entrenched -> transitional"),
 (c_en + " There are exactly 12 such entrenched provisions in the constitution.",
  c_ur + " آئین میں ایسی ٹھیک 12 اینٹرنچڈ دفعات ہیں۔",
  c_rom + " Aaeen mein aisi theek 12 entrenched dafaat hain.",
  "added unsupported claim: exactly 12 entrenched provisions"),
 ("Victoria's written constitution was enacted in 1975, but it is based on the 1855 colonial constitution passed by the UK Parliament.",
  "وکٹوریہ کا تحریری آئین 1975 میں نافذ کیا گیا، لیکن یہ 1855 کے نوآبادیاتی آئین پر مبنی ہے جسے برطانوی پارلیمنٹ نے منظور کیا تھا۔",
  "Victoria ka tehreeri aaeen 1975 mein nafiz kiya gaya, lekin yeh 1855 ke nau-abadiyati aaeen par mabni hai jisay Bartanvi Parliament ne manzoor kiya tha.",
  "talks about the constitution's history"),
 ("The Victorian Constitution can generally be amended by the Parliament of Victoria, but not every part of it is treated the same way. " + c_en +
  " In other words, it is the entrenched provisions that need a special procedure before they can be changed. To state the answer once more, the parts that require special consideration to amend are the constitution's entrenched provisions.",
  "وکٹوریہ کے آئین میں عام طور پر وکٹوریہ کی پارلیمنٹ ترمیم کر سکتی ہے، لیکن اس کے ہر حصے کے ساتھ ایک جیسا سلوک نہیں کیا جاتا۔ " + c_ur +
  " دوسرے الفاظ میں، یہ اینٹرنچڈ دفعات ہی ہیں جنہیں تبدیل کرنے سے پہلے خصوصی طریقۂ کار درکار ہوتا ہے۔ جواب کو ایک بار پھر بیان کریں تو، جن حصوں میں ترمیم کے لیے خصوصی غور کی ضرورت ہوتی ہے وہ آئین کی اینٹرنچڈ دفعات ہیں۔",
  "Victoria ke aaeen mein aam taur par Victoria ki Parliament tarmeem kar sakti hai, lekin is ke har hissay ke saath aik jaisa sulook nahin kiya jata. " + c_rom +
  " Doosre alfaaz mein, yeh entrenched dafaat hi hain jinhein tabdeel karne se pehle khusoosi tareeqa-e-kaar darkaar hota hai. Jawab ko aik baar phir bayan karein to, jin hisson mein tarmeem ke liye khusoosi ghaur ki zaroorat hoti hai woh aaeen ki entrenched dafaat hain.",
  ""),
]))

# 53
c_en = "There was a sharp rise in nationalism in Scotland during the late 1960s."
c_ur = "اسکاٹ لینڈ میں قوم پرستی میں تیز اضافہ 1960 کی دہائی کے آخر میں ہوا۔"
c_rom = "Scotland mein qaum parasti mein tez izafa 1960 ki dahai ke aakhir mein hua."
D.append(("uqa_572facb0a23a5019007fc866", [
 (c_en, c_ur, c_rom, ""),
 ("Scottish nationalism surged sharply toward the end of the 1960s.",
  "اسکاٹش قوم پرستی 1960 کی دہائی کے اختتام کے قریب تیزی سے بڑھی۔",
  "Scottish qaum parasti 1960 ki dahai ke ikhtitaam ke qareeb tezi se barhi.", ""),
 ("There was a sharp rise in nationalism in Scotland during the 1960s.",
  "اسکاٹ لینڈ میں قوم پرستی میں تیز اضافہ 1960 کی دہائی میں ہوا۔",
  "Scotland mein qaum parasti mein tez izafa 1960 ki dahai mein hua.",
  "removed qualifier: 'late'"),
 ("There was a sharp rise in nationalism in Scotland during the late 1970s.",
  "اسکاٹ لینڈ میں قوم پرستی میں تیز اضافہ 1970 کی دہائی کے آخر میں ہوا۔",
  "Scotland mein qaum parasti mein tez izafa 1970 ki dahai ke aakhir mein hua.",
  "late 1960s -> late 1970s"),
 (c_en + " This rise was triggered mainly by the discovery of oil in the North Sea.",
  c_ur + " یہ اضافہ بنیادی طور پر بحیرۂ شمال میں تیل کی دریافت کی وجہ سے ہوا۔",
  c_rom + " Yeh izafa buniyadi taur par Behira-e-Shimal mein tail ki daryaft ki wajah se hua.",
  "added unsupported claim: triggered by North Sea oil discovery"),
 ("Suggestions for a devolved Scottish Parliament were made before 1914, but they were shelved due to the outbreak of the First World War.",
  "منتقل شدہ اختیارات والی اسکاٹش پارلیمنٹ کی تجاویز 1914 سے پہلے پیش کی گئی تھیں، لیکن پہلی عالمی جنگ چھڑ جانے کی وجہ سے انہیں مؤخر کر دیا گیا۔",
  "Muntaqil shuda ikhtiyarat wali Scottish Parliament ki tajaweez 1914 se pehle pesh ki gayi thin, lekin pehli aalmi jang chhir jane ki wajah se unhein moakhar kar diya gaya.",
  "talks about pre-1914 devolution proposals"),
 ("Scottish national identity has long been tied to the question of having a Scottish Parliament, and nationalism did not grow at a steady pace. " + c_en +
  " In other words, it was toward the end of the 1960s that nationalism in Scotland grew quickly. To repeat the answer once more, the sharp rise came in the late 1960s.",
  "اسکاٹش قومی شناخت طویل عرصے سے اسکاٹش پارلیمنٹ کے سوال سے جڑی رہی ہے، اور قوم پرستی یکساں رفتار سے نہیں بڑھی۔ " + c_ur +
  " دوسرے الفاظ میں، 1960 کی دہائی کے اختتام کے قریب ہی اسکاٹ لینڈ میں قوم پرستی تیزی سے بڑھی۔ جواب کو ایک بار پھر دہرائیں تو، یہ تیز اضافہ 1960 کی دہائی کے آخر میں ہوا۔",
  "Scottish qaumi shanakht taveel arsay se Scottish Parliament ke sawal se juri rahi hai, aur qaum parasti yaksaan raftaar se nahin barhi. " + c_rom +
  " Doosre alfaaz mein, 1960 ki dahai ke ikhtitaam ke qareeb hi Scotland mein qaum parasti tezi se barhi. Jawab ko aik baar phir dohraein to, yeh tez izafa 1960 ki dahai ke aakhir mein hua.",
  ""),
]))

# 54
c_en = "Many of these protests aim to engage in moral dialogue."
c_ur = "ان میں سے بہت سے احتجاجوں کا مقصد اخلاقی مکالمے میں شامل ہونا ہے۔"
c_rom = "In mein se bohat se ehtijajon ka maqsad akhlaqi mukaalme mein shamil hona hai."
D.append(("uqa_5728e715ff5b5019007da917", [
 (c_en, c_ur, c_rom, ""),
 ("Their aim is to take part in a moral dialogue.",
  "ان کا مقصد ایک اخلاقی مکالمے میں حصہ لینا ہے۔",
  "Un ka maqsad aik akhlaqi mukaalme mein hissa lena he.", ""),
 ("Many of these protests aim to engage in dialogue.",
  "ان میں سے بہت سے احتجاجوں کا مقصد مکالمے میں شامل ہونا ہے۔",
  "In mein se bohat se ehtijajon ka maqsad mukaalme mein shamil hona hai.",
  "removed qualifier: 'moral'"),
 ("Many of these protests aim to engage in economic negotiation.",
  "ان میں سے بہت سے احتجاجوں کا مقصد معاشی مذاکرات میں شامل ہونا ہے۔",
  "In mein se bohat se ehtijajon ka maqsad maashi muzakraat mein shamil hona hai.",
  "moral dialogue -> economic negotiation"),
 (c_en + " Most of them are organized through student unions.",
  c_ur + " ان میں سے زیادہ تر طلبہ یونینز کے ذریعے منظم کیے جاتے ہیں۔",
  c_rom + " In mein se zyada tar talaba unions ke zariye munazzam kiye jate hain.",
  "added unsupported claim: mostly organized through student unions"),
 ("Some forms of civil disobedience, such as refusing to pay taxes, make it harder for a system to function.",
  "سول نافرمانی کی کچھ صورتیں، جیسے ٹیکس ادا کرنے سے انکار، کسی نظام کے لیے کام کرنا مشکل بنا دیتی ہیں۔",
  "Civil nafarmani ki kuch sooratein, jaise tax ada karne se inkaar, kisi nizaam ke liye kaam karna mushkil bana deti hain.",
  "talks about the coercive effect of civil disobedience"),
 ("Civil disobedience can take many forms, and the people who take part in it usually have reasons for what they do. " + c_en +
  " In other words, the purpose behind them is to start a conversation about what is morally right. To repeat the answer plainly, their goal is to engage in moral dialogue.",
  "سول نافرمانی کئی شکلیں اختیار کر سکتی ہے، اور جو لوگ اس میں حصہ لیتے ہیں ان کے پاس عموماً اپنے عمل کی وجوہات ہوتی ہیں۔ " + c_ur +
  " دوسرے الفاظ میں، ان کے پیچھے مقصد اس بارے میں گفتگو شروع کرنا ہے کہ اخلاقی طور پر کیا درست ہے۔ جواب کو صاف الفاظ میں دہرائیں تو، ان کا مقصد اخلاقی مکالمے میں شامل ہونا ہے۔",
  "Civil nafarmani kai shaklein ikhtiyar kar sakti hai, aur jo log is mein hissa lete hain un ke paas umooman apne amal ki wujoohat hoti hain. " + c_rom +
  " Doosre alfaaz mein, in ke peechay maqsad is baare mein guftagu shuru karna hai ke akhlaqi taur par kya durust hai. Jawab ko saaf alfaaz mein dohraein to, un ka maqsad akhlaqi mukaalme mein shamil hona hai.",
  ""),
]))

# 55
c_en = "The papyrus that suggests the Egyptians may have had knowledge of prime numbers is the Rhind papyrus."
c_ur = "وہ پیپائرس جس سے پتا چلتا ہے کہ مصریوں کو شاید پرائم نمبرز کا علم تھا، رائنڈ پیپائرس ہے۔"
c_rom = "Woh papyrus jis se pata chalta hai ke Misriyon ko shayad prime numbers ka ilm tha, Rhind papyrus hai."
D.append(("uqa_572978f91d046914007794d3", [
 (c_en, c_ur, c_rom, ""),
 ("It is called the Rhind papyrus, and it hints that the ancient Egyptians may have known about primes.",
  "اسے رائنڈ پیپائرس کہا جاتا ہے، اور اس سے اشارہ ملتا ہے کہ قدیم مصری شاید پرائم نمبرز کے بارے میں جانتے تھے۔",
  "Isay Rhind papyrus kaha jata he, aur is se ishara milta he ke qadeem Misri shayad prime numbers ke baare mein jante thay.", ""),
 ("The papyrus that suggests the Egyptians may have had knowledge of prime numbers is an ancient Egyptian mathematical papyrus.",
  "وہ پیپائرس جس سے پتا چلتا ہے کہ مصریوں کو شاید پرائم نمبرز کا علم تھا، ایک قدیم مصری ریاضیاتی پیپائرس ہے۔",
  "Woh papyrus jis se pata chalta hai ke Misriyon ko shayad prime numbers ka ilm tha, aik qadeem Misri riyaziyati papyrus hai.",
  "made vague: 'the Rhind papyrus' -> 'an ancient Egyptian mathematical papyrus'"),
 ("The papyrus that suggests the Egyptians may have had knowledge of prime numbers is the Moscow papyrus.",
  "وہ پیپائرس جس سے پتا چلتا ہے کہ مصریوں کو شاید پرائم نمبرز کا علم تھا، ماسکو پیپائرس ہے۔",
  "Woh papyrus jis se pata chalta hai ke Misriyon ko shayad prime numbers ka ilm tha, Moscow papyrus hai.",
  "Rhind papyrus -> Moscow papyrus"),
 (c_en + " It was written around 2500 BC by a scribe named Imhotep.",
  c_ur + " یہ تقریباً 2500 قبل مسیح میں امہوتپ نامی ایک کاتب نے لکھا تھا۔",
  c_rom + " Yeh taqreeban 2500 qabl-e-maseeh mein Imhotep naami aik kaatib ne likha tha.",
  "added unsupported claim: written around 2500 BC by Imhotep"),
 ("The earliest surviving records of the explicit study of prime numbers come from the Ancient Greeks, such as Euclid's Elements.",
  "پرائم نمبرز کے باقاعدہ مطالعے کے قدیم ترین محفوظ ریکارڈ قدیم یونانیوں سے ملتے ہیں، جیسے اقلیدس کی کتاب عناصر۔",
  "Prime numbers ke baqaida mutale ke qadeem tareen mehfooz record qadeem Yunaniyon se milte hain, jaise Uqlaidas ki kitaab Anasir.",
  "talks about Greek records of prime numbers"),
 ("The surviving records of the ancient Egyptians contain hints about their mathematical knowledge, and one document in particular is relevant here. " + c_en +
  " In other words, the Rhind papyrus is the document that points toward an Egyptian awareness of primes. To give the name once more, it is the Rhind papyrus.",
  "قدیم مصریوں کے محفوظ ریکارڈ میں ان کے ریاضیاتی علم کے بارے میں اشارے موجود ہیں، اور یہاں خاص طور پر ایک دستاویز متعلقہ ہے۔ " + c_ur +
  " دوسرے الفاظ میں، رائنڈ پیپائرس وہ دستاویز ہے جو پرائم نمبرز کے بارے میں مصریوں کی آگاہی کی طرف اشارہ کرتی ہے۔ نام کو ایک بار پھر بتائیں تو، یہ رائنڈ پیپائرس ہے۔",
  "Qadeem Misriyon ke mehfooz record mein un ke riyaziyati ilm ke baare mein isharay maujood hain, aur yahan khaas taur par aik dastavez mutalliqa hai. " + c_rom +
  " Doosre alfaaz mein, Rhind papyrus woh dastavez hai jo prime numbers ke baare mein Misriyon ki aagahi ki taraf ishara karti hai. Naam ko aik baar phir batayein to, yeh Rhind papyrus hai.",
  ""),
]))

# 56
c_en = "The Tower Theatre gets its name from a well-known landmark water tower."
c_ur = "ٹاور تھیٹر کا نام ایک مشہور لینڈ مارک واٹر ٹاور سے لیا گیا ہے۔"
c_rom = "Tower Theatre ka naam aik mashhoor landmark water tower se liya gaya hai."
D.append(("uqa_5725dd7d89a1e219009abfec", [
 (c_en, c_ur, c_rom, ""),
 ("The theatre is named after a famous water tower that is a local landmark.",
  "اس تھیٹر کا نام ایک مشہور واٹر ٹاور کے نام پر رکھا گیا ہے جو ایک مقامی لینڈ مارک ہے۔",
  "Is theatre ka naam aik mashhoor water tower ke naam par rakha gaya he jo aik maqami landmark he.", ""),
 ("The Tower Theatre gets its name from a well-known landmark structure.",
  "ٹاور تھیٹر کا نام ایک مشہور لینڈ مارک عمارت سے لیا گیا ہے۔",
  "Tower Theatre ka naam aik mashhoor landmark imarat se liya gaya hai.",
  "made vague: 'water tower' -> 'structure'"),
 ("The Tower Theatre gets its name from a well-known landmark clock tower.",
  "ٹاور تھیٹر کا نام ایک مشہور لینڈ مارک کلاک ٹاور سے لیا گیا ہے۔",
  "Tower Theatre ka naam aik mashhoor landmark clock tower se liya gaya hai.",
  "water tower -> clock tower"),
 (c_en + " The water tower was designed by the same architect who designed the theatre.",
  c_ur + " اس واٹر ٹاور کو اسی آرکیٹیکٹ نے ڈیزائن کیا تھا جس نے تھیٹر کو ڈیزائن کیا۔",
  c_rom + " Is water tower ko usi architect ne design kiya tha jis ne theatre ko design kiya.",
  "added unsupported claim: same architect designed water tower and theatre"),
 ("The Tower Theatre was built in 1939 and is located at Olive and Wishon Avenues in the heart of the Tower District.",
  "ٹاور تھیٹر 1939 میں تعمیر کیا گیا تھا اور یہ ٹاور ڈسٹرکٹ کے مرکز میں اولیو اور وشن ایونیوز پر واقع ہے۔",
  "Tower Theatre 1939 mein tameer kiya gaya tha aur yeh Tower District ke markaz mein Olive aur Wishon Avenues par waqe hai.",
  "talks about the theatre's construction date and location"),
 ("The Tower Theatre is a historic theater in Fresno, and the neighborhood around it, the Tower District, is known by the same name. " + c_en +
  " In other words, the word Tower in the theater's name refers to that water tower. To restate the answer simply, the landmark behind the name is the water tower.",
  "ٹاور تھیٹر فریسنو کا ایک تاریخی تھیٹر ہے، اور اس کے ارد گرد کا محلہ، ٹاور ڈسٹرکٹ، بھی اسی نام سے جانا جاتا ہے۔ " + c_ur +
  " دوسرے الفاظ میں، تھیٹر کے نام میں لفظ ٹاور اسی واٹر ٹاور کی طرف اشارہ کرتا ہے۔ جواب کو سادہ الفاظ میں دہرائیں تو، اس نام کے پیچھے لینڈ مارک واٹر ٹاور ہے۔",
  "Tower Theatre Fresno ka aik tareekhi theatre hai, aur is ke ird gird ka mohalla, Tower District, bhi isi naam se jana jata hai. " + c_rom +
  " Doosre alfaaz mein, theatre ke naam mein lafz Tower isi water tower ki taraf ishara karta hai. Jawab ko saada alfaaz mein dohraein to, is naam ke peechay landmark water tower hai.",
  ""),
]))

# 57
c_en = "The Prohibition agent who was an alumnus of the university is Eliot Ness."
c_ur = "وہ شراب بندی کے ایجنٹ جو اس یونیورسٹی کے سابق طالب علم تھے، ایلیٹ نیس ہیں۔"
c_rom = "Woh sharab bandi ke agent jo is university ke sabiq talib-e-ilm thay, Eliot Ness hain."
D.append(("uqa_57286ab72ca10214002da322", [
 (c_en, c_ur, c_rom, ""),
 ("Eliot Ness, the Prohibition agent, is among the university's alumni.",
  "شراب بندی کے ایجنٹ ایلیٹ نیس اس یونیورسٹی کے سابق طلباء میں شامل ہیں۔",
  "Sharab bandi ke agent Eliot Ness is university ke sabiq talaba mein shamil hain.", ""),
 ("The Prohibition agent who was an alumnus of the university is a famous American lawman.",
  "وہ شراب بندی کے ایجنٹ جو اس یونیورسٹی کے سابق طالب علم تھے، ایک مشہور امریکی قانون نافذ کرنے والے افسر ہیں۔",
  "Woh sharab bandi ke agent jo is university ke sabiq talib-e-ilm thay, aik mashhoor Amriki qanoon nafiz karne wale afsar hain.",
  "made vague: 'Eliot Ness' -> 'a famous American lawman'"),
 ("The Prohibition agent who was an alumnus of the university is Izzy Einstein.",
  "وہ شراب بندی کے ایجنٹ جو اس یونیورسٹی کے سابق طالب علم تھے، اِزی آئن اسٹائن ہیں۔",
  "Woh sharab bandi ke agent jo is university ke sabiq talib-e-ilm thay, Izzy Einstein hain.",
  "Eliot Ness -> Izzy Einstein"),
 (c_en + " After graduating, he also served as head of campus security at the university.",
  c_ur + " گریجویشن کے بعد انہوں نے یونیورسٹی میں کیمپس سیکیورٹی کے سربراہ کے طور پر بھی خدمات انجام دیں۔",
  c_rom + " Graduation ke baad unhon ne university mein campus security ke sarbarah ke taur par bhi khidmaat anjaam dein.",
  "added unsupported claim: served as head of campus security"),
 ("Other notable alumni in government include Attorney General Ramsey Clark and Supreme Court Justice John Paul Stevens.",
  "حکومت کے شعبے میں دیگر نمایاں سابق طلباء میں اٹارنی جنرل رامزے کلارک اور سپریم کورٹ کے جسٹس جان پال اسٹیونز شامل ہیں۔",
  "Hukoomat ke shobay mein deegar numayan sabiq talaba mein Attorney General Ramsey Clark aur Supreme Court ke Justice John Paul Stevens shamil hain.",
  "names other government alumni"),
 ("The university has many notable alumni in the field of government and politics, and one of them did law enforcement work during Prohibition. " + c_en +
  " In other words, among all those graduates, the person who was a Prohibition agent is Eliot Ness. To give the name once more, the answer is Eliot Ness.",
  "اس یونیورسٹی کے حکومت اور سیاست کے شعبے میں بہت سے نمایاں سابق طلباء ہیں، اور ان میں سے ایک نے شراب بندی کے دور میں قانون نافذ کرنے کا کام کیا۔ " + c_ur +
  " دوسرے الفاظ میں، ان تمام گریجویٹس میں سے جو شخص شراب بندی کے ایجنٹ تھے وہ ایلیٹ نیس ہیں۔ نام کو ایک بار پھر بتائیں تو، جواب ایلیٹ نیس ہے۔",
  "Is university ke hukoomat aur siyasat ke shobay mein bohat se numayan sabiq talaba hain, aur in mein se aik ne sharab bandi ke daur mein qanoon nafiz karne ka kaam kiya. " + c_rom +
  " Doosre alfaaz mein, in tamam graduates mein se jo shakhs sharab bandi ke agent thay woh Eliot Ness hain. Naam ko aik baar phir batayein to, jawab Eliot Ness hai.",
  ""),
]))

# 58
c_en = "Animals use oxygen for cellular respiration."
c_ur = "جانور آکسیجن کو خلوی تنفس کے لیے استعمال کرتے ہیں۔"
c_rom = "Janwar oxygen ko khalvi tanaffus ke liye istemaal karte hain."
D.append(("uqa_571c91c8dd7acb1400e4c10e", [
 (c_en, c_ur, c_rom, ""),
 ("In animals, the purpose of oxygen is to carry out respiration at the level of the cells.",
  "جانوروں میں آکسیجن کا مقصد خلیوں کی سطح پر تنفس کا عمل انجام دینا ہے۔",
  "Janwaron mein oxygen ka maqsad khaliyon ki satah par tanaffus ka amal anjaam dena he.", ""),
 ("Animals use oxygen for a biological process.",
  "جانور آکسیجن کو ایک حیاتیاتی عمل کے لیے استعمال کرتے ہیں۔",
  "Janwar oxygen ko aik hayatiyati amal ke liye istemaal karte hain.",
  "made vague: 'cellular respiration' -> 'a biological process'"),
 ("Animals use oxygen for photosynthesis.",
  "جانور آکسیجن کو ضیائی تالیف کے لیے استعمال کرتے ہیں۔",
  "Janwar oxygen ko ziyai taaleef ke liye istemaal karte hain.",
  "cellular respiration -> photosynthesis"),
 (c_en + " They can store enough oxygen in their muscles to last for several days.",
  c_ur + " وہ اپنے پٹھوں میں اتنی آکسیجن ذخیرہ کر سکتے ہیں جو کئی دنوں تک کافی ہو۔",
  c_rom + " Woh apne pathon mein itni oxygen zakheera kar sakte hain jo kai dinon tak kaafi ho.",
  "added unsupported claim: muscles store oxygen for several days"),
 ("The common form of oxygen on Earth is dioxygen, which is a major part of the Earth's atmosphere.",
  "زمین پر آکسیجن کی عام شکل ڈائی آکسیجن ہے، جو زمین کے کرۂ ہوائی کا ایک بڑا حصہ ہے۔",
  "Zameen par oxygen ki aam shakal dioxygen hai, jo zameen ke kura-e-hawai ka aik bara hissa hai.",
  "talks about dioxygen in the atmosphere"),
 ("Oxygen plays an important role for complex forms of life, and animals are one example of such life. " + c_en +
  " In other words, the reason animals need oxygen is so that respiration can take place in their cells. To repeat the answer simply, the purpose is cellular respiration.",
  "آکسیجن زندگی کی پیچیدہ شکلوں کے لیے اہم کردار ادا کرتی ہے، اور جانور ایسی زندگی کی ایک مثال ہیں۔ " + c_ur +
  " دوسرے الفاظ میں، جانوروں کو آکسیجن کی ضرورت اس لیے ہوتی ہے تاکہ ان کے خلیوں میں تنفس کا عمل ہو سکے۔ جواب کو سادہ الفاظ میں دہرائیں تو، اس کا مقصد خلوی تنفس ہے۔",
  "Oxygen zindagi ki pecheeda shaklon ke liye aham kirdaar ada karti hai, aur janwar aisi zindagi ki aik misaal hain. " + c_rom +
  " Doosre alfaaz mein, janwaron ko oxygen ki zaroorat is liye hoti hai taake un ke khaliyon mein tanaffus ka amal ho sake. Jawab ko saada alfaaz mein dohraein to, is ka maqsad khalvi tanaffus hai.",
  ""),
]))

# 59
c_en = "Turabi placed students sympathetic to his views in the university and the military academy."
c_ur = "ترابی نے اپنے خیالات سے ہمدردی رکھنے والے طلباء کو یونیورسٹی اور ملٹری اکیڈمی میں تعینات کیا۔"
c_rom = "Turabi ne apne khayalat se hamdardi rakhne wale talaba ko university aur military academy mein taeenat kiya."
D.append(("uqa_57302700a23a5019007fce8d", [
 (c_en, c_ur, c_rom, ""),
 ("He found places for like-minded students in the university and the military academy.",
  "انہوں نے ہم خیال طلباء کو یونیورسٹی اور ملٹری اکیڈمی میں جگہ دلوائی۔",
  "Unhon ne hum-khayal talaba ko university aur military academy mein jagah dilwai.", ""),
 ("Turabi placed students sympathetic to his views in the university.",
  "ترابی نے اپنے خیالات سے ہمدردی رکھنے والے طلباء کو یونیورسٹی میں تعینات کیا۔",
  "Turabi ne apne khayalat se hamdardi rakhne wale talaba ko university mein taeenat kiya.",
  "removed list item: 'the military academy'"),
 ("Turabi placed students sympathetic to his views in the university and the police academy.",
  "ترابی نے اپنے خیالات سے ہمدردی رکھنے والے طلباء کو یونیورسٹی اور پولیس اکیڈمی میں تعینات کیا۔",
  "Turabi ne apne khayalat se hamdardi rakhne wale talaba ko university aur police academy mein taeenat kiya.",
  "military academy -> police academy"),
 (c_en + " He paid each of these students a monthly salary from party funds.",
  c_ur + " وہ ان میں سے ہر طالب علم کو پارٹی فنڈز سے ماہانہ تنخواہ دیتے تھے۔",
  c_rom + " Woh in mein se har talib-e-ilm ko party funds se mahana tankhwah dete thay.",
  "added unsupported claim: paid students monthly salary from party funds"),
 ("Turabi built a powerful economic base with money from foreign Islamist banking systems, especially those linked with Saudi Arabia.",
  "ترابی نے غیر ملکی اسلام پسند بینکاری نظاموں، خاص طور پر سعودی عرب سے منسلک نظاموں، کے پیسے سے ایک مضبوط معاشی بنیاد قائم کی۔",
  "Turabi ne ghair mulki Islam pasand bankari nizamon, khaas taur par Saudi Arab se munsalik nizamon, ke paise se aik mazboot maashi buniyad qaim ki.",
  "talks about Turabi's economic base"),
 ("Hassan al-Turabi built a cadre of influential loyalists in Sudan while serving as minister of education. " + c_en +
  " In other words, the two places where he put these sympathetic students were the university and the military academy. To repeat the answer, they were placed in the university and the military academy.",
  "حسن الترابی نے وزیرِ تعلیم کے طور پر خدمات انجام دیتے ہوئے سوڈان میں بااثر وفاداروں کا ایک گروہ تیار کیا۔ " + c_ur +
  " دوسرے الفاظ میں، جن دو جگہوں پر انہوں نے ان ہمدرد طلباء کو رکھا وہ یونیورسٹی اور ملٹری اکیڈمی تھیں۔ جواب کو دہرائیں تو، انہیں یونیورسٹی اور ملٹری اکیڈمی میں رکھا گیا۔",
  "Hassan al-Turabi ne Wazir-e-Taleem ke taur par khidmaat anjaam dete hue Sudan mein baa-asar wafadaron ka aik giroh tayyar kiya. " + c_rom +
  " Doosre alfaaz mein, jin do jagahon par unhon ne in hamdard talaba ko rakha woh university aur military academy thin. Jawab ko dohraein to, unhein university aur military academy mein rakha gaya.",
  ""),
]))

# 60
c_en = "The Ottoman Empire was at the height of its power under the reign of Suleiman the Magnificent."
c_ur = "سلطنتِ عثمانیہ اپنی طاقت کے عروج پر سلیمان عالیشان کے دورِ حکومت میں تھی۔"
c_rom = "Saltanat-e-Usmania apni taaqat ke urooj par Suleman Alishan ke daur-e-hukoomat mein thi."
D.append(("uqa_5730bc308ab72b1400f9c73d", [
 (c_en, c_ur, c_rom, ""),
 ("Suleiman the Magnificent was the ruler when the Ottoman Empire reached the peak of its power.",
  "جب سلطنتِ عثمانیہ اپنی طاقت کی انتہا کو پہنچی تو اس وقت حکمران سلیمان عالیشان تھے۔",
  "Jab Saltanat-e-Usmania apni taaqat ki intiha ko pohanchi to us waqt hukmaran Suleman Alishan thay.", ""),
 ("The Ottoman Empire was at the height of its power under the reign of a 16th-century Ottoman sultan.",
  "سلطنتِ عثمانیہ اپنی طاقت کے عروج پر 16ویں صدی کے ایک عثمانی سلطان کے دورِ حکومت میں تھی۔",
  "Saltanat-e-Usmania apni taaqat ke urooj par 16wein sadi ke aik Usmani sultan ke daur-e-hukoomat mein thi.",
  "made vague: 'Suleiman the Magnificent' -> 'a 16th-century Ottoman sultan'"),
 ("The Ottoman Empire was at the height of its power under the reign of Mehmed the Conqueror.",
  "سلطنتِ عثمانیہ اپنی طاقت کے عروج پر محمد فاتح کے دورِ حکومت میں تھی۔",
  "Saltanat-e-Usmania apni taaqat ke urooj par Muhammad Fateh ke daur-e-hukoomat mein thi.",
  "Suleiman the Magnificent -> Mehmed the Conqueror"),
 (c_en + " Suleiman was the first Ottoman ruler to take the title of caliph.",
  c_ur + " سلیمان پہلے عثمانی حکمران تھے جنہوں نے خلیفہ کا لقب اختیار کیا۔",
  c_rom + " Suleman pehle Usmani hukmaran thay jinhon ne khalifa ka laqab ikhtiyar kiya.",
  "added unsupported claim: first Ottoman ruler to take title of caliph"),
 ("At the beginning of the 17th century, the Ottoman Empire contained 32 provinces and numerous vassal states.",
  "17ویں صدی کے آغاز میں سلطنتِ عثمانیہ میں 32 صوبے اور متعدد باجگزار ریاستیں شامل تھیں۔",
  "17wein sadi ke aaghaz mein Saltanat-e-Usmania mein 32 soobay aur mutaddid baajguzar riyasatein shamil thin.",
  "talks about the empire's provinces in the 17th century"),
 ("The Ottoman Empire lasted from 1299 to 1923, and its power was not the same throughout that long history. " + c_en +
  " In other words, the ruler during the empire's strongest period was Suleiman the Magnificent. To give the answer once more, it was Suleiman the Magnificent who reigned over the empire when it was at its most powerful.",
  "سلطنتِ عثمانیہ 1299 سے 1923 تک قائم رہی، اور اس طویل تاریخ میں اس کی طاقت ہمیشہ ایک جیسی نہیں رہی۔ " + c_ur +
  " دوسرے الفاظ میں، سلطنت کے سب سے مضبوط دور میں حکمران سلیمان عالیشان تھے۔ جواب کو ایک بار پھر بتائیں تو، سلیمان عالیشان ہی تھے جنہوں نے سلطنت پر اس وقت حکومت کی جب وہ سب سے زیادہ طاقتور تھی۔",
  "Saltanat-e-Usmania 1299 se 1923 tak qaim rahi, aur is taveel tareekh mein is ki taaqat hamesha aik jaisi nahin rahi. " + c_rom +
  " Doosre alfaaz mein, saltanat ke sab se mazboot daur mein hukmaran Suleman Alishan thay. Jawab ko aik baar phir batayein to, Suleman Alishan hi thay jinhon ne saltanat par us waqt hukoomat ki jab woh sab se zyada taaqatwar thi.",
  ""),
]))

out = str(__import__("pathlib").Path(__file__).resolve().parents[1] / "batch_4.jsonl")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for qid, rows in D:
        assert len(rows) == 7, qid
        for (v, lab), (en, ur, rom, note) in zip(VARIANTS, rows):
            f.write(json.dumps({"qid": qid, "variant": v, "gold_label": lab, "en": en, "ur": ur, "rom": rom, "note": note}, ensure_ascii=False) + "\n")
print("written", sum(len(r) for _, r in D))
