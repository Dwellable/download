"""Builds dwellable.app/guides/*.html, guides/index.html and sitemap.xml from the content below.

Run from the repo root: python3 _guides_src/build_guides.py .  (sample_caulk.py is a spring draft, not built yet)
Topics come from what homeowners actually ask Dwellable (assistant session openers, Nov 2026).
"""
import html
import json
import sys
from pathlib import Path

SITE = "https://dwellable.app"
DATE = "2026-11-29"
UPDATED = "Updated November 2026"
OUT = Path(sys.argv[1]).expanduser()

TITLES = {
    "water-stain-on-ceiling": "Water stain on your ceiling",
    "when-to-service-furnace": "When to service your furnace and AC",
    "how-often-to-change-air-filter": "How often to change your air filter",
    "when-to-clean-gutters": "When to clean your gutters",
    "how-often-to-water-lawn": "How often to water your lawn in summer",
    "winter-home-checklist": "Get your home ready for winter",
    "how-to-flush-water-heater": "How to flush a water heater",
    "oil-burner-tune-up": "Oil burner tune-up: what it covers and when",
}

G = []

# ---------------------------------------------------------------- furnace / AC
G.append(dict(
    slug="when-to-service-furnace",
    title="When to Service Your Furnace and AC (and What a Tune-Up Covers) | Dwellable",
    desc="Service your furnace once a year in early fall and your AC in spring. What a tune-up includes, warning signs you need one now, what you can do yourself, and typical costs.",
    h1="When should you service your furnace and AC?",
    crumb="Furnace and AC service",
    read="5 minute read",
    stat="Once a year, in early fall",
    quick="Have the furnace looked at every year before the first cold night, and the air conditioner in spring, since booking ahead of the first cold snap usually means a shorter wait and a calmer visit.",
    cta_short="Dwellable reminds you when the yearly service is due and can find a well-reviewed local HVAC company.",
    urgent=("Call for service now if", [
        "<b>You smell gas or rotten eggs.</b> Leave the house, then call your gas company from outside.",
        "<b>Your carbon monoxide alarm goes off.</b> Get everyone outside and call 911.",
        "<b>The furnace keeps shutting off, or it's blowing cold air in heating mode.</b> A clogged filter is the usual cause. If a new filter doesn't fix it, call a tech.",
    ]),
    body="""
  <h2>A simple schedule</h2>
  <table>
    <thead><tr><th>System</th><th>How often</th><th>Best time</th></tr></thead>
    <tbody>
      <tr><td>Gas furnace</td><td>Once a year</td><td>September to October</td></tr>
      <tr><td>Oil furnace or boiler</td><td>Once a year, cleaning included</td><td>Late summer to early fall</td></tr>
      <tr><td>Central AC</td><td>Once a year</td><td>March to May</td></tr>
      <tr><td>Heat pump</td><td>Twice a year</td><td>Spring and fall</td></tr>
      <tr><td>Air filter</td><td>Every 1 to 3 months</td><td>Check it monthly</td></tr>
    </tbody>
  </table>
  <p class="note">Oil systems build up soot, so the yearly visit also replaces the oil filter and burner nozzle. See <a href="/guides/oil-burner-tune-up">what an oil burner tune-up covers</a>.</p>

  <h2>What a tune-up includes</h2>
  <ul class="checks">
    <li>Checks the burners, flame and heat exchanger for cracks (cracks can leak carbon monoxide).</li>
    <li>Tests the safety switches, igniter and thermostat.</li>
    <li>Cleans the flame sensor and checks the blower motor and belt.</li>
    <li>Measures gas pressure and carbon monoxide in the exhaust.</li>
    <li>For AC: cleans the outdoor coil, checks refrigerant and clears the condensate drain line.</li>
  </ul>
  <p>Most visits take about an hour. Ask the tech for a short written report so you have a record of what was checked.</p>

  <h2>Signs it needs attention before its yearly visit</h2>
  <div class="causes">
    <div class="cause"><span class="clue">Comfort</span><h3>Rooms won't warm up</h3><p>The system runs a lot but can't keep up, or some rooms stay cold.</p></div>
    <div class="cause"><span class="clue">Sound</span><h3>New noises</h3><p>Banging, squealing or rattling when it starts. Squealing often means a worn belt or motor bearing.</p></div>
    <div class="cause"><span class="clue">Cost</span><h3>Bills jump</h3><p>Higher heating bills with similar weather usually mean it's working harder than it should.</p></div>
    <div class="cause"><span class="clue">Cycling</span><h3>Short cycling</h3><p>It turns on and off every few minutes. Check the filter first, then call a tech.</p></div>
  </div>

  <h2>What you can do yourself</h2>
  <ol class="steps">
    <li><b>Change the air filter.</b> A dirty filter is the most common reason a furnace struggles. See <a href="/guides/how-often-to-change-air-filter">how often to change it</a>.</li>
    <li><b>Keep the area clear.</b> Leave about 3 feet around the furnace, and 2 feet around the outdoor AC unit.</li>
    <li><b>Open the supply vents.</b> Closing vents in unused rooms raises pressure and can make the system work harder.</li>
    <li><b>Test your carbon monoxide alarms.</b> Every home with a gas or oil furnace needs one on each level.</li>
  </ol>

  <h2>What it typically costs</h2>
  <table>
    <thead><tr><th>Service</th><th>Typical US range</th></tr></thead>
    <tbody>
      <tr><td>Furnace or AC tune-up</td><td>$80 to $200</td></tr>
      <tr><td>Oil furnace cleaning and tune-up</td><td>$200 to $400</td></tr>
      <tr><td>Yearly maintenance plan (heat and AC)</td><td>$150 to $300 a year</td></tr>
      <tr><td>Flame sensor or igniter replacement</td><td>$100 to $350</td></tr>
    </tbody>
  </table>
  <p class="note">Rough ranges. Prices vary by area and system.</p>
""",
    cta=("Want a reminder at the right time?", "Dwellable knows what kind of heating and cooling your home has. It reminds you when the yearly service is due, and finds a well-reviewed local HVAC company if you need one."),
    faqs=[
        ("Do I really need to service my furnace every year?", "Yes, for most homes. Yearly service keeps it efficient, catches cracks and gas problems early, and many manufacturer warranties require it. Skipping a year rarely breaks anything right away, but problems add up."),
        ("What month should I get my furnace serviced?", "September or October for most of the US. That's before you need heat every day, and before HVAC companies get busy with no-heat calls."),
        ("Is an HVAC maintenance plan worth it?", "Often, if it covers two visits a year for about the price of two tune-ups. Plans usually add priority scheduling and repair discounts. Read what's included before you sign."),
        ("How long does a furnace tune-up take?", "About 45 minutes to an hour for a standard gas furnace. Oil systems take longer because they need cleaning."),
    ],
    related=["oil-burner-tune-up", "how-often-to-change-air-filter", "winter-home-checklist"],
))

