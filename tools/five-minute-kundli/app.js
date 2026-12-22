
/* ============================================================
   ASTRONOMY ENGINE  (pure JS, sidereal / Lahiri)
   ============================================================ */
const D2R=Math.PI/180, R2D=180/Math.PI;
const norm360=x=>((x%360)+360)%360;
const sind=x=>Math.sin(x*D2R), cosd=x=>Math.cos(x*D2R), tand=x=>Math.tan(x*D2R);

function julianDay(y,m,d,hourUT){
  if(m<=2){y-=1;m+=12;}
  const A=Math.floor(y/100), B=2-A+Math.floor(A/4);
  return Math.floor(365.25*(y+4716))+Math.floor(30.6001*(m+1))+d+B-1524.5+hourUT/24;
}
function lahiri(JD){ const t=(JD-2451545.0)/365.25; return 23.853+0.0139552*t; }

function sunLong(T){
  const L0=norm360(280.46646+36000.76983*T+0.0003032*T*T);
  const M=norm360(357.52911+35999.05029*T-0.0001537*T*T);
  const C=(1.914602-0.004817*T-0.000014*T*T)*sind(M)+(0.019993-0.000101*T)*sind(2*M)+0.000289*sind(3*M);
  const omega=125.04-1934.136*T;
  return norm360(L0+C-0.00569-0.00478*sind(omega));
}

// Moon — truncated Meeus (ch.47), tropical equinox-of-date
const MOON_TERMS=[
 [6288774,0,0,1,0],[1274027,2,0,-1,0],[658314,2,0,0,0],[213618,0,0,2,0],
 [-185116,0,1,0,0],[-114332,0,0,0,2],[58793,2,0,-2,0],[57066,2,-1,-1,0],
 [53322,2,0,1,0],[45758,2,-1,0,0],[-40923,0,1,-1,0],[-34720,1,0,0,0],
 [-30383,0,1,1,0],[15327,2,0,-3,0],[-12528,0,0,1,2],[10980,0,0,1,-2],
 [10675,4,0,-1,0],[10034,0,0,3,0],[8548,4,0,-2,0],[-7888,2,1,-1,0],
 [-6766,2,1,0,0],[-5163,1,0,-1,0],[4987,1,1,0,0],[4036,2,-1,1,0],
 [3994,2,0,2,0],[3861,4,0,0,0],[3665,2,0,-2,2],[-2689,0,1,2,0],
 [-2602,2,0,-1,2],[2390,2,-1,-2,0],[-2348,1,0,1,0],[2236,2,-2,0,0],
 [-2120,0,1,-2,0],[-1773,2,0,1,-2],[-1595,2,0,0,2],[1215,4,-1,-1,0],
 [-1110,0,0,2,2],[-892,3,0,-1,0],[-810,2,1,1,0],[759,4,-1,-2,0]
];
function moonLong(T){
  const Lp=norm360(218.3164477+481267.88123421*T-0.0015786*T*T+T*T*T/538841-T*T*T*T/65194000);
  const D=norm360(297.8501921+445267.1114034*T-0.0018819*T*T+T*T*T/545868-T*T*T*T/113065000);
  const M=norm360(357.5291092+35999.0502909*T-0.0001536*T*T+T*T*T/24490000);
  const Mp=norm360(134.9633964+477198.8675055*T+0.0087414*T*T+T*T*T/69699-T*T*T*T/14712000);
  const F=norm360(93.2720950+483202.0175233*T-0.0036539*T*T-T*T*T/3526000+T*T*T*T/863310000);
  const A1=norm360(119.75+131.849*T), A2=norm360(53.09+479264.290*T);
  const E=1-0.002516*T-0.0000074*T*T;
  let s=0;
  for(const t of MOON_TERMS){
    let f=Math.pow(E,Math.abs(t[2]));
    s+=t[0]*f*sind(t[1]*D+t[2]*M+t[3]*Mp+t[4]*F);
  }
  s+=3958*sind(A1)+1962*sind(Lp-F)+318*sind(A2);
  return norm360(Lp+s/1e6);
}

function meanNode(T){ // Rahu (mean ascending node), tropical
  return norm360(125.0445479-1934.1362891*T+0.0020754*T*T+T*T*T/467441-T*T*T*T/60616000);
}

// Planets — JPL Keplerian elements (1800–2050), per century from J2000
const EL={
 Mercury:[0.38709927,0.00000037,0.20563593,0.00001906,7.00497902,-0.00594749,252.25032350,149472.67411175,77.45779628,0.16047689,48.33076593,-0.12534081],
 Venus:[0.72333566,0.00000390,0.00677672,-0.00004107,3.39467605,-0.00078890,181.97909950,58517.81538729,131.60246718,0.00268329,76.67984255,-0.27769418],
 Earth:[1.00000261,0.00000562,0.01671123,-0.00004392,-0.00001531,-0.01294668,100.46457166,35999.37244981,102.93768193,0.32327364,0.0,0.0],
 Mars:[1.52371034,0.00001847,0.09339410,0.00007882,1.84969142,-0.00813131,-4.55343205,19140.30268499,-23.94362959,0.44441088,49.55953891,-0.29257343],
 Jupiter:[5.20288700,-0.00011607,0.04838624,-0.00013253,1.30439695,-0.00183714,34.39644051,3034.74612775,14.72847983,0.21252668,100.47390909,0.20469106],
 Saturn:[9.53667594,-0.00125060,0.05386179,-0.00050991,2.48599187,0.00193609,49.95424423,1222.49362201,92.59887831,-0.41897216,113.66242448,-0.28867794]
};
function kepler(M,e){let E=M;for(let i=0;i<8;i++)E=E-(E-e*Math.sin(E)-M)/(1-e*Math.cos(E));return E;}
function helio(p,T){
  const e0=EL[p];
  const a=e0[0]+e0[1]*T, e=e0[2]+e0[3]*T, I=e0[4]+e0[5]*T,
        L=e0[6]+e0[7]*T, wbar=e0[8]+e0[9]*T, O=e0[10]+e0[11]*T;
  let M=((L-wbar)%360+540)%360-180;
  const E=kepler(M*D2R,e);
  const xp=a*(Math.cos(E)-e), yp=a*Math.sqrt(1-e*e)*Math.sin(E);
  const w=(wbar-O)*D2R, Or=O*D2R, Ir=I*D2R;
  const cw=Math.cos(w),sw=Math.sin(w),cO=Math.cos(Or),sO=Math.sin(Or),cI=Math.cos(Ir),sI=Math.sin(Ir);
  return {
    x:(cw*cO-sw*sO*cI)*xp+(-sw*cO-cw*sO*cI)*yp,
    y:(cw*sO+sw*cO*cI)*xp+(-sw*sO+cw*cO*cI)*yp,
    z:(sw*sI)*xp+(cw*sI)*yp
  };
}
function planetLong(p,T){
  const pl=helio(p,T), ea=helio('Earth',T);
  const gx=pl.x-ea.x, gy=pl.y-ea.y;
  const prec=(5028.796195*T+1.1054348*T*T)/3600;
  return norm360(Math.atan2(gy,gx)*R2D+prec);
}

function ascendant(JD,T,latDeg,lonEast){
  const gmst=norm360(280.46061837+360.98564736629*(JD-2451545.0)+0.000387933*T*T-T*T*T/38710000);
  const ramc=norm360(gmst+lonEast)*D2R;
  const eps=(23.4392911-0.0130042*T-0.00000016*T*T+0.000000504*T*T*T)*D2R;
  const lat=latDeg*D2R;
  let asc=Math.atan2(Math.cos(ramc), -(Math.sin(ramc)*Math.cos(eps)+Math.tan(lat)*Math.sin(eps)));
  return norm360(asc*R2D);
}

/* ============================================================
   VEDIC REFERENCE DATA
   ============================================================ */
const SIGNS=[
 {n:'Aries',dev:'मेष',lord:'Mars',el:'Fire'},
 {n:'Taurus',dev:'वृषभ',lord:'Venus',el:'Earth'},
 {n:'Gemini',dev:'मिथुन',lord:'Mercury',el:'Air'},
 {n:'Cancer',dev:'कर्क',lord:'Moon',el:'Water'},
 {n:'Leo',dev:'सिंह',lord:'Sun',el:'Fire'},
 {n:'Virgo',dev:'कन्या',lord:'Mercury',el:'Earth'},
 {n:'Libra',dev:'तुला',lord:'Venus',el:'Air'},
 {n:'Scorpio',dev:'वृश्चिक',lord:'Mars',el:'Water'},
 {n:'Sagittarius',dev:'धनु',lord:'Jupiter',el:'Fire'},
 {n:'Capricorn',dev:'मकर',lord:'Saturn',el:'Earth'},
 {n:'Aquarius',dev:'कुम्भ',lord:'Saturn',el:'Air'},
 {n:'Pisces',dev:'मीन',lord:'Jupiter',el:'Water'}
];
const NAK=[
 ['Ashwini','Ketu','अश्विनी'],['Bharani','Venus','भरणी'],['Krittika','Sun','कृत्तिका'],
 ['Rohini','Moon','रोहिणी'],['Mrigashira','Mars','मृगशिरा'],['Ardra','Rahu','आर्द्रा'],
 ['Punarvasu','Jupiter','पुनर्वसु'],['Pushya','Saturn','पुष्य'],['Ashlesha','Mercury','आश्लेषा'],
 ['Magha','Ketu','मघा'],['Purva Phalguni','Venus','पूर्व फाल्गुनी'],['Uttara Phalguni','Sun','उत्तर फाल्गुनी'],
 ['Hasta','Moon','हस्त'],['Chitra','Mars','चित्रा'],['Swati','Rahu','स्वाति'],
 ['Vishakha','Jupiter','विशाखा'],['Anuradha','Saturn','अनुराधा'],['Jyeshtha','Mercury','ज्येष्ठा'],
 ['Mula','Ketu','मूल'],['Purva Ashadha','Venus','पूर्वाषाढ़ा'],['Uttara Ashadha','Sun','उत्तराषाढ़ा'],
 ['Shravana','Moon','श्रवण'],['Dhanishta','Mars','धनिष्ठा'],['Shatabhisha','Rahu','शतभिषा'],
 ['Purva Bhadrapada','Jupiter','पूर्व भाद्रपद'],['Uttara Bhadrapada','Saturn','उत्तर भाद्रपद'],['Revati','Mercury','रेवती']
];
const DLORDS=['Ketu','Venus','Sun','Moon','Mars','Rahu','Jupiter','Saturn','Mercury'];
const DYEARS={Ketu:7,Venus:20,Sun:6,Moon:10,Mars:7,Rahu:18,Jupiter:16,Saturn:19,Mercury:17};

const GRAHA={
 Sun:{ab:'Su',dev:'सूर्य',exalt:0,debil:6,own:[4]},
 Moon:{ab:'Mo',dev:'चंद्र',exalt:1,debil:7,own:[3]},
 Mars:{ab:'Ma',dev:'मंगल',exalt:9,debil:3,own:[0,7]},
 Mercury:{ab:'Me',dev:'बुध',exalt:5,debil:11,own:[2,5]},
 Jupiter:{ab:'Ju',dev:'गुरु',exalt:3,debil:9,own:[8,11]},
 Venus:{ab:'Ve',dev:'शुक्र',exalt:11,debil:5,own:[1,6]},
 Saturn:{ab:'Sa',dev:'शनि',exalt:6,debil:0,own:[9,10]},
 Rahu:{ab:'Ra',dev:'राहु',exalt:-1,debil:-1,own:[]},
 Ketu:{ab:'Ke',dev:'केतु',exalt:-1,debil:-1,own:[]}
};
const PLANET_ORDER=['Sun','Moon','Mars','Mercury','Jupiter','Venus','Saturn','Rahu','Ketu'];

