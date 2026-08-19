"""
Dhanbad — Coal History & Newer Sights
A small Flask site that tells two intertwined stories about Dhanbad,
Jharkhand: its century-long identity as India's coal capital, and the
dams, lakes, falls and campuses that make up its newer, above-ground life.
"""

from flask import Flask, render_template

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Content data
# ---------------------------------------------------------------------------

HISTORY_EVENTS = [
    {
        "year": "~250 million years ago",
        "title": "The Gondwana coal seams form",
        "text": (
            "The coal that defines Dhanbad was laid down during the Permian "
            "period, when the ancient supercontinent Gondwana was covered in "
            "vast swampy forests. Over hundreds of millions of years, layers "
            "of dead vegetation were compressed into the bituminous and "
            "coking coal that now sits beneath the Damodar valley — the "
            "geological inheritance that would, much later, build a city."
        ),
        "icon": "flame",
    },
    {
        "year": "1774",
        "title": "First recorded discovery of Indian coal",
        "text": (
            "Suetonius Grant Heatly and John Sumner of the East India Company "
            "report finding coal along the Damodar River in the Raniganj area, "
            "not far from what would become Dhanbad district. This marks the "
            "very first official record of coal in eastern India, though local "
            "people had known of 'burning stones' for centuries."
        ),
        "icon": "pickaxe",
    },
    {
        "year": "1815",
        "title": "The Geological Survey begins mapping",
        "text": (
            "British surveyors begin systematic geological mapping of the "
            "Damodar valley. Their reports document the immense Jharia "
            "coalfield — roughly 280 square kilometres of coal-bearing "
            "strata — though large-scale commercial mining is still decades "
            "away. The surveys establish the region as one of the richest "
            "mineral zones in the subcontinent."
        ),
        "icon": "pickaxe",
    },
    {
        "year": "1880",
        "title": "Rails reach the coal country",
        "text": (
            "The East Indian Railway lays a branch line from Sitarampur, via "
            "Kumardhubi, to Dhanbad — about 48 km of track that turns a "
            "sleepy stretch of the Damodar valley into a place coal can "
            "actually leave from. The arrival of the railway transforms the "
            "economics of mining overnight: coal that once had no way to "
            "reach markets can now be loaded onto wagons heading for Calcutta."
        ),
        "icon": "rail",
    },
    {
        "year": "1894",
        "title": "The Jharia coalfield opens commercially",
        "text": (
            "Commercial mining begins in earnest as the Grand Chord line "
            "reaches Dhanbad. Seth Khora Ramji, a railway contractor from "
            "Kutch, becomes the first Indian to break the European "
            "monopoly on the coalfield, founding Khas Jharia Colliery — "
            "the first of six he and his brothers would open by 1910. "
            "By the end of the decade, dozens of pits dot the landscape and "
            "Dhanbad's population begins its rapid climb."
        ),
        "icon": "pickaxe",
    },
    {
        "year": "1907",
        "title": "The Grand Chord completes, coalfield fully opens",
        "text": (
            "The Grand Chord's final stretch, from Dhanbad to Gomoh, is "
            "completed. Combined with branch lines from the Bengal-Nagpur "
            "Railway, every corner of the Jharia coalfield now has a way "
            "to move coal out — and mining intensifies through the 1910s "
            "and 1920s. Annual coal output from Jharia surges past several "
            "million tonnes, making it the single most productive coalfield "
            "in British India."
        ),
        "icon": "rail",
    },
    {
        "year": "1916",
        "title": "The first underground fires ignite",
        "text": (
            "Spontaneous combustion in shallow, poorly sealed workings "
            "sparks the first recorded underground coal-seam fires in "
            "Jharia. The fires, fed by abandoned mine galleries and surface "
            "cracks that let in oxygen, prove impossible to extinguish. Some "
            "of those fires are, remarkably, still burning today — over a "
            "century later — making Jharia one of the longest-burning "
            "coal fires on Earth."
        ),
        "icon": "flame",
    },
    {
        "year": "1920s",
        "title": "The coal miner's struggle begins",
        "text": (
            "Labour conditions in the Jharia mines are grim: twelve-hour "
            "shifts, frequent cave-ins, no ventilation standards, and child "
            "labour in the sorting sheds. The Indian Mines Act of 1923 is "
            "passed partly in response to conditions here, banning children "
            "under 13 from working underground and mandating basic safety "
            "measures — the first of many reforms driven by Dhanbad's mines."
        ),
        "icon": "factory",
    },
    {
        "year": "1926",
        "title": "A school built for the mines",
        "text": (
            "Viceroy Lord Irwin formally opens the Indian School of Mines "
            "& Applied Geology on 9 December, modelled on London's Royal "
            "School of Mines. It's built on a 218-acre campus to train the "
            "engineers a coal region needs. The institution starts with just "
            "18 students in its first batch — and it's still training them "
            "today, as IIT (ISM) Dhanbad, one of India's premier technical "
            "universities."
        ),
        "icon": "institute",
    },
    {
        "year": "1939–45",
        "title": "World War II drives peak extraction",
        "text": (
            "The Second World War sends Jharia's coal production to record "
            "levels. Coal from Dhanbad fuels the war effort: powering the "
            "Indian railways that carry troops, feeding the steel mills of "
            "Jamshedpur that produce armaments, and running the factories "
            "that supply the Eastern Front. Extraction intensifies to the "
            "point that many mine safety standards are quietly ignored — "
            "sowing the seeds for the subsidence and fire problems that "
            "would worsen in later decades."
        ),
        "icon": "factory",
    },
    {
        "year": "1947",
        "title": "Independence brings new governance",
        "text": (
            "Indian independence transforms the governance of the coalfields. "
            "The Coal Mines (Conservation and Development) Act of 1952 "
            "follows, introducing zoning, stowing obligations (backfilling "
            "mined-out areas), and fire-fighting mandates. But enforcement "
            "is slow, and many private operators continue unregulated "
            "extraction through the 1950s and 1960s."
        ),
        "icon": "institute",
    },
    {
        "year": "1956",
        "title": "Central Mine Planning & Design Institute founded",
        "text": (
            "The Government of India establishes CMPDI in Ranchi with a key "
            "regional office in Dhanbad, creating a dedicated body for mine "
            "planning, geological exploration, and environmental management. "
            "The institute becomes central to modernising India's mining "
            "practices and would later lead subsidence mapping and fire "
            "containment efforts in Jharia."
        ),
        "icon": "institute",
    },
    {
        "year": "1971–72",
        "title": "Nationalisation of the coal mines",
        "text": (
            "The Government of India takes over the coking-coal mines of "
            "the Jharia coalfield from their private owners in two phases: "
            "coking coal in 1971 (Coking Coal Mines Nationalisation Act) and "
            "non-coking coal in 1973. This ends nearly eight decades of "
            "largely unregulated extraction and sets the stage for "
            "organised, safety-conscious mining — though the transition is "
            "turbulent, with many small operators losing their livelihoods."
        ),
        "icon": "factory",
    },
    {
        "year": "1972",
        "title": "BCCL is formed",
        "text": (
            "Bharat Coking Coal Limited is established as a Coal India "
            "subsidiary to run the newly nationalised mines. Headquartered "
            "in Dhanbad, BCCL manages over 80 mines across the Jharia "
            "coalfield and surrounding areas. It remains India's principal "
            "producer of prime coking coal — the raw material that feeds "
            "the country's steel industry — producing around 35 million "
            "tonnes annually."
        ),
        "icon": "factory",
    },
    {
        "year": "1999",
        "title": "Jharia Master Plan announced",
        "text": (
            "The government approves the Jharia Rehabilitation and "
            "Development Authority (JRDA) and a ₹7,500-crore master plan to "
            "relocate nearly 100,000 families living above the underground "
            "fires. The plan envisions new townships at Belgaria and other "
            "peripheral sites. Two decades on, relocation remains partial "
            "and contentious — a complex humanitarian challenge that defines "
            "modern Dhanbad as much as its coal output does."
        ),
        "icon": "city",
    },
    {
        "year": "2000",
        "title": "Jharkhand becomes a separate state",
        "text": (
            "On 15 November 2000, the tribal-majority areas of southern "
            "Bihar are carved out to form the new state of Jharkhand, with "
            "Ranchi as its capital. Dhanbad becomes one of the new state's "
            "most economically important districts — its coal revenues a "
            "significant portion of Jharkhand's income — and the city gains "
            "new administrative importance."
        ),
        "icon": "city",
    },
    {
        "year": "2006",
        "title": "Jharia folds into Dhanbad city",
        "text": (
            "A municipal reorganisation folds the town of Jharia and a "
            "wide ring of surrounding settlements — including Sindri, "
            "Govindpur, and Jharia's mining colonies — into Dhanbad city, "
            "making it Jharkhand's second-most populous city almost "
            "overnight, with a population exceeding 1.1 million."
        ),
        "icon": "city",
    },
    {
        "year": "2016",
        "title": "ISM becomes an IIT",
        "text": (
            "The Indian School of Mines is granted Indian Institute of "
            "Technology status by an Act of Parliament, formally becoming "
            "IIT (ISM) Dhanbad — a symbol of the city's shift from a raw "
            "resource town toward a centre of research and higher education. "
            "The institution now offers programmes in AI, data science, and "
            "environmental engineering alongside its traditional mining and "
            "geology courses."
        ),
        "icon": "institute",
    },
    {
        "year": "2019",
        "title": "Dhanbad selected for Smart City Mission",
        "text": (
            "Dhanbad is selected under India's Smart City Mission, with "
            "plans for improved drainage, waste management, smart traffic "
            "systems, and a revamped city centre. The ₹1,000-crore plan "
            "signals the city's aspiration to move beyond its mining-town "
            "identity toward modern urban infrastructure."
        ),
        "icon": "city",
    },
    {
        "year": "Today",
        "title": "Still the coal capital, but changing",
        "text": (
            "Jharia holds an estimated 19.4 billion tonnes of coking "
            "coal — India's largest reserve. Its century-old fires "
            "have consumed roughly 37 million tonnes and continue to burn "
            "across 67 fire zones. But the city is changing: new "
            "expressways connect it to Ranchi and Kolkata, IIT (ISM) draws "
            "students from across India, and a quieter tourism economy is "
            "growing around the dams, lakes and sanctuaries of the district."
        ),
        "icon": "flame",
    },
]