# ---------------------------------------------------------------- oil burner
G.append(dict(
    slug="oil-burner-tune-up",
    modified="2026-12-13",
    title="Oil Burner Tune-Up: How Often, What It Costs, and What's Included | Dwellable",
    desc="Schedule an oil burner tune-up once a year, ideally August to October. It usually costs $200 to $400 and includes a new nozzle and oil filter. What changes for an oil boiler, warning signs, and the reset button rule.",
    h1="Oil burner tune-up: how often, what it costs, and what's included",
    crumb="Oil burner tune-up",
    read="6 minute read",
    stat="Once a year, in late summer",
    quick="An oil furnace or boiler needs a cleaning and tune-up every year, ideally in August to October before you need the heat. Most companies charge $200 to $400, and the oil filter and burner nozzle are replaced at that visit.",
    cta_short="Dwellable reminds you to book the tune-up and to fill the tank before it runs low.",
    urgent=("Call for service now if", [
        "<b>The reset button keeps tripping.</b> Press it once. If the burner stops again, don't keep pressing: each press can spray unburned oil into the chamber, which can cause a puffback or fire.",
        "<b>You smell oil or smoke, or see soot</b> around the burner, the flue pipe or the heat registers.",
        "<b>There was a bang or puff of smoke when it started.</b> That's a puffback. Turn it off at the emergency switch and call your oil company.",
        "<b>Your carbon monoxide alarm goes off.</b> Get everyone outside and call 911.",
    ]),
    body="""
  <h2>What a tune-up covers</h2>
  <ul class="checks">
    <li><b>Replaces the oil filter</b> on the line from the tank, and the strainer at the oil pump. This is the answer to "how often should I clean my oil filter": it's replaced once a year at the tune-up, not cleaned.</li>
    <li><b>Replaces the burner nozzle,</b> which sprays the oil into a fine mist. A worn nozzle wastes oil and makes soot.</li>
    <li><b>Vacuums soot</b> from the combustion chamber and heat exchanger. A thin layer of soot cuts efficiency noticeably.</li>
    <li><b>Checks the electrodes, igniter and flame sensor</b> (often called the cad cell), and the safety controls that shut it off.</li>
    <li><b>Cleans the flue pipe</b> and checks the chimney base and barometric damper for good draft.</li>
    <li><b>Runs a combustion test</b> (smoke, CO2, draft and stack temperature) and adjusts the air so the oil burns cleanly.</li>
    <li><b>Looks over the tank and oil lines</b> for leaks, rust or damp spots.</li>
  </ul>
  <p>Expect about 1 to 2 hours. Ask for the combustion test results: an efficiency number in the 80s is normal for a well-tuned older burner.</p>

  <h2>When to schedule it</h2>
  <table>
    <thead><tr><th>Situation</th><th>When</th></tr></thead>
    <tbody>
      <tr><td>Normal yearly tune-up</td><td>August to October</td></tr>
      <tr><td>You ran out of oil</td><td>After the delivery. Sludge from the bottom of the tank can clog the filter and nozzle</td></tr>
      <tr><td>Puffback, soot or smoke</td><td>Right away</td></tr>
      <tr><td>Oil filter</td><td>Replaced every year, at the tune-up</td></tr>
    </tbody>
  </table>
  <p class="note">Oil companies get swamped in the first cold week. Booking in late summer usually means a faster visit and sometimes a lower price.</p>

  <h2>How often should the oil burner nozzle be changed?</h2>
  <p>Once a year, at the tune-up, even if it looks fine, since the tiny opening wears and clogs slowly enough that you won't notice until the burner is using more oil and making more soot than it should. The size, spray angle and pattern are stamped on the side of the nozzle (for example 0.85 GPH, 80 degrees, type B), and on common burners like the Beckett AFG or Riello the tech should replace it with exactly the same one unless a combustion test shows a different size would burn cleaner.</p>
  <p>We recommend leaving the nozzle to the tech, because changing it means opening the burner and setting the electrodes, and afterward the flame has to be checked with a combustion analyzer.</p>

  <h2>Is a tune-up different for an oil boiler?</h2>
  <p>The burner side is the same: a new nozzle and oil filter, soot vacuumed out, and a combustion test. A boiler heats water or makes steam instead of warm air, so the tech also checks the parts that move that water around.</p>
  <ul class="checks">
    <li><b>Hot water boilers:</b> the pressure gauge (usually 12 to 15 psi when cold), the circulator pump, the expansion tank, and the pressure relief valve.</li>
    <li><b>Steam boilers:</b> the water level in the sight glass, the low water cutoff (which they'll flush), and the pressure control.</li>
    <li><b>Both:</b> the aquastat or controls that set the water temperature, and any leaks at the fittings or near the base.</li>
  </ul>
  <p>An oil furnace, on the other hand, also gets its air filter, blower and belt looked at, since it moves heat with air instead of water.</p>

  <h2>Signs it's overdue</h2>
  <div class="causes">
    <div class="cause"><span class="clue">Cost</span><h3>Using more oil than last year</h3><p>With similar weather, rising oil use usually means soot and a worn nozzle.</p></div>
    <div class="cause"><span class="clue">Smell</span><h3>Oil or exhaust smell</h3><p>A clean burner shouldn't smell. A smell means it isn't burning fully.</p></div>
    <div class="cause"><span class="clue">Sound</span><h3>Rumbling or a rough start</h3><p>Delayed ignition. That's the step before a puffback.</p></div>
    <div class="cause"><span class="clue">Sight</span><h3>Black soot</h3><p>Around the burner door, the flue pipe or the heat registers.</p></div>
  </div>

  <h2>What you can do between visits</h2>
  <ol class="steps">
    <li><b>Watch the tank gauge</b> and don't let it drop below a quarter. Running empty pulls sludge into the lines.</li>
    <li><b>Fill the tank at the end of the heating season.</b> A full tank over summer means less air inside, so less condensation and rust.</li>
    <li><b>Keep the area clear.</b> Nothing stored within 3 feet of the burner, and nothing leaning on the oil lines.</li>
    <li><b>Know where the emergency switch is.</b> It's usually a red switch plate at the top of the basement stairs or near the burner.</li>
    <li><b>Test your carbon monoxide alarms</b> every month during heating season.</li>
  </ol>

  <h2>What it typically costs</h2>
  <table>
    <thead><tr><th>Service</th><th>Typical US range</th></tr></thead>
    <tbody>
      <tr><td>Oil burner cleaning and tune-up</td><td>$200 to $400</td></tr>
      <tr><td>Yearly service contract (tune-up, parts, priority calls)</td><td>$200 to $500 a year</td></tr>
      <tr><td>No-heat call after running out of oil</td><td>$150 to $350</td></tr>
      <tr><td>Puffback cleanup</td><td>Often several thousand dollars; check your homeowners insurance</td></tr>
      <tr><td>New indoor oil tank, installed</td><td>$1,500 to $4,000</td></tr>
    </tbody>
  </table>
  <p class="note">Many oil delivery companies include the tune-up in a service plan. Compare that against paying for one visit a year.</p>
""",
    cta=("Never miss the yearly cleaning", "Dwellable knows your home heats with oil. It reminds you to book the tune-up in late summer, to fill the tank before it runs low, and finds a well-reviewed local oil service company if you need one."),
    faqs=[
        ("How often should I schedule an oil burner tune-up?", "Once a year, for a furnace or a boiler. Oil leaves soot behind, and even a thin layer lowers efficiency and can lead to puffbacks. Late summer or early fall is the best time."),
        ("How much does an oil burner tune-up cost?", "Usually $200 to $400 for the cleaning, nozzle and filter. Many oil delivery companies include it in a yearly service plan of $200 to $500, which also covers some parts and priority calls."),
        ("How often should oil burner nozzles be changed?", "Every year, at the tune-up. A worn nozzle wastes oil and makes soot long before it looks bad."),
        ("How often should I change or clean the oil furnace filter?", "The oil filter is replaced, not cleaned, once a year during the tune-up. Replace it again if you run out of oil, since sludge from the tank can clog it. The air filter on a forced-air oil furnace is separate and gets changed every 1 to 3 months."),
        ("Can I do an oil burner tune-up myself?", "You can change the air filter and keep the area clean. The nozzle, oil filter and combustion adjustments need a licensed tech with a combustion analyzer, and air in the oil line has to be bled after a filter change."),
        ("How many times can I press the reset button on my oil burner?", "Once. If it doesn't stay running, call for service. Repeated presses can fill the chamber with unburned oil and cause a puffback or fire."),
        ("Should I keep my oil tank full in summer?", "Yes. A full tank leaves less room for air, which means less condensation and less rust and sludge inside the tank."),
    ],
    related=["when-to-service-furnace", "winter-home-checklist", "how-often-to-change-air-filter"],
))