/* Reading content -------------------------------------------------- */
// Lagna (rising sign) — nature
const LAGNA={
 en:["bold, direct and quick to start things — you lead from the front and dislike waiting.",
 "steady, patient and comfort-loving — you build slowly but hold what you gain.",
 "curious, talkative and mentally restless — you need variety and learn fast.",
 "sensitive, caring and home-rooted — your moods run deep and your memory is long.",
 "warm, proud and naturally noticed — you carry authority and want to be respected.",
 "precise, practical and analytical — you notice details others miss and like to be useful.",
 "balanced, charming and fairness-minded — you read people well and avoid conflict.",
 "intense, private and strong-willed — you feel deeply and don't forget easily.",
 "optimistic, honest and freedom-loving — you think big and speak your truth.",
 "disciplined, ambitious and serious — you climb steadily and respect hard work.",
 "independent, unconventional and humane — you think ahead of your time.",
 "gentle, imaginative and compassionate — you feel the unseen and give easily."],
 hi:["bold aur direct ho — bina ruke aage badhte ho, leader wali energy hai.",
 "shaant aur patient ho — slow chalte ho par jo paaya use sambhaalte ho.",
 "curious aur baatuni ho — variety chahiye, naye kaam jaldi seekh lete ho.",
 "sensitive aur ghar-parivaar wale ho — mood gehra hota hai, yaad lambi rehti hai.",
 "warm aur self-respect wale ho — authority natural hai, izzat chahiye.",
 "practical aur detail-wale ho — choti cheezein pakad lete ho, useful banna pasand.",
 "balanced aur charming ho — logon ko padh lete ho, jhagda avoid karte ho.",
 "intense aur private ho — gehra feel karte ho, jaldi bhulte nahi.",
 "optimistic aur seedhe-saadhe honest ho — bade sochte ho, sach bolte ho.",
 "disciplined aur ambitious ho — dheere par pakke step lete ho, mehnat ki izzat.",
 "independent aur alag soch wale ho — apne time se aage chalte ho.",
 "soft aur imaginative ho — andar se daya bahut, dil se dete ho."]
};
// Moon sign — mind / emotions
const MOON_MIND={
 en:["Your mind moves fast and wants action; calm comes through movement, not sitting still.",
 "Your mind seeks security and steadiness; you settle once you feel safe and provided for.",
 "Your mind is busy and dual — many thoughts at once; talking and learning soothe you.",
 "Your feelings are tidal — strong and changing; you nurture others and need emotional safety.",
 "Your heart wants to shine and be appreciated; recognition steadies your mood.",
 "Your mind worries and refines; once organised, you feel at peace.",
 "Your mind needs harmony and company; conflict unsettles you quickly.",
 "Your emotions run deep and guarded; you trust slowly but completely.",
 "Your mind is hopeful and seeking meaning; you feel best when free and learning.",
 "Your mind is serious and self-reliant; you carry responsibility well but can feel alone.",
 "Your mind is detached and broad; you care for many but keep an inner distance.",
 "Your mind is dreamy and merciful; you absorb others' feelings easily."],
 hi:["Mann tej chalta hai, action chahiye — shaanti baith ke nahi, kuch karke milti hai.",
 "Mann security dhoondta hai — jab safe feel karte ho tabhi settle hote ho.",
 "Mann mein ek saath kai baatein — baat-cheet aur seekhna sukoon deta hai.",
 "Bhavnaayein lehron jaisi — gehri aur badalti; doosron ka khayal rakhte ho.",
 "Dil chahta hai chamke aur appreciate ho — taarif se mood set ho jaata hai.",
 "Mann tension leta aur sudhaarta hai — jab cheezein organised hon, tabhi chain.",
 "Mann ko harmony aur saath chahiye — jhagda jaldi disturb karta hai.",
 "Bhaav gehre aur chhupe — trust dheere par poora karte ho.",
 "Mann ummeed aur meaning dhoondta — azaad aur seekhte huye best feel karte ho.",
 "Mann serious aur self-reliant — zimmedari uthate ho par akela bhi feel hota hai.",
 "Mann detached aur khula — sabki parwah par andar se thodi doori.",
 "Mann sapno wala aur dayalu — doosron ki feelings jaldi absorb kar lete ho."]
};
// Sun sign — core self (short)
const SUN_CORE={
 en:["a fighter's core — courage and initiative drive you.",
 "a builder's core — stability and value matter most.",
 "a communicator's core — ideas and wit define you.",
 "a nurturer's core — care and belonging drive you.",
 "a ruler's core — dignity and leadership are natural.",
 "a craftsman's core — skill and service define you.",
 "a diplomat's core — balance and beauty guide you.",
 "a researcher's core — depth and power drive you.",
 "a teacher's core — truth and vision guide you.",
 "an achiever's core — duty and results drive you.",
 "a reformer's core — ideals and the collective guide you.",
 "a mystic's core — compassion and surrender guide you."],
 hi:["ladaaku core — himmat aur initiative chalate hain.",
 "builder core — stability aur value sabse zaroori.",
 "communicator core — ideas aur wit pehchaan hain.",
 "caring core — apnapan aur care chalate hain.",
 "raja wala core — dignity aur leadership natural.",
 "kaarigar core — skill aur seva pehchaan.",
 "diplomat core — balance aur sundarta guide karte hain.",
 "khoji core — gehrai aur power chalate hain.",
 "guru core — sach aur vision guide karte hain.",
 "achiever core — duty aur result chalate hain.",
 "reformer core — aadarsh aur samaj guide karte hain.",
 "mystic core — karuna aur samarpan guide karte hain."]
};
// House significations (area of life)
const HOUSES={
 en:["self, health and how you start things","money, family and speech","courage, siblings and effort",
 "home, mother, property and inner peace","children, learning, romance and creativity","work, service, debts and daily health",
 "marriage, partnership and dealings","change, secrets, longevity and the unexpected","luck, dharma, teachers and long journeys",
 "career, status and public action","gains, income, friends and ambitions","loss, spending, foreign lands and release"],
 hi:["khud, sehat aur shuruaat","paisa, parivaar aur vaani","himmat, bhai-behan aur mehnat",
 "ghar, maa, property aur andar ki shaanti","santaan, padhai, prem aur creativity","kaam, seva, karz aur rozana sehat",
 "shaadi, partnership aur len-den","badlav, raaz, aayu aur achanak ghatnaayein","kismat, dharm, guru aur lambi yatra",
 "career, status aur public kaam","laabh, income, dost aur ichhaayein","kharch, vyay, videsh aur mukti"]
};
// Dasha lord — theme + advice + remedy
const DASHA={
 Sun:{en:["a period of visibility, authority and self-assertion","Step into leadership and take ownership; recognition and government/father-linked matters come forward.","Lead, but stay humble — ego clashes are the main risk."],
   hi:["visibility, authority aur khud ko aage rakhne ka time","Leadership lo, ownership lo; pehchaan aur father/government wale kaam aage aate hain.","Lead karo par ego thoda control — warna takraav ho sakta hai."],
   rem:{en:"Offer water to the rising Sun (Sūrya Arghya), favour Sundays, keep your word.",hi:"Subah Surya ko jal chadhao, Sunday shubh, apni baat pe kayam raho."}},
 Moon:{en:["an emotional, people-and-home-centred period","Comfort, the public, women and the mother grow important; mood shapes your year.","Protect your sleep and peace of mind; don't decide big things on a low mood."],
   hi:["emotional, log-aur-ghar wale theme ka time","Sukoon, public, mahilaayein aur maa important ho jaate hain; mood saal banata hai.","Neend aur mann ki shaanti sambhalo; low mood mein bade faisle mat lo."],
   rem:{en:"Keep Mondays light, respect your mother, offer milk/white things, drink enough water.",hi:"Monday halka rakho, maa ka samman, doodh/safed cheezein, paani zyada piyo."}},
 Mars:{en:["a high-energy, push-and-fight period","Drive, property, brothers and bold moves dominate; great for action, risky for temper.","Channel the fire into work or exercise — avoid hasty conflicts and signatures in anger."],
   hi:["high-energy, push-aur-ladai wala time","Drive, property, bhai aur bold kadam haavi; action ke liye badhiya, gusse ke liye risky.","Aag ko kaam ya exercise mein lagao — gusse mein jhagda ya signature mat karo."],
   rem:{en:"Tuesdays for Hanuman, donate red lentils, keep physical discipline, slow your reactions.",hi:"Mangal ko Hanuman, masoor daal daan, physical discipline, react slow karo."}},
 Mercury:{en:["a sharp, business-and-communication period","Trade, study, writing, deals and networks light up; the mind is quick and adaptable.","Use the cleverness for skill and study; don't over-promise or scatter your focus."],
   hi:["sharp, business-aur-communication wala time","Vyapaar, padhai, likhna, deal aur network chamakte hain; dimaag tej aur adjustable.","Cleverness ko skill aur padhai mein lagao; zyada vaade aur dhyaan bikhrana avoid."],
   rem:{en:"Wednesdays for learning, keep your speech honest, green helps, feed cows green fodder.",hi:"Budhwar padhai ka, vaani saaf rakho, hara rang madad, gaay ko hara chaara."}},
 Jupiter:{en:["an expansive, lucky and growth-oriented period","Wisdom, teachers, children, finance and dharma expand; one of the kindest phases.","Say yes to growth and learning, but don't over-spend or over-promise on optimism."],
   hi:["badhne wala, lucky aur growth ka time","Gyaan, guru, santaan, paisa aur dharm badhte hain; sabse achhe phases mein se ek.","Growth aur seekhne ko haan kaho, par over-spend ya zyada vaade mat karo."],
   rem:{en:"Thursdays, respect teachers/elders, turmeric and yellow help, donate chana dal.",hi:"Guruwar, guru/bade-buzurg ka samman, haldi aur peela, chana daal daan."}},
 Venus:{en:["a sweet, relationship-and-comfort period","Love, marriage, art, vehicles, luxury and pleasure rise; warmth and beauty surround you.","Enjoy it, but watch over-indulgence and money slipping through pleasures."],
   hi:["meetha, rishte-aur-comfort wala time","Pyaar, shaadi, kala, gaadi, luxury aur sukh badhte hain; warmth aur sundarta paas.","Enjoy karo par over-indulgence aur shauk mein paisa bahna sambhalo."],
   rem:{en:"Fridays, respect women, white/fragrance suits you, keep relationships honest.",hi:"Shukrawar, mahilaaon ka samman, safed/khushboo suit karti, rishte mein imandari."}},
 Saturn:{en:["a slow, testing but ultimately maturing period","Hard work, discipline, delays and real responsibility; rewards come late but stay.","Be patient and consistent — Saturn punishes shortcuts and pays for honest effort."],
   hi:["slow, testing par maturity wala time","Mehnat, discipline, delay aur asli zimmedari; phal late par tikega.","Patient aur consistent raho — Shani shortcut ko saza aur imandar mehnat ko inaam deta hai."],
   rem:{en:"Saturdays serve the needy, donate black sesame/mustard oil, stay disciplined, Hanuman helps.",hi:"Shaniwar zarooratmand ki seva, kaala til/sarson tel daan, discipline, Hanuman madad."}},
 Rahu:{en:["an ambitious, unconventional and amplifying period","Sudden rises, foreign links, technology, desire and big ambition; reality can blur.","Aim high but stay grounded — avoid shortcuts, gambling and illusions of quick gain."],
   hi:["ambitious, hatke aur cheezein bada karne wala time","Achanak upar, videsh, technology, ichha aur badi ambition; reality dhundhli ho sakti.","Ooncha socho par zameen pe raho — shortcut, satta aur jhoothe quick-gain se bacho."],
   rem:{en:"Stay truthful, worship Durgā, donate to the needy, avoid intoxicants and gambling.",hi:"Sach pe raho, Durga upasna, zarooratmand ko daan, nasha aur satta se door."}},
 Ketu:{en:["a detaching, inward and spiritual period","Endings, letting go, research, mokṣa and sudden insight; the material can feel hollow.","Turn inward — spirituality and skill grow; don't fight the urge to release what's done.","" ],
   hi:["detach, andar-mukhi aur spiritual time","Ant, chhodna, research, moksha aur achanak samajh; material thoda khokhla lagta.","Andar ki taraf jao — spirituality aur skill badhte hain; jo poora ho gaya use chhodo."],
   rem:{en:"Worship Gaṇeśa, feed dogs, practice meditation, keep faith through the fog.",hi:"Ganesh upasna, kutton ko khilao, dhyan karo, dhundh mein bhi vishwas rakho."}}
};
const PLANET_NAMES_HI={Sun:'Sūrya',Moon:'Chandra',Mars:'Maṅgal',Mercury:'Budh',Jupiter:'Guru',Venus:'Śukra',Saturn:'Śani',Rahu:'Rāhu',Ketu:'Ketu'};
// In English the reading says Jupiter, Saturn; in Hinglish it says Guru, Śani. One name per planet in one reading.
const PLANET_HI_NAME=new Proxy({},{get:(_,k)=>(typeof LANG!=='undefined'&&LANG==='en')?(k in PLANET_NAMES_HI?k:undefined):PLANET_NAMES_HI[k]});