SIGHTS = [
    {
        "name": "Maithon Dam",
        "category": "Dam & reservoir",
        "distance": "48 km",
        "best_time": "Oct – Mar",
        "icon": "dam",
        "accent": "water",
        "text": (
            "Built by the Damodar Valley Corporation across the Barakar "
            "River, Maithon's reservoir spans some 65 sq km behind a dam "
            "roughly 165 feet high. It houses one of the only underground "
            "hydropower stations in Southeast Asia, generating 60 MW of "
            "clean energy. The park behind the dam draws picnicking families "
            "and boating parties on weekends, while the deer park and "
            "children's playground make it popular with young families."
        ),
    },
    {
        "name": "Panchet Dam",
        "category": "Dam & reservoir",
        "distance": "54 km",
        "best_time": "Oct – Mar",
        "icon": "dam",
        "accent": "water",
        "text": (
            "The last of the Damodar Valley Corporation's four original "
            "dams, opened in 1959. It sits where the Barakar and Damodar "
            "rivers meet, with the Dhanbad bank on one side and Purulia, "
            "West Bengal, on the other. Panchet Hill rising behind it "
            "gives the dam its name. The reservoir is a popular picnic "
            "spot, and the sunset views from the dam wall are considered "
            "some of the best in the region."
        ),
    },
    {
        "name": "Topchanchi Lake & Sanctuary",
        "category": "Lake & wildlife sanctuary",
        "distance": "37 km",
        "best_time": "Nov – Feb",
        "icon": "lake",
        "accent": "leaf",
        "text": (
            "A 214-acre artificial lake, dug in 1915 at the foot of the "
            "Parasnath Hills to supply water to Jharia's collieries. The "
            "surrounding 8,500-acre sanctuary shelters leopards, barking "
            "deer, wild boar, and Indian porcupines. Its shoreline is a "
            "reliable spot for migratory birds in winter, and the Forest "
            "Department maintains walking trails through the sal and "
            "bamboo forests."
        ),
    },
    {
        "name": "Bhatinda Falls",
        "category": "Waterfall",
        "distance": "14–18 km",
        "best_time": "Aug – Feb",
        "icon": "falls",
        "accent": "leaf",
        "text": (
            "Also known as the Moonidih waterfall, Bhatinda cascades over "
            "weathered rock in a lush forested ravine, a short drive from "
            "Dhanbad railway station. The falls drop approximately 30 feet "
            "into a natural pool popular for bathing. It's the closest "
            "thing the city has to a quick nature escape — busiest just "
            "after monsoon, when the flow is at its most dramatic."
        ),
    },
    {
        "name": "Parasnath Hill",
        "category": "Hill & pilgrimage site",
        "distance": "65 km",
        "best_time": "Oct – Mar",
        "icon": "temple",
        "accent": "leaf",
        "text": (
            "At 1,365 metres, Parasnath (Shikharji) is the highest peak "
            "in Jharkhand and one of the most sacred Jain pilgrimage sites "
            "in India. Twenty Jain tirthankaras are believed to have "
            "attained moksha here. The 27-km trek from the base at "
            "Madhuban passes through dense forest and reaches a summit "
            "adorned with 24 Jain temples — a challenging but deeply "
            "rewarding climb for pilgrims and trekkers alike."
        ),
    },
    {
        "name": "Jharia Coal Fires",
        "category": "Geological phenomenon",
        "distance": "20 km",
        "best_time": "Nov – Feb (after dark)",
        "icon": "flame",
        "accent": "ember",
        "text": (
            "One of the world's largest underground coal fires, burning "
            "continuously since 1916 across 67 active fire zones. At night, "
            "cracks in the subsided ground glow orange, and the heat is "
            "palpable. While not a conventional tourist site, guided visits "
            "to safe vantage points offer a surreal, almost otherworldly "
            "experience — a landscape where the ground itself is alive "
            "with fire. It's Dhanbad's most unique, if unsettling, sight."
        ),
    },
    {
        "name": "Birsa Munda Park",
        "category": "City park",
        "distance": "In the city",
        "best_time": "Year-round",
        "icon": "park",
        "accent": "leaf",
        "text": (
            "Named for the legendary Munda tribal leader who led an "
            "uprising against British colonial rule in 1899–1900, this is "
            "Dhanbad's principal green space — a place for evening walks, "
            "jogging tracks, family outings and the kind of ordinary city "
            "life that a mining town's reputation rarely mentions. The park "
            "includes a musical fountain and a small amphitheatre."
        ),
    },
    {
        "name": "Shakti Mandir",
        "category": "Temple",
        "distance": "In the city",
        "best_time": "Year-round",
        "icon": "temple",
        "accent": "ember",
        "text": (
            "One of Dhanbad's principal temples, dedicated to the "
            "goddess Shakti. The ornate marble and sandstone structure "
            "draws steady crowds of devotees year-round and swells "
            "considerably during Durga Puja and Navratri, when the "
            "entire precinct is illuminated and festivals run for days."
        ),
    },
    {
        "name": "IIT (ISM) Campus",
        "category": "Heritage & institute",
        "distance": "In the city",
        "best_time": "Year-round",
        "icon": "institute",
        "accent": "ember",
        "text": (
            "Founded in 1926 as the Indian School of Mines, the 218-acre "
            "campus carries its colonial-era red-brick architecture "
            "alongside a Geological Museum housing over 15,000 mineral "
            "specimens, a Long Wall Mine Gallery, a seismic observatory, "
            "and well-maintained lawns that serve as the city's de facto "
            "cultural commons — mining history, taught rather than mined."
        ),
    },
    {
        "name": "Sindri Industrial Heritage",
        "category": "Industrial heritage",
        "distance": "25 km",
        "best_time": "Year-round",
        "icon": "factory",
        "accent": "ember",
        "text": (
            "Sindri was home to India's first fertiliser factory, "
            "established in 1951 by the Fertilizer Corporation of India. "
            "While the factory itself is now closed, the planned township "
            "— with its wide avenues, Art Deco club buildings, and the "
            "heritage structures of what was once called 'India's Ruhr "
            "Valley' — remains a fascinating walk through mid-century "
            "industrial idealism."
        ),
    },
    {
        "name": "Damodar River Ghats",
        "category": "River & heritage",
        "distance": "Varies",
        "best_time": "Oct – Mar",
        "icon": "lake",
        "accent": "water",
        "text": (
            "The Damodar — once called the 'River of Sorrow' for its "
            "devastating pre-dam floods — runs along the edge of Dhanbad "
            "district. Several ghats along its banks serve as centres for "
            "Chhath Puja, when thousands gather at sunrise and sunset to "
            "offer prayers to the Sun God. During the festival, the ghats "
            "become a riot of colour, song and devotion."
        ),
    },
    {
        "name": "Kalyaneshwari Temple",
        "category": "Temple & pilgrimage",
        "distance": "52 km (near Asansol)",
        "best_time": "Year-round",
        "icon": "temple",
        "accent": "ember",
        "text": (
            "A revered Shakti Peeth on the banks of the Damodar, "
            "Kalyaneshwari is one of the 51 Shakti Peethas in Hindu "
            "tradition. The temple, set in a rocky gorge, draws pilgrims "
            "from across eastern India, especially during Kali Puja and "
            "Navratri. The surrounding landscape — rocky riverbed, "
            "sal forests — adds to the spiritual atmosphere."
        ),
    },
]