# ---------------------------------------------------------------- air filter
G.append(dict(
    slug="how-often-to-change-air-filter",
    title="How Often to Change Your Air Filter (HVAC and Furnace) | Dwellable",
    desc="Change a 1 inch HVAC filter every 1 to 3 months and a thick 4 to 5 inch filter every 6 to 12 months. How to find your size, which MERV rating to buy, and how to put it in the right way.",
    h1="How often should you change your air filter?",
    crumb="Changing your air filter",
    read="4 minute read",
    stat="Every 1 to 3 months",
    quick="Most 1 inch filters need changing every one to three months, and thicker 4 to 5 inch filters every six months to a year, though pets and allergies mean you'll want to change them a little more often.",
    cta_short="Tell Dwellable when you change it and it will remind you when the next one is due.",
    body="""
  <h2>How often, by situation</h2>
  <table>
    <thead><tr><th>Your home</th><th>1 inch filter</th><th>4 to 5 inch filter</th></tr></thead>
    <tbody>
      <tr><td>No pets, no allergies</td><td>Every 90 days</td><td>Every 12 months</td></tr>
      <tr><td>One pet</td><td>Every 60 days</td><td>Every 6 to 9 months</td></tr>
      <tr><td>Several pets or allergies</td><td>Every 30 to 45 days</td><td>Every 6 months</td></tr>
      <tr><td>Peak summer or winter, or renovation dust</td><td>Every 30 days</td><td>Check every 3 months</td></tr>
    </tbody>
  </table>

  <h2>Find the right size</h2>
  <p>The size is printed on the edge of the filter you have now, like <b>16 x 25 x 1</b> (width x height x thickness, in inches). Write it down or take a photo so you have it next time. If there's no filter, measure the slot. The filter usually sits where the return duct meets the furnace, or behind a large grille in a wall or ceiling.</p>

  <h2>Which filter to buy</h2>
  <div class="causes">
    <div class="cause"><span class="clue">Most homes</span><h3>MERV 8 to 11</h3><p>Catches dust, pollen and pet hair without choking airflow. A good default.</p></div>
    <div class="cause"><span class="clue">Allergies</span><h3>MERV 13</h3><p>Catches finer particles like smoke. Check that your system can handle it: a filter that's too dense makes the blower work harder.</p></div>
    <div class="cause"><span class="clue">Skip</span><h3>Flimsy fiberglass filters</h3><p>Cheap, but they mostly protect the furnace, not your air.</p></div>
  </div>

  <h2>How to change it</h2>
  <ol class="steps">
    <li><b>Turn the system off</b> at the thermostat.</li>
    <li><b>Slide the old filter out</b> and note which way the arrow on its edge points.</li>
    <li><b>Put the new one in with the arrow pointing toward the furnace</b> (in the direction the air flows, away from the return grille).</li>
    <li><b>Write the date on the edge</b> with a marker, then turn the system back on.</li>
  </ol>

  <h2>What happens if you don't change it</h2>
  <ul>
    <li>The furnace overheats and shuts itself off, so rooms don't warm up.</li>
    <li>The AC coil can freeze over in summer.</li>
    <li>Energy bills go up because the blower works harder.</li>
    <li>Dust builds up inside the system, which leads to repairs.</li>
  </ul>

  <h2>What it typically costs</h2>
  <table>
    <thead><tr><th>Filter</th><th>Typical price</th></tr></thead>
    <tbody>
      <tr><td>1 inch, MERV 8</td><td>$5 to $12 each</td></tr>
      <tr><td>1 inch, MERV 11 to 13</td><td>$12 to $25 each</td></tr>
      <tr><td>4 to 5 inch media filter</td><td>$25 to $60 each</td></tr>
    </tbody>
  </table>
""",
    cta=("Never guess when you changed it last", "Tell Dwellable when you change your filter and it reminds you when the next one is due, based on your filter and your home."),
    faqs=[
        ("Can a dirty air filter stop my furnace from working?", "Yes. Most furnaces shut themselves off when they overheat, and a clogged filter is the most common reason. If the furnace keeps turning off, change the filter first."),
        ("Does the arrow on the filter matter?", "Yes. Point it toward the furnace, in the direction air flows. Backwards, the filter catches less and can bend or collapse."),
        ("Is a higher MERV filter always better?", "No. Very dense filters restrict airflow in some systems. MERV 8 to 11 suits most homes. Use MERV 13 only if your system handles it, or ask your HVAC tech."),
        ("Are washable filters worth it?", "They save money over time, but they must be cleaned and fully dried every month, and they usually catch less than a good disposable filter."),
    ],
    related=["when-to-service-furnace", "winter-home-checklist", "water-stain-on-ceiling"],
))