// Career field by the planet dominating the 10th house
const CAREER_FIELDS={
 Sun:{en:'leadership, administration, government or politics — work that carries your own name and authority',hi:'leadership, administration, sarkari kaam ya politics — jahan aapka apna naam aur authority ho'},
 Moon:{en:'public-facing work — hospitality, food, care/nursing, real-estate, or anything serving people directly',hi:'public wala kaam — hotel/food, care/nursing, property, ya seedha logon ki seva wala kaam'},
 Mars:{en:'engineering, defence/police, sports, surgery, real-estate, or work with machines, land and tools',hi:'engineering, defence/police, sports, surgery, property, ya machine-zameen-tools wala kaam'},
 Mercury:{en:'business and trade, accounts, writing, IT/software, or any communication-and-analysis role',hi:'business-vyapaar, accounts, writing, IT/software, ya communication-analysis wala role'},
 Jupiter:{en:'teaching, law, finance, advisory or counselling — fields where your knowledge is the product',hi:'teaching, law, finance, advisor ya counselling — jahan aapka gyaan hi product ho'},
 Venus:{en:'arts, design, media, beauty/fashion, entertainment, or luxury and hospitality',hi:'kala, design, media, beauty/fashion, entertainment, ya luxury-hospitality'},
 Saturn:{en:'service, long-term institutions, manufacturing, mining, law, or disciplined skilled trades',hi:'service, lambe-time wale institution, manufacturing, mining, law, ya discipline wale skilled trade'},
 Rahu:{en:'technology, foreign companies, aviation, media, or unconventional new-age fields',hi:'technology, foreign company, aviation, media, ya hatke new-age fields'},
 Ketu:{en:'research, healing, pharma, spirituality, or a specialised technical niche',hi:'research, healing, pharma, spirituality, ya koi specialised technical niche'}
};
// Study stream by the planet behind the 5th house / intelligence
const EDU_STREAM={
 Sun:{en:'management, political science, or medicine',hi:'management, political science, ya medical'},
 Moon:{en:'psychology, hospitality, fine arts or anything people-centred',hi:'psychology, hospitality, fine arts ya people-centric subjects'},
 Mars:{en:'engineering, defence studies, or sports science',hi:'engineering, defence studies, ya sports science'},
 Mercury:{en:'commerce, mathematics, IT/computers or communication',hi:'commerce, maths, IT/computer ya communication'},
 Jupiter:{en:'law, philosophy, finance, or teaching',hi:'law, philosophy, finance, ya teaching'},
 Venus:{en:'arts, design, fashion, or media',hi:'arts, design, fashion, ya media'},
 Saturn:{en:'research, geology, law, or long technical courses that reward patience',hi:'research, geology, law, ya lambe technical course jo patience maangte hain'},
 Rahu:{en:'technology, aviation, or studying abroad',hi:'technology, aviation, ya videsh mein padhai'},
 Ketu:{en:'research, medical niches, or spiritual and esoteric study',hi:'research, medical niche, ya spiritual-esoteric study'}
};
// The pressure each planet brings when it rules the running dasha
const PROBLEM={
 Sun:{en:'ego or authority friction — feeling unrecognised, or clashing with bosses or father',hi:'ego ya authority se takraav — pehchaan na milna, ya boss/pita se takraav'},
 Moon:{en:'emotional ups and downs, overthinking, and an unsettled peace of mind',hi:'emotional ups-downs, zyada sochna, aur mann ki ashanti'},
 Mars:{en:'anger, conflict, haste or injury risk — strong energy with no clear outlet',hi:'gussa, jhagda, jaldbaazi ya chot ka risk — tez energy ka sahi outlet nahi'},
 Mercury:{en:'scattered focus, nervousness, and confusion in decisions or communication',hi:'dhyaan bikhra hua, nervousness, aur faislon/baat-cheet mein confusion'},
 Jupiter:{en:'over-optimism or over-commitment — spreading yourself thin across too many hopes',hi:'zyada optimism ya zyada vaade — khud ko bahut saari ummeedon mein phaila lena'},
 Venus:{en:'over-indulgence, relationship distractions, or money slipping away on comforts',hi:'over-indulgence, rishton ka distraction, ya shauk-comfort mein paisa nikalna'},
 Saturn:{en:'delays, heaviness and extra responsibility — slow, tiring, but maturing progress',hi:'delay, bhaari-pan aur extra zimmedari — slow aur thakaane wali, par maturity wali progress'},
 Rahu:{en:'anxiety, confusion and illusion — chasing too much, too fast',hi:'anxiety, confusion aur bhram — bahut kuch, bahut jaldi paane ki daud'},
 Ketu:{en:'feeling directionless or detached — low motivation and a pull away from material goals',hi:'direction na milna ya detachment — kam motivation aur material goals se door khinchaav'}
};

/* ============================================================
   CALCULATION
   ============================================================ */
function computeChart(o){
  // o: {y,m,d, hour (local decimal), tz, lat, lon, timeKnown}
  const hourUT=o.hour-o.tz;
  const JD=julianDay(o.y,o.m,o.d,hourUT);
  const T=(JD-2451545.0)/36525;
  const ay=lahiri(JD);
  const sid=x=>norm360(x-ay);

  const trop={
    Sun:sunLong(T), Moon:moonLong(T),
    Mars:planetLong('Mars',T), Mercury:planetLong('Mercury',T),
    Jupiter:planetLong('Jupiter',T), Venus:planetLong('Venus',T),
    Saturn:planetLong('Saturn',T)
  };
  const rahuT=meanNode(T);
  const lon={};
  for(const k in trop) lon[k]=sid(trop[k]);
  lon.Rahu=sid(rahuT);
  lon.Ketu=norm360(lon.Rahu+180);

  const ascSid = o.timeKnown ? sid(ascendant(JD,T,o.lat,o.lon)) : sid(ascendant(JD,T,o.lat,o.lon));
  const lagnaSign=Math.floor(ascSid/30); // 0..11

  // build planet records
  const recs={};
  for(const p of PLANET_ORDER){
    const L=lon[p];
    const sign=Math.floor(L/30);
    const nakIdx=Math.floor(L/(360/27));
    const pada=Math.floor((L%(360/27))/(360/108))+1;
    const house=((sign-lagnaSign+12)%12)+1;
    let dignity='';
    const g=GRAHA[p];
    if(g.exalt===sign)dignity='exalted';
    else if(g.debil===sign)dignity='debilitated';
    else if(g.own.includes(sign))dignity='own';
    recs[p]={lon:L,sign,nakIdx,pada,house,dignity,deg:L-sign*30,d9:Math.floor(L/(30/9))%12};
  }

  // dasha
  const moonL=lon.Moon;
  const nakLen=360/27;
  const nakIndex=Math.floor(moonL/nakLen);
  const posInNak=moonL-nakIndex*nakLen;
  const frac=posInNak/nakLen;
  const moonPada=Math.floor(posInNak/(nakLen/4))+1;
  const startIdx=nakIndex%9;
  const balance=DYEARS[DLORDS[startIdx]]*(1-frac);

  const birthMs=Date.UTC(o.y,o.m-1,o.d)+ (o.hour*3600000); // approx local epoch (tz cancels for spans)
  const YR=365.2425*86400000;
  let cursor=birthMs, seq=[];
  for(let i=0;i<9*2;i++){
    const lord=DLORDS[(startIdx+i)%9];
    const yrs=(i===0)?balance:DYEARS[lord];
    const start=cursor, end=cursor+yrs*YR;
    seq.push({lord,start,end,yrs});
    cursor=end;
  }
  const nowMs=Date.now();
  let maha=seq.find(s=>nowMs>=s.start&&nowMs<s.end)||seq[0];
  // antardasha within maha
  let aCursor=maha.start, antar=null, antarList=[];
  const mi=DLORDS.indexOf(maha.lord);
  for(let i=0;i<9;i++){
    const lord=DLORDS[(mi+i)%9];
    const yrs=maha.yrs*(DYEARS[lord]/120);
    const start=aCursor,end=aCursor+yrs*YR;
    antarList.push({lord,start,end});
    if(nowMs>=start&&nowMs<end)antar={lord,start,end};
    aCursor=end;
  }
  if(!antar)antar=antarList[0];
  const nextMaha=seq[seq.indexOf(maha)+1];

  return {JD,ay,ascSid,lagnaSign,d9Lagna:Math.floor(ascSid/(30/9))%12,lon,recs,
    nak:{index:nakIndex,pada:moonPada,frac},
    maha,antar,nextMaha,seq};
}

/* ============================================================
   RENDER: KUNDLI (North-Indian)
   ============================================================ */
const HCENTROID=[[0.5,0.25],[0.25,0.0833],[0.0833,0.25],[0.25,0.5],[0.0833,0.75],[0.25,0.9167],
 [0.5,0.75],[0.75,0.9167],[0.9167,0.75],[0.75,0.5],[0.9167,0.25],[0.75,0.0833]];
function drawKundli(chart,mode){
  const M=16,S=360-2*M;
  const X=u=>M+u*S, Y=v=>M+v*S;
  const refSign = mode==='chandra' ? chart.recs.Moon.sign
                : mode==='navamsa' ? chart.d9Lagna
                : chart.lagnaSign;
  const signOf = p => mode==='navamsa' ? chart.recs[p].d9 : chart.recs[p].sign;
  const lines=[
    [[0,0],[1,0]],[[1,0],[1,1]],[[1,1],[0,1]],[[0,1],[0,0]], // outer
    [[0,0],[1,1]],[[1,0],[0,1]], // diagonals
    [[0.5,0],[1,0.5]],[[1,0.5],[0.5,1]],[[0.5,1],[0,0.5]],[[0,0.5],[0.5,0]] // diamond
  ];
  let svg='';
  svg+=`<rect x="${M}" y="${M}" width="${S}" height="${S}" fill="#FCF7EE"/>`;
  for(const ln of lines){
    svg+=`<line x1="${X(ln[0][0])}" y1="${Y(ln[0][1])}" x2="${X(ln[1][0])}" y2="${Y(ln[1][1])}" stroke="#B08D57" stroke-width="1.4"/>`;
  }
  for(let h=1;h<=12;h++){
    const c=HCENTROID[h-1];
    const cx=X(c[0]), cy=Y(c[1]);
    const sign=((refSign+(h-1))%12);
    svg+=`<text x="${cx}" y="${cy-13}" text-anchor="middle" font-family="Fraunces,serif" font-size="11" fill="#9E2B25" font-weight="600">${sign+1}</text>`;
    const here=[];
    for(const p of PLANET_ORDER){ if(signOf(p)===sign) here.push(p); }
    let labels=here.map(p=>{
      const d = mode==='navamsa' ? '' : chart.recs[p].dignity;
      const mark = d==='exalted'?'↑':d==='debilitated'?'↓':'';
      return GRAHA[p].ab+mark;
    });
    if(sign===refSign) labels.unshift('La');
    const n=labels.length;
    const startY=cy - (n-1)*7 + 2;
    labels.forEach((t,i)=>{
      const isLa=t==='La';
      svg+=`<text x="${cx}" y="${startY+i*14}" text-anchor="middle" font-family="Inter,sans-serif" font-size="11.5" font-weight="600" fill="${isLa?'#B5651D':'#241F2E'}">${t}</text>`;
    });
  }
  return svg;
}

/* ============================================================
   RENDER: READING
   ============================================================ */
let CURRENT=null, LANG='en', LASTMETA=null;

function ordinal(n){var s=["th","st","nd","rd"],v=n%100;return n+(s[(v-20)%10]||s[v]||s[0]);}
function digWord(d,L){
  if(L==='en') return d==='exalted'?'strong (exalted)':d==='debilitated'?'under pressure (debilitated)':d==='own'?'comfortable (own sign)':'of ordinary strength';
  return d==='exalted'?'mazboot (uchcha)':d==='debilitated'?'dabaav mein (neecha)':d==='own'?'apne ghar (comfortable)':'saamaanya bal mein';
}