QUICK_FACTS = [
    {"label": "Coal mining began", "value": "1894"},
    {"label": "Coking-coal reserve", "value": "19.4 bn tonnes"},
    {"label": "Underground fires since", "value": "1916"},
    {"label": "State", "value": "Jharkhand, India"},
    {"label": "City population", "value": "1.2 million"},
    {"label": "District area", "value": "2,075 sq km"},
    {"label": "Elevation", "value": "227 metres"},
    {"label": "Known as", "value": "Coal Capital"},
]

ABOUT_DATA = {
    "geography": {
        "title": "Geography & Climate",
        "icon": "park",
        "text": (
            "Dhanbad sits on the Chota Nagpur Plateau at an average "
            "elevation of 227 metres above sea level. The Damodar River "
            "and its tributary, the Barakar, define the district's "
            "northern and eastern boundaries. The terrain is rolling, with "
            "the forested Parasnath Hills to the south and the Jharia "
            "coalfield's scarred, subsided landscape to the west."
        ),
        "details": [
            "Latitude: 23.80° N, Longitude: 86.43° E",
            "Climate: Humid subtropical (Köppen Cwa)",
            "Summer peak: 42–46 °C (May–June)",
            "Winter low: 5–8 °C (December–January)",
            "Annual rainfall: ~1,300 mm, mostly July–September",
            "Soil: Red laterite and alluvial, rich in minerals",
        ],
    },
    "economy": {
        "title": "Economy & Industry",
        "icon": "factory",
        "text": (
            "Coal has been the backbone of Dhanbad's economy for over a "
            "century. BCCL operates 80+ mines in the Jharia coalfield, "
            "and Coal India's Eastern Coalfields Limited (ECL) manages "
            "mines in adjacent areas. But the economy is gradually "
            "diversifying: education (led by IIT-ISM and its ecosystem), "
            "small-scale manufacturing, real estate, and a growing "
            "services sector are reducing the city's dependence on "
            "a single commodity."
        ),
        "details": [
            "BCCL annual production: ~35 million tonnes of coking coal",
            "Coal India's largest coking coal subsidiary",
            "Major employers: BCCL, CMPDI, IIT (ISM), Railways",
            "Emerging sectors: education, IT services, hospitality",
            "Steel plants in Bokaro and Jamshedpur rely on Dhanbad's coal",
            "Jharia's coal feeds ~70% of India's coking coal demand",
        ],
    },
    "connectivity": {
        "title": "How to Reach",
        "icon": "rail",
        "text": (
            "Dhanbad is one of the best-connected cities in Jharkhand, "
            "owing entirely to its coal heritage — the railways were "
            "built for coal, and the city inherited their reach."
        ),
        "details": [
            "Rail: Dhanbad Junction is a major junction on the Grand Chord line (Delhi–Howrah). Rajdhani, Shatabdi and Duronto services stop here.",
            "Air: Nearest airport is Birsa Munda Airport, Ranchi (170 km). A new Dhanbad airport at Bokaro is under consideration.",
            "Road: NH-2 (Grand Trunk Road) passes through. NH-18 connects to Ranchi. The Dhanbad Expressway links to Bokaro and Jamshedpur.",
            "Local: Auto-rickshaws, e-rickshaws, and cycle rickshaws are the primary local transport. App-based cabs are available.",
        ],
    },
    "culture": {
        "title": "Culture & Festivals",
        "icon": "temple",
        "text": (
            "Dhanbad's culture is a blend of tribal Jharkhand traditions, "
            "the migrant communities that came for the mines, and the "
            "Bengali and Hindi-speaking populations of the Chota Nagpur "
            "plateau. The city celebrates festivals from nearly every "
            "Indian tradition, reflecting its cosmopolitan mining-town "
            "roots."
        ),
        "details": [
            "Chhath Puja: The most important local festival, celebrated with elaborate rituals at the Damodar ghats over four days.",
            "Durga Puja: Dhanbad's pandals rival those of Kolkata, with elaborate themed installations.",
            "Sarhul: The tribal spring festival, when sal blossoms are offered to the village deity.",
            "Karma: A tribal harvest festival celebrated with group dances around the karma tree.",
            "Tusu Parab: A Makar Sankranti celebration unique to the Chota Nagpur region.",
            "Languages: Hindi (official), Bengali, Khortha (local tribal), Santali, Mundari",
        ],
    },
    "education": {
        "title": "Education & Research",
        "icon": "institute",
        "text": (
            "Dhanbad punches well above its weight in higher education, "
            "largely because of the Indian School of Mines legacy. The "
            "city is home to institutions that have shaped India's mining, "
            "geology, and engineering workforce for nearly a century."
        ),
        "details": [
            "IIT (ISM) Dhanbad — India's premier mining and geology institute (est. 1926, IIT status 2016)",
            "CMPDI — Central Mine Planning & Design Institute (est. 1956)",
            "DGMS — Directorate General of Mines Safety, the national mine safety regulator",
            "CSIR-CIMFR — Central Institute of Mining & Fuel Research, India's oldest mining research body",
            "ISM Geological Museum — houses 15,000+ mineral and fossil specimens",
            "BIT Sindri — Bihar Institute of Technology, one of India's oldest engineering colleges (est. 1949)",
        ],
    },
}


@app.route("/")
def home():
    return render_template(
        "index.html",
        history_preview=HISTORY_EVENTS[3:8],  # 1880–1920s: the mining buildup
        sights_preview=SIGHTS[:4],
        facts=QUICK_FACTS,
    )


@app.route("/history")
def history():
    return render_template("history.html", events=HISTORY_EVENTS)


@app.route("/sights")
def sights():
    return render_template("sights.html", sights=SIGHTS)


@app.route("/about")
def about():
    return render_template("about.html", sections=ABOUT_DATA)


if __name__ == "__main__":
    app.run(debug=True)