# ---------------------------------------------------------------- gutters
G.append(dict(
    slug="when-to-clean-gutters",
    title="When to Clean Your Gutters (and How Often) | Dwellable",
    desc="Clean gutters at least twice a year: late spring and late fall after the leaves drop, before the first freeze. More often with overhanging trees. Signs they're clogged, how to do it safely, and costs.",
    h1="When should you clean your gutters?",
    crumb="Cleaning gutters",
    read="4 minute read",
    stat="Twice a year, at least",
    quick="Clean them in late spring and again in late fall once most of the leaves are down, and plan on every few months if trees hang over the roof.",
    cta_short="Dwellable reminds you before the leaves and the freeze, and can find someone to do it for you.",
    body="""
  <h2>Why the timing matters</h2>
  <p>Clogged gutters overflow, and the water lands right next to your foundation. Over time that means a wet basement, rotted fascia boards and peeling paint. In cold climates, a clogged gutter in winter also helps <b>ice dams</b> form, which push water under the shingles and into the ceiling.</p>

  <h2>A simple schedule</h2>
  <table>
    <thead><tr><th>Your yard</th><th>How often</th></tr></thead>
    <tbody>
      <tr><td>No trees near the roof</td><td>Once or twice a year</td></tr>
      <tr><td>Some trees nearby</td><td>Twice a year (spring and late fall)</td></tr>
      <tr><td>Trees hanging over the roof</td><td>Every 3 months</td></tr>
      <tr><td>Pine trees</td><td>Every 3 months, all year</td></tr>
    </tbody>
  </table>
  <p class="note">Also check after any big storm that brings down branches and leaves.</p>

  <h2>Signs they need cleaning now</h2>
  <div class="causes">
    <div class="cause"><span class="clue">During rain</span><h3>Water spills over the edge</h3><p>The clearest sign. Watch during a heavy rain.</p></div>
    <div class="cause"><span class="clue">From the ground</span><h3>Plants growing in the gutter</h3><p>If seedlings are growing up there, there's a lot of packed debris.</p></div>
    <div class="cause"><span class="clue">On the house</span><h3>Stains or peeling paint under the gutters</h3><p>Water has been running down the siding instead of through the downspout.</p></div>
    <div class="cause"><span class="clue">On the gutter</span><h3>Sagging or pulling away</h3><p>Wet debris is heavy. A gutter that sags is holding water.</p></div>
  </div>

  <h2>How to clean them safely</h2>
  <ol class="steps">
    <li><b>Use a sturdy ladder on flat, firm ground</b>, with someone holding it. Never lean the ladder on the gutter itself.</li>
    <li><b>Scoop debris into a bucket</b> with gloves or a plastic scoop, working toward the downspout.</li>
    <li><b>Flush with a hose.</b> Water should run freely to the downspout. If it backs up, the downspout is clogged: spray up from the bottom, or use a plumber's snake.</li>
    <li><b>Check the downspout outlet.</b> Water should land at least 4 to 6 feet away from the house. Add an extension if it doesn't.</li>
  </ol>
  <p>If your roof is two stories or steep, hire it out. Ladder falls are one of the most common home injuries.</p>

  <h2>What it typically costs</h2>
  <table>
    <thead><tr><th>Service</th><th>Typical US range</th></tr></thead>
    <tbody>
      <tr><td>Professional cleaning, one story</td><td>$100 to $250</td></tr>
      <tr><td>Professional cleaning, two stories</td><td>$150 to $350</td></tr>
      <tr><td>Downspout extension (DIY)</td><td>$10 to $30</td></tr>
      <tr><td>Gutter guards, installed</td><td>$7 to $25 per foot</td></tr>
    </tbody>
  </table>
  <p class="note">Gutter guards cut down on cleaning but don't end it. Most still need a check once a year.</p>
""",
    cta=("Get reminded when it's actually time", "Dwellable knows your area and the season. It reminds you to clean the gutters before the leaves and the freeze, and finds a well-reviewed local company if you'd rather not climb a ladder."),
    faqs=[
        ("What month should I clean my gutters?", "Late spring (May or June) and late fall (November or early December, after most leaves fall). In warm climates without a freeze, spring and fall are still a good rhythm."),
        ("Is it bad to clean gutters too early in fall?", "Only in that you'll likely do it again. If the trees are still full of leaves, the gutters will fill back up. Wait until most leaves are down, but before the first hard freeze."),
        ("Can clogged gutters cause a leak inside?", "Yes. Overflow can soak the wall and foundation, and in winter clogged gutters help ice dams form, which push water under the shingles and into ceilings."),
        ("Are gutter guards worth it?", "If you have a lot of trees, often yes. They reduce how often you clean. They aren't maintenance free, and fine debris like pine needles can still get through some types."),
    ],
    related=["winter-home-checklist", "water-stain-on-ceiling", "how-often-to-water-lawn"],
))

# ---------------------------------------------------------------- lawn watering
G.append(dict(
    slug="how-often-to-water-lawn",
    title="How Often to Water Your Lawn in Summer Heat | Dwellable",
    desc="Most lawns need about 1 inch of water a week, and 1 to 1.5 inches in a heat wave. Water deeply 2 to 3 times a week in the early morning, not a little every day. How to measure it and spot a thirsty lawn.",
    h1="How often should you water your lawn in summer?",
    crumb="Watering your lawn",
    read="4 minute read",
    stat="About 1 inch a week",
    quick="Most lawns need about an inch of water a week, rain included, given in two or three deep waterings early in the morning rather than a little every day.",
    cta_short="Text Dwellable to ask whether you should water this week.",
    body="""
  <h2>How much, by situation</h2>
  <table>
    <thead><tr><th>Conditions</th><th>Water per week</th><th>How often</th></tr></thead>
    <tbody>
      <tr><td>Mild summer weather</td><td>About 1 inch</td><td>2 times</td></tr>
      <tr><td>Heat wave (90s and above)</td><td>1 to 1.5 inches</td><td>3 times</td></tr>
      <tr><td>Sandy soil</td><td>About 1 inch</td><td>3 smaller waterings</td></tr>
      <tr><td>Clay soil</td><td>About 1 inch</td><td>2 waterings, in short cycles so it soaks in</td></tr>
      <tr><td>New seed or sod</td><td>Keep the top inch moist</td><td>Daily, lightly, for 2 to 3 weeks</td></tr>
    </tbody>
  </table>
  <p class="note">Count the rain. If you got an inch of rain this week, skip watering.</p>

  <h2>Best time to water</h2>
  <p><b>Early morning, roughly 4 to 10 am.</b> It's cooler and less windy, so less water evaporates, and the grass dries off during the day. Evening watering leaves the grass wet all night, which invites fungus. Midday watering loses a lot to evaporation.</p>

  <h2>How to tell how much you're putting down</h2>
  <ol class="steps">
    <li><b>Set out a few empty tuna cans</b> (or any straight-sided cans) around the lawn.</li>
    <li><b>Run your sprinkler for 15 minutes</b> and measure the water in the cans.</li>
    <li><b>Do the math.</b> If you got a quarter inch in 15 minutes, you need about 30 minutes per watering to put down half an inch.</li>
  </ol>

  <h2>Signs your lawn is thirsty</h2>
  <div class="causes">
    <div class="cause"><span class="clue">Footprint test</span><h3>Footprints stay</h3><p>Walk across it. If the grass doesn't spring back within a few minutes, it needs water.</p></div>
    <div class="cause"><span class="clue">Color</span><h3>Blue-gray tint</h3><p>Grass turns a dull blue-gray before it turns brown.</p></div>
    <div class="cause"><span class="clue">Blades</span><h3>Folded or curled blades</h3><p>Grass curls its blades to save water.</p></div>
  </div>

  <h2>A few more tips for hot weather</h2>
  <ul>
    <li><b>Mow higher.</b> Taller grass shades the soil and holds moisture. Raise the mower to 3 to 4 inches for most cool-season grasses.</li>
    <li><b>Brown isn't always dead.</b> Cool-season grasses like fescue and bluegrass go dormant in long heat and come back when it cools. Water about half an inch every 2 weeks to keep the roots alive.</li>
    <li><b>Check local rules.</b> Many towns limit watering days in summer.</li>
    <li><b>Ease off in fall.</b> As nights cool, cut back to about once a week, and stop once the ground starts to freeze.</li>
  </ul>
""",
    cta=("Watering advice for your yard and your weather", "Dwellable knows your area. Text it to ask if you should water this week, and it reminds you to winterize your sprinklers before the freeze."),
    faqs=[
        ("Is it better to water every day or a few times a week?", "A few times a week, deeply. Daily light watering keeps roots near the surface, so the lawn struggles in heat. The exception is new seed or sod, which needs light daily watering for the first few weeks."),
        ("How long should I run my sprinklers?", "It depends on your sprinkler. Use the tuna can test to see how much it puts down in 15 minutes, then aim for about half an inch per session, 2 or 3 times a week."),
        ("Should I water my lawn during a heat wave?", "Yes, early in the morning, about 1 to 1.5 inches a week. Or let it go dormant and give it about half an inch every 2 weeks to keep the roots alive."),
        ("Is it bad to water at night?", "It's not the best time. Grass that stays wet overnight is more likely to get fungus. Early morning is better."),
    ],
    related=["when-to-clean-gutters", "winter-home-checklist", "when-to-service-furnace"],
))