function renderReading(){
  const c=CURRENT; if(!c)return;
  const L=LANG;
  const lagna=c.lagnaSign, moonSign=c.recs.Moon.sign, sunSign=c.recs.Sun.sign;
  const nak=NAK[c.nak.index];
  const mahaL=c.maha.lord, antarL=c.antar.lord;
  const mahaRec=c.recs[mahaL], dh=DASHA[mahaL];

  const dignityWord=(d)=>{
    if(L==='en') return d==='exalted'?'strong (exalted)':d==='debilitated'?'under pressure (debilitated)':d==='own'?'comfortable (own sign)':'placed';
    return d==='exalted'?'mazboot (uccha)':d==='debilitated'?'dabaav mein (neecha)':d==='own'?'apne ghar mein (comfortable)':'sthit';
  };

  const T={
    nature: L==='en'?'Your nature':'Aapka swabhav',
    natureDev:'स्वभाव',
    mind:L==='en'?'Mind & emotions':'Mann & bhavnaayein', mindDev:'मन',
    career:L==='en'?'Work & money':'Kaam & dhan', careerDev:'कर्म',
    rel:L==='en'?'Relationships':'Rishte', relDev:'संबंध',
    now:L==='en'?'Right now':'Vartmaan samay', nowDev:'दशा',
    rem:L==='en'?'A simple remedy':'Ek saral upaay'
  };

  const naturePara = L==='en'
    ? `With <b>${SIGNS[lagna].n}</b> rising, you come across as ${LAGNA.en[lagna]} Born in <b>${nak[0]}</b> nakṣatra (ruled by ${nak[1]}), there's also ${SUN_CORE.en[sunSign]}`
    : `<b>${SIGNS[lagna].n}</b> lagna ke saath, aap ${LAGNA.hi[lagna]} <b>${nak[0]}</b> nakshatra (${nak[1]} ka) mein paida hue, isliye andar ${SUN_CORE.hi[sunSign]}`;

  const mindPara = L==='en'
    ? `Your Moon sits in <b>${SIGNS[moonSign].n}</b>. ${MOON_MIND.en[moonSign]}`
    : `Aapka Chandra <b>${SIGNS[moonSign].n}</b> mein hai. ${MOON_MIND.hi[moonSign]}`;

  // career: 10th sign + its lord, and dasha lord help
  const tenthSign=(lagna+9)%12;
  const careerPara = L==='en'
    ? `Your 10th house of career falls in <b>${SIGNS[tenthSign].n}</b>, so your public path carries ${/^[aeiou]/i.test(SIGNS[tenthSign].el)?'an':'a'} ${SIGNS[tenthSign].el.toLowerCase()}-element flavour — ${HOUSES.en[mahaRec.house-1]} are emphasised in your work life now. Sun in ${ordinal(c.recs.Sun.house)} house shows where you want to be seen.`
    : `Career ka 10th house <b>${SIGNS[tenthSign].n}</b> mein hai, to aapka public path ${SIGNS[tenthSign].el.toLowerCase()}-element wala hai — abhi kaam mein ${HOUSES.hi[mahaRec.house-1]} pe focus hai. Surya ${c.recs.Sun.house}th house mein — wahin aap dikhna chahte ho.`;

  // relationships: 7th sign + venus
  const seventhSign=(lagna+6)%12;
  const ve=c.recs.Venus;
  const relPara = L==='en'
    ? `Partnership (7th house) shows in <b>${SIGNS[seventhSign].n}</b> — you're drawn to partners who are ${LAGNA.en[seventhSign].split('—')[0].trim().replace(/[.,;]+$/,'')}. Venus, the planet of love, is ${dignityWord(ve.dignity)} in your ${ordinal(ve.house)} house (${HOUSES.en[ve.house-1]}), shading how affection and comfort reach you.`
    : `Shaadi/partnership (7th house) <b>${SIGNS[seventhSign].n}</b> mein — aapko aise partner pasand jo ${LAGNA.hi[seventhSign].split('—')[0].trim()} Shukra (pyaar ka grah) ${ve.house}th house mein ${dignityWord(ve.dignity)} hai (${HOUSES.hi[ve.house-1]}), jo batata hai pyaar aur sukoon kaise aate hain.`;

  const nowPara = L==='en'
    ? `You're running the <b>${PLANET_HI_NAME[mahaL]} mahādaśā</b>, with <b>${PLANET_HI_NAME[antarL]}</b> as the sub-period. This is ${dh.en[0]}. ${PLANET_HI_NAME[mahaL]} is ${dignityWord(mahaRec.dignity)} in your ${ordinal(mahaRec.house)} house, so the theme lands on ${HOUSES.en[mahaRec.house-1]}. ${dh.en[1]} ${dh.en[2]}`
    : `Abhi aapki <b>${PLANET_HI_NAME[mahaL]} mahadasha</b> chal rahi hai, andar <b>${PLANET_HI_NAME[antarL]}</b> ki sub-period. Yeh ${dh.hi[0]} hai. ${PLANET_HI_NAME[mahaL]} aapke ${mahaRec.house}th house mein ${dignityWord(mahaRec.dignity)} — isliye asar ${HOUSES.hi[mahaRec.house-1]} pe. ${dh.hi[1]} ${dh.hi[2]}`;

  const remPara = L==='en'?dh.rem.en:dh.rem.hi;

  const html=`
   <div class="sec"><h3>${T.nature} <span class="dev">${T.natureDev}</span></h3><p>${naturePara}</p></div>
   <div class="sec"><h3>${T.mind} <span class="dev">${T.mindDev}</span></h3><p>${mindPara}</p></div>
   <div class="sec"><h3>${T.career} <span class="dev">${T.careerDev}</span></h3><p>${careerPara}</p></div>
   <div class="sec"><h3>${T.rel} <span class="dev">${T.relDev}</span></h3><p>${relPara}</p></div>
   <div class="sec"><h3>${T.now} <span class="dev">${T.nowDev}</span></h3><p>${nowPara}</p></div>
   <div class="sec"><div class="remedy"><div class="t">${T.rem}</div><p style="margin:0;font-size:14px">${remPara}</p></div></div>
  `;
  document.getElementById('reading').innerHTML=html;
}

/* ============================================================
   COMMON CLIENT QUESTIONS — chart-driven, with daśā timing
   ============================================================ */
const YR_MS=365.2425*86400000;
// The free tool does not name dates. Timing is read in a reading, where it is checked five ways. Set to true to show the dasha windows again.
const SHOW_DATES=false;
function houseLord(c,houseNum){ return SIGNS[(c.lagnaSign+houseNum-1)%12].lord; }
function planetsInHouse(c,h){ return PLANET_ORDER.filter(p=>c.recs[p].house===h); }

// scan upcoming maha→antar periods; return windows whose antardasha lord is in lordSet
function favorableWindows(c,lordSet,opt){
  // A sub-period whose own lord is in the set comes first. A match on the main period alone is used only when no sub-period matches.
  const birth=c.seq[0].start, now=Date.now();
  const hit=[], soft=[];
  for(const maha of c.seq){
    const mi=DLORDS.indexOf(maha.lord);
    let cur=maha.start;
    for(let i=0;i<9;i++){
      const ld=DLORDS[(mi+i)%9];
      const yrs=maha.yrs*(DYEARS[ld]/120);
      const st=cur, en=cur+yrs*YR_MS; cur=en;
      if(en<=now) continue;                         // already passed
      if(opt.minAge && (en-birth)/YR_MS < opt.minAge) continue; // before relevant age
      const w={maha:maha.lord,antar:ld,start:st,end:en,strong:lordSet.has(ld)&&lordSet.has(maha.lord)};
      if(lordSet.has(ld)) hit.push(w);
      else if(opt.allowMaha && lordSet.has(maha.lord)) soft.push(w);
    }
    if(hit.length>=(opt.count||2)+2) break;
  }
  return (hit.length?hit:soft).slice(0,opt.count||2);
}
function fmtWin(ms){return new Date(ms).toLocaleDateString(undefined,{month:'short',year:'numeric'});}

function renderQuestions(){
  const c=CURRENT; if(!c) return; const L=LANG;
  const ageNow=(Date.now()-c.seq[0].start)/YR_MS;
  const lord=n=>houseLord(c,n);
  const ml=c.maha.lord, mr=c.recs[ml];
  const houseArea = (h)=> (L==='en'?HOUSES.en:HOUSES.hi)[h-1];

  /* 1 — Present problem (from running daśā) */
  const dusthana=[6,8,12].includes(mr.house);
  const digNote = mr.dignity==='debilitated'
     ? (L==='en'?` And ${PLANET_HI_NAME[ml]} is under pressure (debilitated) right now, so go gently here and lean on patience.`
                : ` Aur ${PLANET_HI_NAME[ml]} abhi dabaav mein (neecha) hai, isliye yahan thoda sambhal ke chalo aur patience rakho.`)
     : '';
  const dusNote = dusthana
     ? (L==='en'?` This area is a testing zone for you at the moment, so expect some friction before it clears.`
                : ` Yeh area abhi test wala hai, to thodi rukawat ke baad cheezein khulengi.`)
     : '';
  const q1 = L==='en'
    ? `You're running the <b>${PLANET_HI_NAME[ml]}</b> period, and its main pressure is <b>${PROBLEM[ml].en}</b>. It's showing up most around <b>${houseArea(mr.house)}</b> (its house).${dusNote}${digNote} Working <i>with</i> this energy — see the remedy below — settles it fastest.`
    : `Abhi aapki <b>${PLANET_HI_NAME[ml]}</b> period chal rahi hai, aur iski main dikkat hai <b>${PROBLEM[ml].hi}</b>. Yeh sabse zyada <b>${houseArea(mr.house)}</b> ke around dikh rahi hai.${dusNote}${digNote} Is energy ke <i>saath</i> chalo (neeche upaay dekho) — sabse jaldi yahi settle karta hai.`;

  /* 2 — Marriage timing */
  const seventhLord=lord(7), secondLord=lord(2), eleventhLord=lord(11);
  const in7=planetsInHouse(c,7);
  const mset=new Set(['Venus','Jupiter',seventhLord,secondLord,eleventhLord,...in7]);
  const wins=SHOW_DATES?favorableWindows(c,mset,{count:2,minAge:19,allowMaha:true}):[];
  let q2,winsHtml='';
  if(wins.length){
    winsHtml='<div class="win">'+wins.map(w=>
      `<span class="chip"><b>${fmtWin(w.start)} – ${fmtWin(w.end)}</b> · ${PLANET_HI_NAME[w.maha]}/${PLANET_HI_NAME[w.antar]}${w.strong?' ★':''}</span>`).join('')+'</div>';
    q2 = L==='en'
      ? `Marriage tends to come in the daśā of the partnership planets — Venus, Jupiter, your 7th lord <b>${PLANET_HI_NAME[seventhLord]}</b>${in7.length?`, and ${in7.map(p=>PLANET_HI_NAME[p]).join('/')} sitting in your 7th house`:''}. The most supportive upcoming windows are:`
      : `Shaadi aam taur par partnership wale grahon ki daśā mein aati hai — Śukra, Guru, aapke 7th lord <b>${PLANET_HI_NAME[seventhLord]}</b>${in7.length?`, aur 7th house mein baithe ${in7.map(p=>PLANET_HI_NAME[p]).join('/')}`:''}. Sabse supportive aane wale windows:`;
  } else if(!SHOW_DATES){
    q2 = L==='en'
      ? `Marriage tends to come in the periods of the partnership planets: Venus, Jupiter and your 7th lord <b>${PLANET_HI_NAME[seventhLord]}</b>${in7.length?`, and ${in7.map(p=>PLANET_HI_NAME[p]).join('/')} sitting in your 7th house`:''}. This free tool does not name dates. Which period is yours, and the months inside it, is worked out in a reading, where the timing is checked against your marriage chart (D9), the KP sub-lord and the transits. <a href="../../one-question/">Ask “when?” as one question</a>.`
      : `Shaadi aam taur par partnership wale grahon ki daśā mein aati hai: ${PLANET_HI_NAME['Venus']}, ${PLANET_HI_NAME['Jupiter']} aur aapke 7th lord <b>${PLANET_HI_NAME[seventhLord]}</b>${in7.length?`, aur 7th house mein baithe ${in7.map(p=>PLANET_HI_NAME[p]).join('/')}`:''}. Yeh free tool tareekh nahi batata. Kaun sa period aapka hai aur uske andar ke mahine, yeh reading mein D9, KP sub-lord aur gochar se check karke bataye jaate hain. <a href="../../one-question/">“Kab?” ek sawaal mein poochho</a>.`;
  } else {
    q2 = L==='en'
      ? `The clearest partnership-friendly daśā periods fall outside the next stretch shown here — the running ${PLANET_HI_NAME[ml]} phase isn't the prime trigger. Strengthening Venus (see remedies) keeps the door open in the meantime.`
      : `Sabse saaf partnership-friendly daśā abhi dikhaye gaye stretch ke bahar hai — chal rahi ${PLANET_HI_NAME[ml]} phase main trigger nahi hai. Tab tak Śukra ko mazboot karo (upaay dekho), darwaaza khula rehta hai.`;
  }
  const q2note = L==='en'
    ? ` <span style="color:var(--ink-faint)">★ = an especially strong window. These are openings, not exact dates — readiness and effort still matter. If several answers on this page name the same period, it is because one planet’s sub-period runs then and that planet touches all of those areas in your chart.</span>`
    : ` <span style="color:var(--ink-faint)">★ = khaas mazboot window. Ye openings hain, fixed taarikh nahi — taiyari aur koshish bhi maayne rakhti hai.</span>`;

  /* 3 — Career (field + job/business + govt + foreign + timing) */
  const in10=planetsInHouse(c,10), tenthLord=lord(10);
  const careerPlanet = in10[0] || tenthLord;
  const tenthSign=(c.lagnaSign+9)%12;
  const infl=[...in10,tenthLord];
  const bizLean=infl.some(p=>['Mercury','Mars','Rahu','Venus'].includes(p));
  const jobLean=infl.some(p=>['Sun','Saturn'].includes(p));
  const cmode=(bizLean&&!jobLean)?'biz':(jobLean&&!bizLean)?'job':'either';
  const sunR=c.recs.Sun;
  const govt=(tenthLord==='Sun'||in10.includes('Sun'))&&(sunR.dignity==='exalted'||sunR.dignity==='own');
  const foreignJob=in10.includes('Rahu')||c.recs[tenthLord].house===12||lord(12)===tenthLord;
  const cset=new Set(['Sun','Saturn',tenthLord,...in10]);
  const cwin=SHOW_DATES?favorableWindows(c,cset,{count:1,minAge:18,allowMaha:true}):[];
  const cmodeTxt=L==='en'
    ?(cmode==='biz'?' Your 10th leans toward <b>business / independent work</b> more than a regular job.':cmode==='job'?' Your 10th favours a <b>steady job or service</b> over business.':' You can do well in <b>either a job or your own venture</b>.')
    :(cmode==='biz'?' Aapka 10th <b>business / apna kaam</b> ki taraf zyada jhukta hai, naukri se zyada.':cmode==='job'?' Aapka 10th <b>steady naukri ya service</b> ko business se zyada support karta hai.':' Aap <b>naukri ya apna venture</b> dono mein achha kar sakte ho.');
  const govtTxt=govt?(L==='en'?' A strong Sun gives real scope for government or authority roles.':' Mazboot Surya sarkari ya authority wale role ka accha scope deta hai.'):'';
  const forTxt=foreignJob?(L==='en'?' There are clear signs of work with foreign companies or abroad.':' Foreign company ya videsh mein kaam ke saaf sanket hain.'):'';
  const cwinTxt = cwin.length
    ? (L==='en'?` Career rises strongly in <b>${fmtWin(cwin[0].start)} – ${fmtWin(cwin[0].end)}</b> (${PLANET_HI_NAME[cwin[0].maha]}/${PLANET_HI_NAME[cwin[0].antar]}).`
               :` Career strong rise <b>${fmtWin(cwin[0].start)} – ${fmtWin(cwin[0].end)}</b> mein (${PLANET_HI_NAME[cwin[0].maha]}/${PLANET_HI_NAME[cwin[0].antar]}).`)
    : '';
  const q3 = L==='en'
    ? `Your 10th house of career is in <b>${SIGNS[tenthSign].n}</b>, shaped most by <b>${PLANET_HI_NAME[careerPlanet]}</b>, pointing toward <b>${CAREER_FIELDS[careerPlanet].en}</b>.${cmodeTxt}${govtTxt}${forTxt}${cwinTxt}`
    : `Career ka 10th house <b>${SIGNS[tenthSign].n}</b> mein hai, jise sabse zyada <b>${PLANET_HI_NAME[careerPlanet]}</b> shape karta hai — ishara <b>${CAREER_FIELDS[careerPlanet].hi}</b> ki taraf.${cmodeTxt}${govtTxt}${forTxt}${cwinTxt}`;

  /* 4 — Education (stream + higher + abroad + exams + completion + timing) */
  const in5=planetsInHouse(c,5), fifthLord=lord(5), ninthLord=lord(9);
  const eduPlanet = in5[0] || fifthLord;
  const meDig=c.recs.Mercury.dignity, juDig=c.recs.Jupiter.dignity;
  const meWeak = meDig==='debilitated', juWeak = juDig==='debilitated';
  const higher = ['Jupiter','Mercury'].includes(eduPlanet) || ['exalted','own'].includes(juDig) || c.recs[ninthLord].dignity!=='debilitated';
  const abroadEdu = c.recs[fifthLord].house===12 || c.recs[ninthLord].house===12 || in5.includes('Rahu') || planetsInHouse(c,9).includes('Rahu');
  const examEdge = ['Saturn','Mars','Sun'].includes(eduPlanet) || planetsInHouse(c,6).some(p=>['Saturn','Mars'].includes(p));
  const eset=new Set(['Mercury','Jupiter',fifthLord]);
  const ewin=SHOW_DATES?favorableWindows(c,eset,{count:1,minAge:5,allowMaha:true}):[];
  const ewinTxt = ewin.length
    ? (L==='en'?` Study and exams go best during <b>${fmtWin(ewin[0].start)} – ${fmtWin(ewin[0].end)}</b> — line up important courses or tests then.`
               :` Padhai aur exam sabse achhe <b>${fmtWin(ewin[0].start)} – ${fmtWin(ewin[0].end)}</b> mein — important course/test usi time rakho.`)
    : '';
  const higherTxt = higher?(L==='en'?' Higher studies are well supported — going past graduation suits you.':' Higher studies achhe support hain — graduation se aage jaana suit karta hai.'):(L==='en'?' Keep studies practical and skill-focused rather than endlessly long.':' Padhai practical aur skill-focused rakho, bahut lambi mat kheencho.');
  const abroadTxt = abroadEdu?(L==='en'?' Studying abroad is a real possibility.':' Videsh mein padhai ki sachchi possibility hai.'):'';
  const examTxt = examEdge?(L==='en'?' You have the discipline for competitive exams.':' Aapmein competitive exam ke liye discipline hai.'):'';
  const weakTxt = (meWeak||juWeak)
    ? (L==='en'?` Your study planets need support — short focused sessions beat long cramming.`
               :` Aapke study grah ko support chahiye — chhote focused sessions, lambi ratta-maar se behtar.`)
    : (L==='en'?` Your study planets are well-placed, so consistency matters more than extra hours.`
               :` Aapke study grah achhe placed hain, isliye ghanton se zyada consistency maayne rakhti hai.`);
  const q4 = L==='en'
    ? `Your 5th house of intelligence is driven by <b>${PLANET_HI_NAME[eduPlanet]}</b>, which favours <b>${EDU_STREAM[eduPlanet].en}</b>.${higherTxt}${abroadTxt}${examTxt}${weakTxt}${ewinTxt}`
    : `Buddhi ka 5th house <b>${PLANET_HI_NAME[eduPlanet]}</b> chalata hai, jo <b>${EDU_STREAM[eduPlanet].hi}</b> ke liye accha hai.${higherTxt}${abroadTxt}${examTxt}${weakTxt}${ewinTxt}`;

  /* 5 — Manglik / Mangal dosha */
  const mhouses=[1,2,4,7,8,12];
  const marsHL=c.recs.Mars.house;
  const marsSign=c.recs.Mars.sign;
  const marsHM=((marsSign-c.recs.Moon.sign+12)%12)+1;
  const fromLagna=mhouses.includes(marsHL), fromMoon=mhouses.includes(marsHM);
  const isM=fromLagna||fromMoon;
  const cancelled=[0,7,9].includes(marsSign); // Mars in own (Aries/Scorpio) or exalted (Capricorn)
  let sev = (fromLagna&&fromMoon)?'strong':([7,8].includes(marsHL)||[7,8].includes(marsHM))?'moderate':'mild';
  const refTxtEn=[fromLagna?`${ordinal(marsHL)} from Lagna`:'',fromMoon?`${ordinal(marsHM)} from Moon`:''].filter(Boolean).join(' and ');
  let q5;
  if(!isM){
    q5 = L==='en'
      ? `<b>No — not Manglik.</b> Mars sits in the ${ordinal(marsHL)} house, outside the dosha houses (1,2,4,7,8,12), so there's no Mangal dosha to worry about in matching.`
      : `<b>Nahi — Manglik nahi.</b> Mangal ${ordinal(marsHL)} house mein hai, dosha wale gharon (1,2,4,7,8,12) se bahar — to matching mein Mangal dosha ki tension nahi.`;
  } else if(cancelled){
    q5 = L==='en'
      ? `<b>Technically yes, but largely cancelled.</b> Mars is ${refTxtEn}, but it sits in its own/exalted sign (${SIGNS[marsSign].n}), which neutralises most of the dosha. Treat it as mild.`
      : `<b>Technically haan, par kaafi cancel.</b> Mangal ${refTxtEn} hai, par apne/uchcha rashi (${SIGNS[marsSign].n}) mein baitha hai, jo dosha ko zyada-tar khatam kar deta hai. Ise mild maano.`;
  } else {
    q5 = L==='en'
      ? `<b>Yes — Manglik (${sev}).</b> Mars is ${refTxtEn}. Traditional practice is to match with another Manglik (which cancels it), or to do the standard Maṅgal remedies — Tuesdays, Hanuman, red-lentil donation — before fixing a match.`
      : `<b>Haan — Manglik (${sev}).</b> Mangal ${refTxtEn} hai. Parampara ke hisaab se doosre Manglik se match (jo isse cancel karta hai), ya match fix karne se pehle Mangal ke upaay — Mangalwar, Hanuman, masoor daal daan.`;
  }

  const T = L==='en'
    ? ['What is the present problem?','When will I find my partner?','What about career?','What should I do in education?','Are you Manglik?']
    : ['Abhi ki dikkat kya hai?','Partner / shaadi kab?','Career ka kya?','Padhai mein kya karein?','Manglik ho ya nahi?'];

  document.getElementById('questions').innerHTML=`
    <div class="q"><div class="ask"><span class="n">1</span>${T[0]}</div><div class="ans">${q1}</div></div>
    <div class="q"><div class="ask"><span class="n">2</span>${T[1]}</div><div class="ans">${q2}${winsHtml}${wins.length?q2note:''}</div></div>
    <div class="q"><div class="ask"><span class="n">3</span>${T[2]}</div><div class="ans">${q3}</div></div>
    <div class="q"><div class="ask"><span class="n">4</span>${T[3]}</div><div class="ans">${q4}</div></div>
    <div class="q"><div class="ask"><span class="n">5</span>${T[4]}</div><div class="ans">${q5}</div></div>
    ${SHOW_DATES?'':`<div class="q"><div class="ans">${L==='en'
      ? `<b>Want the months for your own question?</b> In a reading I check the timing five ways in your chart before I name a month. <a href="../../one-question/">One question</a> or <a href="../../vedic-kundli-reading.html">the full reading</a>.`
      : `<b>Apne sawaal ke mahine chahiye?</b> Reading mein main timing ko paanch tarah se check karke hi mahina batata hoon. <a href="../../one-question/">Ek sawaal</a> ya <a href="../../vedic-kundli-reading.html">full reading</a>.`}</div></div>`}
  `;
}

/* ============================================================
   COMPLETE LIFE READING — all major life areas (12 bhavas)
   ============================================================ */