# ---------------------------------------------------------------- winter checklist
G.append(dict(
    slug="winter-home-checklist",
    title="Winter Home Maintenance Checklist: How to Get Your House Ready | Dwellable",
    desc="A simple checklist to get your home ready for winter: furnace service, outdoor faucets, gutters, sprinklers, chimney, septic, smoke and CO alarms, and frozen pipes. What to do and when.",
    h1="How to get your home ready for winter",
    crumb="Winter checklist",
    read="6 minute read",
    stat="Before the first hard freeze",
    quick="October and November are the time to service the furnace, shut off outdoor faucets, clean the gutters and test your alarms, before a hard freeze makes any of it urgent.",
    cta_short="Dwellable builds a winter list from your actual house and reminds you of each task.",
    urgent=("Before the first hard freeze", [
        "<b>Disconnect garden hoses.</b> A hose left on traps water in the faucet, which can freeze and split the pipe inside the wall.",
        "<b>Shut off and drain outdoor faucets</b> if they have an indoor shutoff valve.",
        "<b>Blow out the sprinkler system</b> so water left in the lines doesn't freeze and crack them.",
    ]),
    body="""
  <h2>Outside the house</h2>
  <ul class="checks">
    <li><b>Disconnect hoses</b> and drain outdoor faucets.</li>
    <li><b>Clean the gutters</b> after most leaves fall. See <a href="/guides/when-to-clean-gutters">when to clean your gutters</a>.</li>
    <li><b>Check the roof from the ground</b> with binoculars for missing or lifted shingles.</li>
    <li><b>Blow out the sprinklers</b> and shut off their water supply.</li>
    <li><b>Seal gaps</b> around windows, doors and where pipes enter the house. Caulk is cheap and keeps out drafts and mice.</li>
    <li><b>Trim branches</b> that hang over the roof or power lines. Snow and ice make them heavy.</li>
    <li><b>Store or cover outdoor furniture and the grill.</b></li>
  </ul>

  <h2>Heating and safety</h2>
  <ul class="checks">
    <li><b>Service the furnace or boiler.</b> See <a href="/guides/when-to-service-furnace">when to service your furnace</a>, or the <a href="/guides/oil-burner-tune-up">oil burner tune-up guide</a> if you heat with oil.</li>
    <li><b>Put in a fresh air filter.</b> See <a href="/guides/how-often-to-change-air-filter">how often to change it</a>.</li>
    <li><b>Test smoke and carbon monoxide alarms</b> and replace batteries. Every level needs a CO alarm if you have gas, oil or a fireplace.</li>
    <li><b>Get the chimney swept and inspected</b> before your first fire of the season.</li>
    <li><b>Reverse ceiling fans</b> to spin clockwise on low. That pushes warm air down.</li>
  </ul>

  <h2>Pipes and water</h2>
  <ul class="checks">
    <li><b>Find your main water shutoff</b> and make sure it turns. If a pipe bursts, this is the first thing you'll need.</li>
    <li><b>Insulate exposed pipes</b> in the garage, crawlspace, attic or along outside walls. Foam sleeves cost a few dollars.</li>
    <li><b>Flush the water heater</b> if it's been a year. See <a href="/guides/how-to-flush-water-heater">how to flush a water heater</a>.</li>
    <li><b>Septic owners:</b> if pumping is due (most tanks every 3 to 5 years), do it before the ground freezes.</li>
  </ul>

  <h2>When it gets very cold</h2>
  <ol class="steps">
    <li><b>Keep the heat at 55°F or higher</b>, even when you're away.</li>
    <li><b>Open cabinet doors under sinks</b> on outside walls so warm air reaches the pipes.</li>
    <li><b>Let a faucet drip</b> on the coldest nights if a pipe has frozen before.</li>
    <li><b>If a pipe freezes,</b> open the faucet and warm the pipe with a hair dryer. Never use an open flame. If it bursts, shut off the main water right away.</li>
  </ol>

  <h2>What it typically costs</h2>
  <table>
    <thead><tr><th>Task</th><th>Typical US range</th></tr></thead>
    <tbody>
      <tr><td>Furnace tune-up</td><td>$80 to $200</td></tr>
      <tr><td>Chimney sweep and inspection</td><td>$150 to $350</td></tr>
      <tr><td>Sprinkler blowout</td><td>$75 to $150</td></tr>
      <tr><td>Gutter cleaning</td><td>$100 to $350</td></tr>
      <tr><td>Septic pumping</td><td>$300 to $600</td></tr>
      <tr><td>Pipe insulation and caulk (DIY)</td><td>$20 to $60</td></tr>
    </tbody>
  </table>
""",
    cta=("Get a winter checklist for your home", "Dwellable builds the list from your actual house: your heating, your water heater, your roof and your climate. It reminds you of each task at the right time."),
    faqs=[
        ("When should I start winterizing my house?", "October or November for most of the US, before the first hard freeze. Do the outdoor water tasks first, since those are the ones a freeze can damage."),
        ("Do I need to shut off outdoor faucets in winter?", "Yes, if they have an indoor shutoff valve. Close it, then open the outdoor faucet to drain it. Frost-free faucets don't need the shutoff, but you must still disconnect the hose."),
        ("What temperature should I keep my house to avoid frozen pipes?", "At least 55°F, even when you're away. Pipes along outside walls, in garages or in crawlspaces freeze first."),
        ("Do I need my chimney cleaned every year?", "Get it inspected every year if you use the fireplace. It needs sweeping when soot builds up, which for regular wood burners is usually yearly."),
    ],
    related=["when-to-service-furnace", "when-to-clean-gutters", "how-to-flush-water-heater"],
))