function renderLifeAreas(){
  const c=CURRENT; if(!c) return; const L=L0();
  const lord=n=>houseLord(c,n);
  const inH=h=>planetsInHouse(c,h);
  const R=p=>c.recs[p];
  const dw=d=>digWord(d,L);
  const area=h=>(L==='en'?HOUSES.en:HOUSES.hi)[h-1];
  // The lords of the houses concerned come first. General significators (Jupiter, Venus and so on) are used only when no house lord's sub-period is coming.
  const win=(set,opt,extra)=>{if(!SHOW_DATES) return null; let w=favorableWindows(c,set,Object.assign({count:1},opt)); if(!w.length) w=favorableWindows(c,new Set([...set,...(extra||[])]),Object.assign({count:1,allowMaha:true},opt)); return w.length?`${fmtWin(w[0].start)} – ${fmtWin(w[0].end)}`:null;};
  const malefics=p=>['Mars','Saturn','Rahu','Ketu','Sun'].includes(p);
  const items=[];

  // 1. Health
  (()=>{
    const ll=lord(1), r=R(ll);
    const sixth=inH(6).filter(malefics), eighth=inH(8).filter(malefics);
    const vuln=[...sixth,...eighth];
    const t=L==='en'?['Health & body','आरोग्य']:['Aarogya / health','आरोग्य'];
    const a=L==='en'
      ? `Your Lagna lord <b>${PLANET_HI_NAME[ll]}</b> is ${dw(r.dignity)} in the ${ordinal(r.house)} house, giving a ${['exalted','own'].includes(r.dignity)?'naturally robust':'sensitive but manageable'} constitution.${vuln.length?` Keep an eye on the areas of ${vuln.map(p=>PLANET_HI_NAME[p]).join(', ')} (in your 6th/8th).`:''} Routine, sleep and food discipline protect you more than anything.`
      : `Lagna lord <b>${PLANET_HI_NAME[ll]}</b> ${ordinal(r.house)} house mein ${dw(r.dignity)} hai, jisse constitution ${['exalted','own'].includes(r.dignity)?'naturally strong':'sensitive par sambhalने-yogya'} hai.${vuln.length?` ${vuln.map(p=>PLANET_HI_NAME[p]).join(', ')} (6th/8th) wale area pe nazar rakho.`:''} Routine, neend aur khaane ka discipline sabse zyada bachaata hai.`;
    items.push({t,a});
  })();

  // 2. Wealth & finances
  (()=>{
    const l2=lord(2), l11=lord(11), r2=R(l2), r11=R(l11), ju=R('Jupiter');
    const dhana = (r2.house===11||r11.house===2||r2.house===r11.house||[2,11].includes(r2.house)||[2,11].includes(r11.house));
    const w=win(new Set([l2,l11]),{minAge:18},['Jupiter','Venus']);
    const t=L==='en'?['Wealth & finances','धन']:['Dhan / paisa','धन'];
    const a=L==='en'
      ? `Income (11th lord <b>${PLANET_HI_NAME[l11]}</b>) is ${dw(r11.dignity)} in your ${ordinal(r11.house)}, and savings (2nd lord <b>${PLANET_HI_NAME[l2]}</b>) is ${dw(r2.dignity)}. ${dhana?'There is a genuine wealth-building combination here.':'Wealth builds steadily rather than in sudden jumps.'} Jupiter, the money significator, is ${dw(ju.dignity)}.${w?` Finances clearly improve around <b>${w}</b>.`:''}`
      : `Income (11th lord <b>${PLANET_HI_NAME[l11]}</b>) aapke ${ordinal(r11.house)} mein ${dw(r11.dignity)} hai, aur savings (2nd lord <b>${PLANET_HI_NAME[l2]}</b>) ${dw(r2.dignity)}. ${dhana?'Yahan asli wealth-building yog hai.':'Paisa achanak nahi, dheere-dheere banta hai.'} Jupiter (dhan karaka) ${dw(ju.dignity)} hai.${w?` Finances saaf taur par <b>${w}</b> ke aas-paas behtar hote hain.`:''}`;
    items.push({t,a});
  })();

  // 3. Children
  (()=>{
    const l5=lord(5), r5=R(l5), ju=R('Jupiter');
    const afflict=inH(5).filter(p=>['Mars','Saturn','Rahu','Ketu'].includes(p));
    const rng=x=>`${fmtWin(x.start)} – ${fmtWin(x.end)}`;
    const mw=favorableWindows(c,new Set(['Venus','Jupiter',lord(7),lord(2),lord(11),...inH(7)]),{count:1,minAge:19,allowMaha:true})[0];
    const cw=SHOW_DATES?favorableWindows(c,new Set([l5,'Jupiter']),{count:2,minAge:20,allowMaha:true}):[];
    const same=!!(mw&&cw.length&&cw[0].start===mw.start);   // the first period for children is also the first period for marriage
    const pick=same?cw[1]:cw[0];
    const lead=l5==='Jupiter'
      ? (L==='en'?`Your 5th house (children) is led by <b>Jupiter</b>, which is also the planet that stands for children. It is ${dw(ju.dignity)} in your ${ordinal(ju.house)} house.`
                 :`5th house (santaan) ko <b>${PLANET_HI_NAME[l5]}</b> chalata hai, jo santaan ka karaka bhi hai. Yeh aapke ${ordinal(ju.house)} house mein ${dw(ju.dignity)} hai.`)
      : (L==='en'?`Your 5th house (children) is led by <b>${PLANET_HI_NAME[l5]}</b> (${dw(r5.dignity)} in the ${ordinal(r5.house)}). Jupiter, the planet that stands for children, is ${dw(ju.dignity)} in your ${ordinal(ju.house)} house.`
                 :`5th house (santaan) ko <b>${PLANET_HI_NAME[l5]}</b> chalata hai (${ordinal(r5.house)} mein ${dw(r5.dignity)}). ${PLANET_HI_NAME['Jupiter']} (santaan karaka) aapke ${ordinal(ju.house)} house mein ${dw(ju.dignity)} hai.`);
    const when=!cw.length?'':same
      ? (L==='en'?` The period that favours marriage (<b>${rng(mw)}</b>) also favours children.${pick?` If you are not yet married, read the next one for children: <b>${rng(pick)}</b>.`:' If you are not yet married, the timing for children is read after the wedding.'}`
                 :` Jo period shaadi ke liye achha hai (<b>${rng(mw)}</b>) wahi santaan ke liye bhi achha hai.${pick?` Agar abhi shaadi nahi hui, to santaan ke liye agla period dekho: <b>${rng(pick)}</b>.`:' Agar abhi shaadi nahi hui, to santaan ka samay shaadi ke baad dekha jaata hai.'}`)
      : (L==='en'?` The favourable window is around <b>${rng(pick)}</b>.`:` Favourable window <b>${rng(pick)}</b> ke aas-paas.`);
    const t=L==='en'?['Children & progeny','संतान']:['Santaan / children','संतान'];
    const a=L==='en'
      ? `${lead} ${afflict.length?`With ${afflict.map(p=>PLANET_HI_NAME[p]).join('/')} in the 5th, there can be some delay or care needed. It is not a denial.`:'The signs for children are supportive.'}${when}`
      : `${lead} ${afflict.length?`5th mein ${afflict.map(p=>PLANET_HI_NAME[p]).join('/')} hone se thodi der ya extra dhyaan ho sakta hai. Yeh denial nahi hai.`:'Santaan ke sanket supportive hain.'}${when}`;
    items.push({t,a});
  })();

  // 4. Family & parents
  (()=>{
    const mo=R('Moon'), su=R('Sun'), l2=lord(2), r2=R(l2);
    const t=L==='en'?['Family & parents','परिवार']:['Parivaar / family','परिवार'];
    const a=L==='en'
      ? `Family life (2nd lord <b>${PLANET_HI_NAME[l2]}</b>, ${dw(r2.dignity)}) is ${['exalted','own'].includes(r2.dignity)?'a source of strength':'workable with warmth and patience'}. Your bond with mother (Moon ${dw(mo.dignity)} in the ${ordinal(mo.house)}) and father (Sun ${dw(su.dignity)} in the ${ordinal(su.house)}) shapes much of your support system.`
      : `Family life (2nd lord <b>${PLANET_HI_NAME[l2]}</b>, ${dw(r2.dignity)}) ${['exalted','own'].includes(r2.dignity)?'aapki taakat hai':'thodi warmth aur patience se theek rehti hai'}. Maa (Chandra ${dw(mo.dignity)}, ${ordinal(mo.house)}) aur pita (Surya ${dw(su.dignity)}, ${ordinal(su.house)}) ke saath bond aapke support system ko banata hai.`;
    items.push({t,a});
  })();

  // 5. Property & vehicles
  (()=>{
    const l4=lord(4), r4=R(l4), ma=R('Mars'), ve=R('Venus');
    const w=win(new Set([l4]),{minAge:22},['Mars','Venus']);
    const t=L==='en'?['Property & vehicles','भूमि-वाहन']:['Property & vehicle','भूमि-वाहन'];
    const a=L==='en'
      ? `Home and land (4th lord <b>${PLANET_HI_NAME[l4]}</b>, ${dw(r4.dignity)}${l4==='Mars'?'':`; Mars ${dw(ma.dignity)}`}) and vehicles (${l4==='Venus'?'the same planet':`Venus ${dw(ve.dignity)}`}) are ${['exalted','own'].includes(r4.dignity)?'strongly indicated':'achievable with steady effort'}.${w?` A good time to acquire property or a vehicle is around <b>${w}</b>.`:''}`
      : `Ghar-zameen (4th lord <b>${PLANET_HI_NAME[l4]}</b>, ${dw(r4.dignity)}${l4==='Mars'?'':`; ${PLANET_HI_NAME['Mars']} ${dw(ma.dignity)}`}) aur vahan (${l4==='Venus'?'wahi grah':`${PLANET_HI_NAME['Venus']} ${dw(ve.dignity)}`}) ${['exalted','own'].includes(r4.dignity)?'strongly indicated':'steady mehnat se possible'} hain.${w?` Property/vehicle lene ka accha time <b>${w}</b> ke aas-paas.`:''}`;
    items.push({t,a});
  })();

  // 6. Foreign & travel
  (()=>{
    const l12=lord(12), r12=R(l12), rahu=R('Rahu');
    const yes = r12.house!==12 || inH(12).length || rahu.house===12 || [9,12].includes(rahu.house) || inH(9).includes('Rahu');
    const w=win(new Set([l12,lord(9)]),{minAge:18},['Rahu']);
    const t=L==='en'?['Foreign & travel','विदेश यात्रा']:['Videsh / travel','विदेश यात्रा'];
    const a=L==='en'
      ? `Foreign connections (12th lord <b>${PLANET_HI_NAME[l12]}</b> in the ${ordinal(r12.house)}; Rahu in the ${ordinal(rahu.house)}) are ${yes?'clearly present — travel or settling abroad is realistic':'mild — travel happens but settling abroad is less emphasised'}.${w?` Movement is most likely around <b>${w}</b>.`:''}`
      : `Videsh ka yog (12th lord <b>${PLANET_HI_NAME[l12]}</b> ${ordinal(r12.house)} mein; Rahu ${ordinal(rahu.house)} mein) ${yes?'saaf hai — yatra ya videsh mein basna realistic hai':'halka hai — yatra hoti hai par videsh mein basna kam'}.${w?` Movement sabse zyada <b>${w}</b> ke aas-paas.`:''}`;
    items.push({t,a});
  })();

  // 7. Luck & fortune
  (()=>{
    const l9=lord(9), r9=R(l9), ju=R('Jupiter');
    const t=L==='en'?['Luck & fortune','भाग्य']:['Bhagya / luck','भाग्य'];
    const a=L==='en'
      ? `Your fortune (9th lord <b>${PLANET_HI_NAME[l9]}</b>, ${dw(r9.dignity)} in the ${ordinal(r9.house)}; Jupiter ${dw(ju.dignity)}) ${['exalted','own'].includes(r9.dignity)?'is a real asset — luck tends to back your efforts':'rewards effort more than chance — luck follows action'}. Faith, mentors and good intentions noticeably lift you.`
      : `Bhagya (9th lord <b>${PLANET_HI_NAME[l9]}</b>, ${ordinal(r9.house)} mein ${dw(r9.dignity)}; Jupiter ${dw(ju.dignity)}) ${['exalted','own'].includes(r9.dignity)?'asli asset hai — kismat aapki mehnat ka saath deti hai':'chance se zyada mehnat ko phal deta hai — luck action ke peeche aata hai'}. Shraddha, guru aur achhe intentions aapko upar uthaate hain.`;
    items.push({t,a});
  })();

  // 8. Spirituality & dharma
  (()=>{
    const ke=R('Ketu'), ju=R('Jupiter'), l12=R(lord(12));
    const incl = [9,12,1,5].includes(ke.house) || ['exalted','own'].includes(ju.dignity);
    const t=L==='en'?['Spirituality & dharma','धर्म-अध्यात्म']:['Dharm / spirituality','धर्म-अध्यात्म'];
    const a=L==='en'
      ? `With Ketu in the ${ordinal(ke.house)} and Jupiter ${dw(ju.dignity)}, your spiritual side is ${incl?'naturally strong — practice, pilgrimage or study of wisdom suits you':'quiet but present — it deepens with age'}. Daily practice (puja, meditation, or seva) steadies the whole chart.`
      : `Ketu ${ordinal(ke.house)} mein aur Jupiter ${dw(ju.dignity)} ke saath, aapka spiritual side ${incl?'naturally strong hai — sadhana, teerth ya gyaan-adhyayan suit karta hai':'shaant par maujood hai — umar ke saath gehra hota hai'}. Rozana practice (puja, dhyaan ya seva) poori kundli ko sthir karti hai.`;
    items.push({t,a});
  })();

  // 9. Obstacles, enemies & disputes
  (()=>{
    const l6=lord(6), r6=R(l6);
    const w=win(new Set([l6,lord(11)]),{minAge:18});
    const t=L==='en'?['Obstacles & disputes','बाधा-शत्रु']:['Baadha / disputes','बाधा-शत्रु'];
    const a=L==='en'
      ? `Your 6th house of enemies, debts and disputes (lord <b>${PLANET_HI_NAME[l6]}</b>, ${dw(r6.dignity)}) shows ${['exalted','own'].includes(r6.dignity)?'a strong ability to defeat rivals and clear debts':'that conflicts are best handled with patience, not confrontation'}. Avoid lending and legal haste; most troubles ease with patience and steady handling.${w?` Relief tends to come around <b>${w}</b>.`:''}`
      : `6th house (shatru, karz, vivaad; lord <b>${PLANET_HI_NAME[l6]}</b>, ${dw(r6.dignity)}) batata hai ${['exalted','own'].includes(r6.dignity)?'ki aap rivals ko haraane aur karz chukaane mein strong ho':'ki jhagdon ko patience se sambhaalo, takraav se nahi'}. Udhaar aur legal jaldbaazi se bacho; zyadatar dikkatein aage wale supportive period mein halki ho jaati hain.${w?` Rahat <b>${w}</b> ke aas-paas.`:''}`;
    items.push({t,a});
  })();

  document.getElementById('lifeAreas').innerHTML = items.map((it,i)=>
    `<details${i===0?' open':''}><summary>${it.t[0]} <span class="dev">${it.t[1]}</span></summary><div class="lbody">${it.a}</div></details>`
  ).join('');
}
function L0(){return LANG;}
function fmtDate(ms){return fmtWin(ms);}