# ---------------------------------------------------------------- water heater
G.append(dict(
    slug="how-to-flush-water-heater",
    title="How to Flush a Water Heater (and How Often) | Dwellable",
    desc="Flush a tank water heater once a year, twice with hard water, to clear sediment. Step by step for gas and electric tanks, how tankless heaters differ, signs of trouble, and typical costs.",
    h1="How to flush a water heater, and how often",
    crumb="Flushing a water heater",
    read="5 minute read",
    stat="Once a year",
    quick="Flush a tank water heater once a year, or every six months with hard water, and descale a tankless heater about as often.",
    cta_short="Text Dwellable a photo of the label and it will work out your heater's age and when to flush it.",
    urgent=("Before you start", [
        "<b>Electric heater: turn off the breaker first,</b> and keep it off until the tank is full again. Heating an empty tank burns out the elements.",
        "<b>The water is hot.</b> Let it cool for a few hours, or be careful with the hose and where it drains.",
        "<b>Water leaking from the bottom of the tank</b> usually means the tank itself is failing. Flushing won't fix that. Call a plumber.",
    ]),
    body="""
  <h2>Signs it needs a flush</h2>
  <div class="causes">
    <div class="cause"><span class="clue">Sound</span><h3>Rumbling or popping</h3><p>Water trapped under the sediment boils and pops as the burner heats it.</p></div>
    <div class="cause"><span class="clue">Water</span><h3>Rusty or sandy hot water</h3><p>Sediment or rust is coming out with the water.</p></div>
    <div class="cause"><span class="clue">Comfort</span><h3>Less hot water than before</h3><p>Sediment takes up room in the tank and blocks the heat.</p></div>
  </div>

  <h2>Step by step (tank heaters)</h2>
  <ol class="steps">
    <li><b>Turn off the heat.</b> Electric: switch off the breaker. Gas: set the control to "Pilot" or "Vacation".</li>
    <li><b>Shut off the cold water supply</b> at the valve on the pipe going into the top of the tank.</li>
    <li><b>Connect a garden hose</b> to the drain valve near the bottom, and run the other end to a floor drain, a bucket, or outside below the level of the tank.</li>
    <li><b>Open a hot water faucet</b> somewhere in the house. This lets air in so the tank drains.</li>
    <li><b>Open the drain valve.</b> Let it drain until the water runs clear. If it slows to a trickle, open the cold supply for a few seconds to stir up the sediment, then close it again.</li>
    <li><b>Close the drain valve and remove the hose.</b></li>
    <li><b>Turn the cold water back on</b> and wait until the open hot faucet runs a steady stream with no sputtering. That means the tank is full.</li>
    <li><b>Turn the heat back on</b> (breaker, or gas control back to its setting). Hot water returns in about an hour.</li>
  </ol>

  <h2>Tankless heaters are different</h2>
  <p>A tankless heater doesn't hold sediment the same way, but minerals build up inside it. Once a year, descale it: shut off the power and water, connect a small pump to the service valves, and run white vinegar or a descaling solution through it for about an hour. Many plumbers include this in a yearly visit.</p>

  <h2>Make it last longer</h2>
  <ul>
    <li><b>Check the anode rod every 3 to 5 years.</b> It's a metal rod inside the tank that corrodes so the tank doesn't. Replacing a worn one can add years.</li>
    <li><b>Test the relief valve once a year.</b> Lift the lever briefly. Water should flow out the pipe and stop when you let go.</li>
    <li><b>Set it to 120°F.</b> Hot enough for most homes, and it saves energy and prevents scalding.</li>
    <li><b>Know its age.</b> Most tank heaters last 8 to 12 years. The year is usually in the serial number on the label.</li>
  </ul>

  <h2>What it typically costs</h2>
  <table>
    <thead><tr><th>Service</th><th>Typical US range</th></tr></thead>
    <tbody>
      <tr><td>DIY flush</td><td>Free (you need a garden hose)</td></tr>
      <tr><td>Professional flush</td><td>$100 to $200</td></tr>
      <tr><td>Tankless descaling</td><td>$150 to $300</td></tr>
      <tr><td>Anode rod replacement</td><td>$150 to $350</td></tr>
      <tr><td>New tank water heater, installed</td><td>$1,200 to $3,500</td></tr>
    </tbody>
  </table>
""",
    cta=("Know when your water heater needs care", "Tell Dwellable about your water heater, or text it a photo of the label. It works out the age and type, reminds you when to flush it, and tells you when it's nearing the end of its life."),
    faqs=[
        ("How often should I flush my water heater?", "Once a year for most homes, every 6 months with hard water. If it's never been flushed and it's over 6 years old, ask a plumber first: old sediment can clog the drain valve."),
        ("What happens if I never flush my water heater?", "Sediment builds up, the heater gets noisy and less efficient, you get less hot water, and the tank tends to fail sooner."),
        ("Can I flush a water heater without draining it completely?", "Yes. Many people open the drain valve with the cold water still on and let it run until the water is clear. A full drain clears more sediment."),
        ("Do tankless water heaters need flushing?", "They need descaling instead, usually once a year, to clear mineral buildup from the heat exchanger."),
    ],
    related=["winter-home-checklist", "when-to-service-furnace", "water-stain-on-ceiling"],
))

from winter_guides import W
G.extend(W)
for _g in W: TITLES[_g["slug"]] = _g["crumb"][0].upper() + _g["crumb"][1:]

# ---------------------------------------------------------------- ceiling stain (from the Nov 26 draft)
G.append(dict(
    slug="water-stain-on-ceiling",
    title="Water Stain on Your Ceiling: What It Means and What to Do | Dwellable",
    desc="A brown or yellow ring on the ceiling means water got there. How to tell if it's still leaking, the 5 usual causes, what to do today, when to call a pro, and typical repair costs.",
    h1="Water stain on your ceiling? Here's what it means.",
    crumb="Water stain on ceiling",
    read="5 minute read",
    stat="First, check if it's still leaking",
    quick="A brown or yellow ring means water reached the ceiling from above, usually from a bathroom or pipe overhead, the roof, or an AC unit in the attic, and an old dry stain can wait a few days while one that's damp, growing or sagging needs attention today.",
    cta=("Not sure what you're looking at?", "x"),
    cta_short="Text Dwellable a photo of the stain and it will tell you what's likely going on and whether it can wait.",
    urgent=("Act today if you see any of these", ['<b>The ceiling is sagging or bulging.</b> Water is pooling above it. Put a bucket underneath and keep people out from under it.', "<b>It's dripping or near a light fixture.</b> Turn off that circuit at the breaker before touching anything.", "<b>It's spreading fast and there's a bathroom or pipes above.</b> Shut off the water at the main valve and call a plumber."]),
    body='  <figure>\n    <img src="/assets/stain.webp" width="400" height="610" alt="A brown water stain ring on a white ceiling">\n    <figcaption>The ring forms where water dried and left minerals behind. Darker, sharper edges usually mean the water came back more than once.</figcaption>\n  </figure>\n\n  <h2>Step 1: Is it still leaking?</h2>\n  <ol class="steps">\n    <li><b>Feel it.</b> Press gently with a dry hand. Damp, soft or cool spots mean water is still present.</li>\n    <li><b>Mark the edge.</b> Trace around the stain lightly in pencil and take a phone photo with the date.</li>\n    <li><b>Watch for a few days.</b> Check after rain, and after someone showers or flushes upstairs. If it grows past your line, the leak is active.</li>\n  </ol>\n\n  <h2>Step 2: Find the likely cause</h2>\n  <p>Look at what\'s directly above the stain and when it showed up.</p>\n  <div class="causes">\n    <div class="cause"><span class="clue">Bathroom above</span><h3>Shower, tub or toilet</h3><p>Worn caulk or grout around a tub, a leaking shower valve, or a failed toilet wax ring. Often grows after showers, not after rain.</p></div>\n    <div class="cause"><span class="clue">Appears after rain</span><h3>Roof or flashing leak</h3><p>Common near chimneys, vents and skylights, where flashing seals the gaps. Water can travel along rafters, so the stain may be a few feet from the actual hole.</p></div>\n    <div class="cause"><span class="clue">Winter, cold climates</span><h3>Ice dams</h3><p>Snow melts, refreezes at the roof edge, and backs water under the shingles. Stains usually show up near exterior walls.</p></div>\n    <div class="cause"><span class="clue">Summer, AC in the attic</span><h3>AC drain line or drip pan</h3><p>A clogged condensate line overflows the pan under the air handler. Stains appear on hot days when the AC runs a lot.</p></div>\n    <div class="cause"><span class="clue">Any time</span><h3>Supply or drain pipe</h3><p>A slow drip from a pipe joint in the ceiling. Often a steady stain that grows regardless of weather.</p></div>\n  </div>\n\n  <h2>Step 3: What to do</h2>\n  <ol class="steps">\n    <li><b>Stop the water first.</b> Fixing the stain before the source just wastes paint.</li>\n    <li><b>Look from above if you safely can.</b> Check the attic with a flashlight for wet insulation, dark wood or drips. Step only on the joists, never on the insulation between them.</li>\n    <li><b>Dry it out.</b> Run a fan and dehumidifier. Mold can start growing in wet drywall within 24 to 48 hours.</li>\n    <li><b>Cover the stain last.</b> Once it\'s fixed and fully dry, use a stain-blocking primer (shellac or oil-based), then ceiling paint. Regular paint alone lets the stain bleed back through.</li>\n  </ol>\n\n  <h2>When to call a pro</h2>\n  <ul>\n    <li><b>Roofer:</b> the stain appears after rain, or you see daylight or wet wood in the attic.</li>\n    <li><b>Plumber:</b> the stain is under a bathroom or kitchen, or grows when water is used.</li>\n    <li><b>HVAC tech:</b> the stain is under the attic air handler, or shows up when the AC runs.</li>\n    <li><b>Drywall repair:</b> the ceiling is soft, crumbling or sagging, or the stain is bigger than a dinner plate.</li>\n  </ul>\n\n  <h2>What it typically costs</h2>\n  <table>\n    <thead><tr><th>Repair</th><th>Typical US range</th></tr></thead>\n    <tbody>\n      <tr><td>Stain-blocking primer and paint (DIY)</td><td>$20 to $50</td></tr>\n      <tr><td>Simple plumbing repair (caulk, wax ring, valve)</td><td>$150 to $500</td></tr>\n      <tr><td>Minor roof or flashing repair</td><td>$400 to $1,500</td></tr>\n      <tr><td>AC condensate line cleared</td><td>$100 to $250</td></tr>\n      <tr><td>Drywall ceiling patch and paint</td><td>$300 to $1,000</td></tr>\n    </tbody>\n  </table>\n  <p class="note">Rough ranges. Prices vary a lot by area and by how far the water spread.</p>\n',
    faqs=[
        ("Is a water stain on the ceiling an emergency?", "Usually not, but it is urgent if the ceiling is sagging, water is dripping, or the stain is near a light fixture. Turn off power to that area, put a bucket underneath, and call a pro today."),
        ("Will homeowners insurance cover it?", "Often, if the damage was sudden, like a burst pipe. Slow leaks and wear are usually not covered. Take dated photos before any repair and check your policy."),
        ("Can I just paint over it?", "Only after the leak is fixed and the spot is fully dry. Prime with a stain-blocking primer first, or the stain will come back through."),
        ("How much does it cost to fix?", "Covering the stain is cheap. The real cost is the source: a few hundred dollars for most plumbing fixes, several hundred to about $1,500 for a minor roof repair."),
    ],
    related=["frozen-pipes", "when-to-clean-gutters", "how-to-flush-water-heater"],
))

ORDER = ["frozen-pipes", "furnace-not-working", "window-condensation-winter-humidity", "best-thermostat-setting-winter", "how-to-bleed-a-radiator", "ice-on-steps-and-walkways", "space-heater-safety", "chimney-sweep", "carbon-monoxide-detectors", "when-to-service-furnace", "oil-burner-tune-up", "how-often-to-change-air-filter", "winter-home-checklist",
         "when-to-clean-gutters", "how-to-flush-water-heater", "how-often-to-water-lawn", "water-stain-on-ceiling"]