/* ============================================================
   LIVE TRANSITS (gochar) + SADE SATI — computed for today
   ============================================================ */
function transitChart(dateMs){
  const d=new Date(dateMs);
  const JD=julianDay(d.getUTCFullYear(),d.getUTCMonth()+1,d.getUTCDate(),d.getUTCHours()+d.getUTCMinutes()/60);
  const T=(JD-2451545.0)/36525, ay=lahiri(JD), sid=x=>norm360(x-ay);
  const lon={Sun:sid(sunLong(T)),Moon:sid(moonLong(T)),Mars:sid(planetLong('Mars',T)),
    Mercury:sid(planetLong('Mercury',T)),Jupiter:sid(planetLong('Jupiter',T)),
    Venus:sid(planetLong('Venus',T)),Saturn:sid(planetLong('Saturn',T))};
  lon.Rahu=sid(meanNode(T)); lon.Ketu=norm360(lon.Rahu+180);
  const sign={}; for(const k in lon) sign[k]=Math.floor(lon[k]/30);
  return {lon,sign};
}
function saturnSignOn(dateMs){
  const d=new Date(dateMs);
  const JD=julianDay(d.getUTCFullYear(),d.getUTCMonth()+1,d.getUTCDate(),12);
  const T=(JD-2451545.0)/36525;
  return Math.floor(norm360(planetLong('Saturn',T)-lahiri(JD))/30);
}
function sadeSati(c){
  const moonSign=c.recs.Moon.sign, now=Date.now();
  const inTriad=ms=>{const dd=((saturnSignOn(ms)-moonSign)+12)%12;return dd===11||dd===0||dd===1;};
  const diff=((saturnSignOn(now)-moonSign)+12)%12;
  let phase=null,small=null,start=null,end=null;
  const inSS=(diff===11||diff===0||diff===1);
  if(diff===11)phase='rising'; else if(diff===0)phase='peak'; else if(diff===1)phase='setting';
  if(diff===3)small='kantaka'; if(diff===7)small='ashtama';
  const MO=30*86400000, CAP=9*365*86400000;
  if(inSS){
    let a=now; while(inTriad(a-MO)&&(now-a)<CAP)a-=MO; start=a;
    let b=now; while(inTriad(b+MO)&&(b-now)<CAP)b+=MO; end=b;
  }
  return {moonSign,diff,phase,small,inSS,start,end};
}
const SS_PHASE={
 rising:{en:["Rising phase","Saturn is in the 12th from your Moon — the build-up: extra expenses, disturbed sleep, and a heavier mind. Tie up loose ends and avoid over-stretching."],
         hi:["Shuruaati phase","Shani aapke Chandra se 12वें mein hai — shuruaat: extra kharch, neend mein khalal, aur bhaari mann. Cheezein samete rakho, over-stretch mat karo."]},
 peak:{en:["Peak phase","Saturn is over your Moon — the heaviest 2½ years: mental pressure, health and patience are tested. Stay disciplined, lean on routine and faith.","peak"],
       hi:["Peak phase","Shani aapke Chandra par hai — sabse bhaari 2½ saal: mansik dabaav, sehat aur patience ka test. Discipline rakho, routine aur shraddha ka sahara lo."]},
 setting:{en:["Final phase","Saturn is in the 2nd from your Moon — the tail: focus shifts to money, family and speech, and the weight slowly lifts. Hold steady, the worst is behind.","setting"],
          hi:["Aakhri phase","Shani aapke Chandra se 2re mein hai — poonch: dhyaan paisa, parivaar aur vaani par, aur bojh dheere-dheere halka hota hai. Tike raho, sabse mushkil nikal chuka."]}
};
function renderTransits(){
  const c=CURRENT; if(!c) return; const L=LANG;
  const tr=transitChart(Date.now());
  const moonSign=c.recs.Moon.sign;
  const ss=sadeSati(c);

  // Sade Sati verdict
  let ssHtml;
  if(ss.inSS){
    const ph=SS_PHASE[ss.phase][L];
    const win = ss.start&&ss.end ? `<div class="win"><span class="chip"><b>${fmtDate(ss.start)} – ${fmtDate(ss.end)}</b> · ${L==='en'?'full Sade Sati':'poori Sade Sati'}</span></div>` : '';
    ssHtml=`<div class="ss on"><div class="sslab">${L==='en'?'Sade Sati: ACTIVE':'Sade Sati: CHAL RAHI'} — ${ph[0]}</div><p>${ph[1]}</p>${win}</div>`;
  } else {
    let extra='';
    if(ss.small==='kantaka') extra = L==='en'?' You are in Kaṇṭaka Śani (Saturn 4th from Moon) — a smaller 2½-year test of home and peace.':' Aap Kantaka Shani mein ho (Shani Chandra se 4the) — ghar aur shaanti ka chhota 2½ saal ka test.';
    if(ss.small==='ashtama') extra = L==='en'?' You are in Aṣṭama Śani (Saturn 8th from Moon) — a smaller 2½-year test of health and change.':' Aap Ashtama Shani mein ho (Shani Chandra se 8the) — sehat aur badlav ka chhota 2½ saal ka test.';
    ssHtml=`<div class="ss off"><div class="sslab">${L==='en'?'Sade Sati: not active':'Sade Sati: nahi chal rahi'}</div><p>${L==='en'?'Saturn is not transiting the 12th, 1st or 2nd from your Moon right now, so you are clear of Sade Sati.':'Shani abhi aapke Chandra se 12,1 ya 2re mein nahi hai, to aap Sade Sati se bahar ho.'}${extra}</p></div>`;
  }

  // Jupiter gochar (from Moon)
  const juH=((tr.sign.Jupiter-moonSign)+12)%12+1;
  const juGood=[2,5,7,9,11].includes(juH);
  const juTxt = L==='en'
    ? `Jupiter is transiting the <b>${ordinal(juH)} from your Moon</b> — ${juGood?'a supportive guru gochar; doors open with elders, learning and growth.':'a mixed guru gochar; growth needs patience this year.'}`
    : `Guru aapke Chandra se <b>${juH}वें</b> mein gochar kar raha hai — ${juGood?'supportive guru gochar; bade-buzurg, seekhne aur growth se darwaaze khulte hain.':'mixed guru gochar; is saal growth ko patience chahiye.'}`;

  // transit table (planet, current sign, house from Moon)
  const rows=PLANET_ORDER.map(p=>{
    const s=tr.sign[p], hm=((s-moonSign)+12)%12+1;
    return `<tr><td class="p">${GRAHA[p].ab} <span class="dev">${GRAHA[p].dev}</span></td><td>${SIGNS[s].n} <span class="dev">${SIGNS[s].dev}</span></td><td>${hm}</td></tr>`;
  }).join('');

  document.getElementById('transits').innerHTML=`
    ${ssHtml}
    <p style="margin:14px 0 4px;font-size:14.5px">${juTxt}</p>
    <table class="pl" style="margin-top:10px"><thead><tr><th>${L==='en'?'Graha now':'Graha abhi'}</th><th>${L==='en'?'Transit rāśi':'Gochar rāśi'}</th><th>${L==='en'?'From Moon':'Chandra se'}</th></tr></thead><tbody>${rows}</tbody></table>
    <div class="kundli-cap" style="text-align:left;margin-top:8px">${L==='en'?'Transits read from the Moon (Chandra) · as of':'Gochar Chandra se · aaj ki taarikh'} ${new Date().toLocaleDateString(undefined,{day:'numeric',month:'short',year:'numeric'})}</div>
  `;
}

function showResult(c,meta,keep){
  LASTMETA=meta;
  CURRENT=c;
  document.getElementById('rName').textContent=meta.name||'Unnamed chart';
  document.getElementById('rBorn').textContent=meta.bornStr;

  // snapshot
  const nak=NAK[c.nak.index];
  const snap=[
    {k:'Lagna',v:SIGNS[c.lagnaSign].n,dev:SIGNS[c.lagnaSign].dev,x:'rising sign'},
    {k:'Rāśi',v:SIGNS[c.recs.Moon.sign].n,dev:SIGNS[c.recs.Moon.sign].dev,x:'moon sign'},
    {k:'Nakṣatra',v:nak[0],dev:nak[2],x:'pada '+c.nak.pada},
    {k:'Daśā',v:PLANET_HI_NAME[c.maha.lord],dev:GRAHA[c.maha.lord].dev,x:'now running'}
  ];
  document.getElementById('snap').innerHTML=snap.map(s=>
    `<div class="cell"><div class="k">${s.k}</div><div class="v">${s.v}<small class="dev">${s.dev}</small></div><div class="x">${s.x}</div></div>`).join('');

  // chart
  drawCurrentKundli('lagna');
  document.querySelectorAll('#chartToggle button').forEach(b=>b.classList.toggle('on',b.dataset.mode==='lagna'));

  // planet table
  const rows=PLANET_ORDER.map(p=>{
    const r=c.recs[p];
    const nk=NAK[r.nakIdx];
    let dig='';
    if(r.dignity==='exalted')dig='<span class="dig up">exalt</span>';
    else if(r.dignity==='debilitated')dig='<span class="dig dn">debil</span>';
    else if(r.dignity==='own')dig='<span class="dig own">own</span>';
    return `<tr><td class="p">${GRAHA[p].ab} <span class="dev">${GRAHA[p].dev}</span></td>
      <td>${SIGNS[r.sign].n}${dig}</td><td>${r.house}</td><td>${nk[0]} <span style="color:var(--ink-faint)">·${r.pada}</span></td></tr>`;
  }).join('');
  document.getElementById('plBody').innerHTML=rows;

  // dasha
  document.getElementById('dMaha').textContent=PLANET_HI_NAME[c.maha.lord]+' daśā';
  document.getElementById('dAntar').textContent=PLANET_HI_NAME[c.antar.lord]+' antar';
  document.getElementById('dWhen').textContent=
    `Mahādaśā ${fmtDate(c.maha.start)} – ${fmtDate(c.maha.end)} · sub-period ${fmtDate(c.antar.start)} – ${fmtDate(c.antar.end)}`;
  const prog=Math.min(100,Math.max(0,((Date.now()-c.maha.start)/(c.maha.end-c.maha.start))*100));
  document.getElementById('dBar').style.width=prog.toFixed(0)+'%';
  if(c.nextMaha) document.getElementById('dNext').textContent=
    `Next: ${PLANET_HI_NAME[c.nextMaha.lord]} daśā begins ${fmtDate(c.nextMaha.start)}.`;

  renderQuestions();
  renderTransits();
  renderLifeAreas();
  renderReading();

  const res=document.getElementById('result');
  res.classList.add('show');
  if(!keep) res.scrollIntoView({behavior:'smooth',block:'start'});
}
function drawCurrentKundli(mode){
  document.getElementById('kundli').innerHTML=drawKundli(CURRENT,mode);
  const lead = mode==='chandra' ? 'Chandra (Moon) chart · '
             : mode==='navamsa' ? 'Navāṁśa (D9) — marriage & strength · '
             : 'Lagna chart (D1) · ';
  document.getElementById('kundliCap').textContent = lead+'North-Indian · whole-sign houses';
}

/* ============================================================
   CITIES + UI WIRING
   ============================================================ */