SUMMARIES = {
    "frozen-pipes": "How to keep pipes from freezing, thaw one safely, and what to do if one bursts.",
    "furnace-not-working": "Eight things to check before you pay for a no-heat call.",
    "window-condensation-winter-humidity": "Why windows get wet in winter and the right indoor humidity for each temperature.",
    "best-thermostat-setting-winter": "68°F when you're home, a little cooler at night, and what's different with a heat pump.",
    "how-to-bleed-a-radiator": "Cold at the top means air inside. How to let it out, step by step.",
    "ice-on-steps-and-walkways": "Which ice melt to use, how much to put down, and how to stop ice from forming.",
    "space-heater-safety": "Three feet of space, straight into the wall, and off when you leave the room.",
    "chimney-sweep": "Inspect it every year, sweep it when needed, and the warning signs to watch for.",
    "carbon-monoxide-detectors": "How many you need, where they go, and when to replace them.",
    "oil-burner-tune-up": "Once a year in late summer. What the tech does, the oil filter and nozzle, and the reset button rule.",
    "when-to-service-furnace": "Once a year each, at the right time of year, and what a tune-up covers.",
    "how-often-to-change-air-filter": "Every 1 to 3 months for most filters. Sizes, MERV ratings and which way it goes in.",
    "winter-home-checklist": "Outdoor faucets, gutters, furnace, chimney and frozen pipes, before the first freeze.",
    "when-to-clean-gutters": "Twice a year, more with trees. Signs they're clogged and how to do it safely.",
    "how-to-flush-water-heater": "Once a year, step by step, plus tankless heaters and how to make it last.",
    "how-often-to-water-lawn": "About an inch a week, deep and early. How to measure it and spot a thirsty lawn.",
    "water-stain-on-ceiling": "How to tell if it's still leaking, the usual causes, and what to do today.",
}

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{ogtype}">
<meta property="og:title" content="{h1}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/house-192.webp">
<meta name="apple-itunes-app" content="app-id=6444394386">
<link rel="icon" href="/favicon.png">
<link rel="preload" href="/assets/fonts/figtree-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/guides/guide.css">
<script type="application/ld+json">
{ld}
</script>
<script src="/guides/guide.js" defer></script>
</head>
<body>
<header class="gut"><nav aria-label="Main">
  <a class="brand" href="/"><img src="/assets/house-96.webp" width="38" height="38" alt="">dwellable</a>
  <a class="btn sm" href="/#top" data-cta="nav_text_us">Text us a photo</a>
</nav></header>

<main class="gut">
"""

FOOT = """</main>

<footer class="gut">
  <span>© 2026 Dwellable LLC</span>
  <span><a href="/">Home</a> · <a href="/guides/">Guides</a> · <a href="/terms.html">Terms</a> · <a href="/privacy-policy.html">Privacy</a></span>
</footer>
</body>
</html>
"""

e = html.escape
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def updated(g):
    y, m, _ = g.get("modified", DATE).split("-")
    return f"Updated {MONTHS[int(m) - 1]} {y}"


def page(g):
    url = f"{SITE}/guides/{g['slug']}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": g["h1"], "description": g["desc"],
         "image": f"{SITE}/assets/house-192.webp", "datePublished": DATE, "dateModified": g.get("modified", DATE),
         "author": {"@type": "Organization", "name": "Dwellable", "url": SITE + "/"},
         "publisher": {"@type": "Organization", "name": "Dwellable",
                       "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/house-192.webp"}},
         "mainEntityOfPage": url},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Dwellable", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Guides", "item": f"{SITE}/guides/"},
            {"@type": "ListItem", "position": 3, "name": g["crumb"]}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faqs"]]},
    ]}
    out = HEAD.format(title=e(g["title"]), desc=e(g["desc"]), url=url, ogtype="article", h1=e(g["h1"]),
                      SITE=SITE, ld=json.dumps(ld, ensure_ascii=False, indent=1))
    out += f"""  <div class="crumbs"><a href="/">Dwellable</a> › <a href="/guides/">Guides</a> › {e(g['crumb'])}</div>
  <article>
  <h1>{e(g['h1'])}</h1>
  <div class="meta">{g['read']} · {updated(g)}</div>

  <aside class="cta-top" aria-label="Ask Dwellable">
    <img src="/assets/house-96.webp" width="44" height="44" alt="">
    <div class="txt"><b>{e(g['cta'][0])}</b><span>{e(g.get('cta_short') or g['cta'][1].split('. ')[0].rstrip('.') + '.')}</span></div>
    <div class="acts">
      <a class="btn sm" href="/#top" data-cta="get_dwellable_top" data-get>Get Dwellable</a>
      <span class="apps"><a href="https://apps.apple.com/app/id6444394386" data-cta="app_store_top">iPhone app</a> · <a href="https://play.google.com/store/apps/details?id=com.dwellable" data-cta="play_store_top">Android app</a></span>
    </div>
  </aside>

  <div class="quick">
    <b>The short answer</b>
""" + (f"    <div class=\"stat\">{e(g['stat'])}</div>\n" if g.get('stat') else "") + f"""    <p>{g['quick']}</p>
  </div>
"""
    if g.get("urgent"):
        head, items = g["urgent"]
        out += f"""
  <section class="urgent" aria-labelledby="now">
    <h2 id="now">{e(head)}</h2>
    <ul>
""" + "".join(f"      <li>{i}</li>\n" for i in items) + "    </ul>\n  </section>\n"
    out += g["body"]
    out += """
  <h2>Common questions</h2>
""" + "".join(f"  <details><summary>{e(q)}</summary><p>{e(a)}</p></details>\n" for q, a in g["faqs"])
    out += "\n  <h2>Related guides</h2>\n  <div class=\"related\">\n" + "".join(
        f"    <a href=\"/guides/{r}\">{e(TITLES[r])}</a>\n" for r in g["related"]) + "  </div>\n  </article>\n"
    out += FOOT
    return out


def index():
    url = f"{SITE}/guides/"
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Dwellable home guides", "url": url}
    out = HEAD.format(title="Home Maintenance Guides | Dwellable",
                      desc="Plain answers to the home questions people ask most: furnace service, air filters, gutters, water heaters, lawn watering, winter prep and ceiling leaks.",
                      url=url, ogtype="website", h1="Home maintenance guides", SITE=SITE,
                      ld=json.dumps(ld, indent=1))
    out += """  <div class="crumbs"><a href="/">Dwellable</a> › Guides</div>
  <h1>Home maintenance guides</h1>
  <p>Plain answers to the questions homeowners ask Dwellable most.</p>
  <div class="index">
""" + "".join(f"    <a href=\"/guides/{s}\"><b>{e(TITLES[s])}</b><span>{e(SUMMARIES[s])}</span></a>\n" for s in ORDER) + "  </div>\n"
    out += FOOT
    return out


for g in G:
    (OUT / "guides" / f"{g['slug']}.html").write_text(page(g))
(OUT / "guides" / "index.html").write_text(index())

# Sitemap: the public pages, guides included. robots.txt points at it.
MOD = {g["slug"]: g.get("modified", DATE) for g in G}
NEWEST = max(MOD.values())
urls = [(SITE + "/", "1.0", NEWEST), (SITE + "/guides/", "0.6", NEWEST)] + [(f"{SITE}/guides/{s}", "0.7", MOD[s]) for s in ORDER] + \
       [(SITE + "/terms.html", "0.2", DATE), (SITE + "/privacy-policy.html", "0.2", DATE)]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f"  <url><loc>{u}</loc><lastmod>{lm}</lastmod><priority>{pr}</priority></url>\n" for u, pr, lm in urls) + "</urlset>\n"
(OUT / "sitemap.xml").write_text(sm)
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print("built", len(G) + 1, "guides")