const CITIES=[
 ["Jaipur",26.9124,75.7873],["Delhi",28.6139,77.2090],["Mumbai",19.0760,72.8777],
 ["Kolkata",22.5726,88.3639],["Chennai",13.0827,80.2707],["Bengaluru",12.9716,77.5946],
 ["Hyderabad",17.3850,78.4867],["Ahmedabad",23.0225,72.5714],["Pune",18.5204,73.8567],
 ["Surat",21.1702,72.8311],["Lucknow",26.8467,80.9462],["Kanpur",26.4499,80.3319],
 ["Nagpur",21.1458,79.0882],["Indore",22.7196,75.8577],["Bhopal",23.2599,77.4126],
 ["Patna",25.5941,85.1376],["Vadodara",22.3072,73.1812],["Ludhiana",30.9010,75.8573],
 ["Agra",27.1767,78.0081],["Nashik",19.9975,73.7898],["Meerut",28.9845,77.7064],
 ["Rajkot",22.3039,70.8022],["Varanasi",25.3176,82.9739],["Srinagar",34.0837,74.7973],
 ["Amritsar",31.6340,74.8723],["Jodhpur",26.2389,73.0243],["Udaipur",24.5854,73.7125],
 ["Kota",25.2138,75.8648],["Ajmer",26.4499,74.6399],["Bikaner",28.0229,73.3119],
 ["Chandigarh",30.7333,76.7794],["Guwahati",26.1445,91.7362],["Ranchi",23.3441,85.3096],
 ["Raipur",21.2514,81.6296],["Jabalpur",23.1815,79.9864],["Gwalior",26.2183,78.1828],
 ["Coimbatore",11.0168,76.9558],["Madurai",9.9252,78.1198],["Kochi",9.9312,76.2673],
 ["Thiruvananthapuram",8.5241,76.9366],["Visakhapatnam",17.6868,83.2185],["Vijayawada",16.5062,80.6480],
 ["Dehradun",30.3165,78.0322],["Shimla",31.1048,77.1734],["Jammu",32.7266,74.8570],
 ["Prayagraj",25.4358,81.8463],["Noida",28.5355,77.3910],["Gurugram",28.4595,77.0266],
 ["Mysuru",12.2958,76.6394],["Mangaluru",12.9141,74.8560],["Hubli",15.3647,75.1240],
 ["Aurangabad",19.8762,75.3433],["Solapur",17.6599,75.9064],["Jalandhar",31.3260,75.5762],
 ["Siliguri",26.7271,88.3953],["Bhubaneswar",20.2961,85.8245],["Cuttack",20.4625,85.8830],
 ["Dhanbad",23.7957,86.4304],["Jamshedpur",22.8046,86.2029],["Warangal",17.9689,79.5941],
 ["Tiruchirappalli",10.7905,78.7047],["Salem",11.6643,78.1460],["Bareilly",28.3670,79.4304],
 ["Aligarh",27.8974,78.0880],["Moradabad",28.8386,78.7733],["Gorakhpur",26.7606,83.3732],
 ["Faridabad",28.4089,77.3178],["Ghaziabad",28.6692,77.4538]
];
(function initCities(){
  const sel=document.getElementById('city');
  CITIES.sort((a,b)=>a[0].localeCompare(b[0]));
  let opts='';
  for(const ct of CITIES) opts+=`<option value="${ct[1]},${ct[2]},5.5">${ct[0]}, India</option>`;
  opts+=`<option value="manual">Other / not listed — enter manually</option>`;
  sel.innerHTML=opts;
  sel.value=CITIES.find(c=>c[0]==='Jaipur')?`${26.9124},${75.7873},5.5`:sel.options[0].value;
  selectLocation({name:'Jaipur, India', lat:26.9124, lon:75.7873, tz:5.5}, false);
})();
document.getElementById('city').addEventListener('change',e=>{
  document.getElementById('manual').classList.toggle('hidden',e.target.value!=='manual');
});
const ZONE_OF={};   // place value -> time zone name, so the offset can be worked out for the birth date itself
function zoneOffset(zone,y,m,d,h,mi){
  try{
    const t=Date.UTC(y,m-1,d,h,mi), f=new Intl.DateTimeFormat('en-US',{timeZone:zone,hourCycle:'h23',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric'});
    const q={}; f.formatToParts(new Date(t)).forEach(x=>{q[x.type]=+x.value;});
    return (Date.UTC(q.year,q.month-1,q.day,q.hour,q.minute)-t)/3600000;
  }catch(e){return null;}
}
function formDate(){   // the birth date and time typed so far, or today
  const d=(document.getElementById('dob').value||'').split('-').map(Number), t=(document.getElementById('tob').value||'12:00').split(':').map(Number), n=new Date();
  return d.length===3&&d[0]?[d[0],d[1],d[2],t[0]||12,t[1]||0]:[n.getFullYear(),n.getMonth()+1,n.getDate(),12,0];
}
function guessUtcOffset(lon){
  return Math.max(-12,Math.min(14,Math.round((lon/15)*4)/4));
}
function setLocationStatus(msg){
  document.getElementById('locationStatus').textContent=msg;
}
function selectLocation(loc, showStatus=true){
  const sel=document.getElementById('city');
  const value=`${Number(loc.lat).toFixed(4)},${Number(loc.lon).toFixed(4)},${Number(loc.tz).toFixed(2)}`;
  let opt=Array.from(sel.options).find(o=>o.value===value);
  if(!opt){
    opt=new Option(loc.name, value);
    sel.add(opt, Math.max(0, sel.options.length-1));
  }
  sel.value=value;
  if(loc.zone) ZONE_OF[value]=loc.zone;
  document.getElementById('lat').value=Number(loc.lat).toFixed(4);
  document.getElementById('lon').value=Number(loc.lon).toFixed(4);
  document.getElementById('tz').value=Number(loc.tz).toString();
  document.getElementById('locationSearch').value=loc.name;
  document.getElementById('manual').classList.add('hidden');
  document.getElementById('locationResults').classList.add('hidden');
  if(showStatus) setLocationStatus(`Selected ${loc.name} · ${Number(loc.lat).toFixed(4)}, ${Number(loc.lon).toFixed(4)} · UTC ${Number(loc.tz)>=0?'+':''}${Number(loc.tz)}`);
}
function escapeHTML(value){return String(value).replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));}
function renderLocationResults(items){
  const box=document.getElementById('locationResults');
  if(!items.length){
    box.innerHTML='<button class="loc-result" type="button" data-manual="1">No exact match. Enter coordinates manually.<span>Open manual latitude, longitude and UTC offset fields</span></button>';
  }else{
    box.innerHTML=items.map((loc,i)=>`<button class="loc-result" type="button" data-i="${i}">${escapeHTML(loc.name)}<span>${loc.lat.toFixed(4)}, ${loc.lon.toFixed(4)} · UTC ${loc.tz>=0?'+':''}${loc.tz}</span></button>`).join('');
  }
  box._items=items;
  box.classList.remove('hidden');
}
async function searchLocation(){
  const q=document.getElementById('locationSearch').value.trim();
  if(!q){showErr('Type a city or place to search.');return;}
  clearErr();
  setLocationStatus('Searching location...');
  const parts=q.split(',').map(x=>x.trim()).filter(Boolean), first=(parts[0]||q).toLowerCase(), hint=parts.slice(1).join(' ').toLowerCase();
  const local=CITIES
    .filter(c=>c[0].toLowerCase().includes(first))
    .slice(0,5)
    .map(c=>({name:`${c[0]}, India`, lat:c[1], lon:c[2], tz:5.5, zone:'Asia/Kolkata'}));
  try{
    const res=await fetch(`https://geocoding-api.open-meteo.com/v1/search?count=8&language=en&format=json&name=${encodeURIComponent(parts[0]||q)}`, {
      headers:{'Accept':'application/json'}
    });
    if(res.ok){
      const when=formDate();
      const remote=(((await res.json()).results)||[]).map(p=>{
        const z=p.timezone?zoneOffset(p.timezone,...when):null;
        return {name:[p.name,p.admin1,p.country].filter(Boolean).join(', '), lat:Number(p.latitude), lon:Number(p.longitude), zone:p.timezone||'', tz:z===null?guessUtcOffset(Number(p.longitude)):z};
      }).filter(p=>Number.isFinite(p.lat)&&Number.isFinite(p.lon));
      if(hint) remote.sort((x,y)=>(y.name.toLowerCase().includes(hint)?1:0)-(x.name.toLowerCase().includes(hint)?1:0));
      const all=[...local, ...remote].filter((item,idx,arr)=>idx===arr.findIndex(x=>Math.abs(x.lat-item.lat)<.01&&Math.abs(x.lon-item.lon)<.01));
      renderLocationResults(all.slice(0,6));
      setLocationStatus(all.length?'Choose the correct place from the results.':'No result found. Use manual coordinates.');
      return;
    }
  }catch(err){
    console.warn('Location search failed', err);
  }
  renderLocationResults(local);
  setLocationStatus(local.length?'Showing local city matches.':'Online search failed. Use manual coordinates.');
}
document.getElementById('locSearchBtn').addEventListener('click',searchLocation);
document.getElementById('locationSearch').addEventListener('keydown',e=>{
  if(e.key==='Enter'){e.preventDefault();searchLocation();}
});
document.getElementById('locationResults').addEventListener('click',e=>{
  const btn=e.target.closest('button'); if(!btn)return;
  if(btn.dataset.manual){
    document.getElementById('city').value='manual';
    document.getElementById('manual').classList.remove('hidden');
    setLocationStatus('Manual mode: enter latitude, longitude and UTC offset.');
    return;
  }
  const loc=e.currentTarget._items[Number(btn.dataset.i)];
  if(loc) selectLocation(loc);
});
document.getElementById('notime').addEventListener('change',e=>{
  document.getElementById('tob').disabled=e.target.checked;
});

function showErr(msg){const el=document.getElementById('err');el.textContent=msg;el.classList.remove('hidden');}
function clearErr(){document.getElementById('err').classList.add('hidden');}

function run(){
  clearErr();
  const name=document.getElementById('pname').value.trim();
  const dob=document.getElementById('dob').value;
  const noTime=document.getElementById('notime').checked;
  const tob=document.getElementById('tob').value;
  if(!dob){showErr('Please enter the date of birth.');return;}
  if(!noTime && !tob){showErr('Please enter the time of birth, or tick “time not known”.');return;}

  const [Y,Mo,D]=dob.split('-').map(Number);
  let hh=12,mm=0;
  if(!noTime){[hh,mm]=tob.split(':').map(Number);}
  const hour=hh+mm/60;

  let lat,lon,tz;
  const cv=document.getElementById('city').value;
  if(cv==='manual'){
    lat=parseFloat(document.getElementById('lat').value);
    lon=parseFloat(document.getElementById('lon').value);
    tz=parseFloat(document.getElementById('tz').value);
    if(isNaN(lat)||isNaN(lon)||isNaN(tz)){showErr('Please fill latitude, longitude and UTC offset.');return;}
  }else{
    [lat,lon,tz]=cv.split(',').map(Number);
    if(isNaN(tz)) tz=5.5;
    if(ZONE_OF[cv]){const z=zoneOffset(ZONE_OF[cv],Y,Mo,D,hh,mm); if(z!==null) tz=z;}
  }

  try{
    const chart=computeChart({y:Y,m:Mo,d:D,hour,tz,lat,lon,timeKnown:!noTime});
    const cityName = cv==='manual' ? `${lat.toFixed(2)}, ${lon.toFixed(2)}` :
       document.getElementById('city').selectedOptions[0].textContent;
    const dobNice=new Date(Y,Mo-1,D).toLocaleDateString(undefined,{day:'numeric',month:'long',year:'numeric'});
    const bornStr = noTime
      ? `${dobNice} · time unknown · ${cityName}`
      : `${dobNice}, ${String(hh).padStart(2,'0')}:${String(mm).padStart(2,'0')} · ${cityName}`;
    showResult(chart,{name,bornStr});
  }catch(err){
    showErr('Could not cast this chart — please check the details. ('+err.message+')');
    console.error(err);
  }
}
document.getElementById('go').addEventListener('click',run);
document.getElementById('sample').addEventListener('click',()=>{
  document.getElementById('pname').value='Aarav';
  document.getElementById('dob').value='1995-08-15';
  document.getElementById('notime').checked=false;
  document.getElementById('tob').disabled=false;
  document.getElementById('tob').value='07:42';
  selectLocation({name:'Jaipur, India', lat:26.9124, lon:75.7873, tz:5.5}, false);
  document.getElementById('manual').classList.add('hidden');
  run();
});
document.getElementById('chartToggle').addEventListener('click',e=>{
  const b=e.target.closest('button'); if(!b)return;
  document.querySelectorAll('#chartToggle button').forEach(x=>x.classList.remove('on'));
  b.classList.add('on');
  drawCurrentKundli(b.dataset.mode);
});
document.getElementById('langSeg').addEventListener('click',e=>{
  const b=e.target.closest('button'); if(!b)return;
  document.querySelectorAll('#langSeg button').forEach(x=>x.classList.remove('on'));
  b.classList.add('on'); LANG=b.dataset.lang; if(CURRENT&&LASTMETA) showResult(CURRENT,LASTMETA,true);   // the summary cards and table change language too
  renderQuestions(); renderTransits(); renderLifeAreas(); renderReading();
});
document.getElementById('printBtn').addEventListener('click',()=>{
  document.querySelectorAll('#lifeAreas details').forEach(d=>d.open=true);
  window.print();
});
