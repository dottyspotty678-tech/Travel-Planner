#!/usr/bin/env python3
"""Build the India trip itinerary PDF (19 Mar - 2 Apr 2027).

Usage: python3 build_itinerary_pdf.py <output.pdf>
"""
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak,
                                Table, TableStyle, KeepTogether)

ORANGE = colors.HexColor("#FF6223")
SLATE = colors.HexColor("#282D37")
LIGHT = colors.HexColor("#F5F3F0")
MID = colors.HexColor("#6B7280")
GRID = colors.HexColor("#D1D5DB")

OUT = sys.argv[1]

styles = getSampleStyleSheet()


def st(name, base="Normal", **kw):
    return ParagraphStyle(name, parent=styles[base], **kw)


H_COVER = st("HCover", base="Title", fontName="Helvetica-Bold", fontSize=30, leading=36,
             textColor=SLATE, alignment=TA_CENTER, spaceAfter=6)
SUB_COVER = st("SubCover", fontName="Helvetica", fontSize=13, leading=18, textColor=MID,
               alignment=TA_CENTER)
H1 = st("H1x", base="Heading1", fontName="Helvetica-Bold", fontSize=18, leading=22,
        textColor=ORANGE, spaceBefore=6, spaceAfter=8)
H2 = st("H2x", base="Heading2", fontName="Helvetica-Bold", fontSize=13, leading=16,
        textColor=SLATE, spaceBefore=10, spaceAfter=4)
H3 = st("H3x", fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=ORANGE,
        spaceBefore=6, spaceAfter=2)
BODY = st("Bodyx", fontName="Helvetica", fontSize=9.5, leading=13.5, textColor=SLATE,
          spaceAfter=4)
BULL = st("Bullx", fontName="Helvetica", fontSize=9.5, leading=13.5, textColor=SLATE,
          leftIndent=10, spaceAfter=3)
SMALL = st("Smallx", fontName="Helvetica", fontSize=8.5, leading=11.5, textColor=MID,
           spaceAfter=3)
DAYMETA = st("DayMeta", fontName="Helvetica-Oblique", fontSize=9.5, leading=13,
             textColor=MID, spaceAfter=6)
CELL = st("Cellx", fontName="Helvetica", fontSize=7.4, leading=9.4, textColor=SLATE)
CELL_HDR = st("CellHdr", fontName="Helvetica-Bold", fontSize=7.8, leading=10,
              textColor=colors.white)
CELL_N = st("CellNx", fontName="Helvetica", fontSize=8.5, leading=11, textColor=SLATE)
CELL_B = st("CellBx", fontName="Helvetica-Bold", fontSize=8.5, leading=11, textColor=SLATE)
CELL_NH = st("CellNHx", fontName="Helvetica-Bold", fontSize=8.5, leading=11,
             textColor=colors.white)

P = Paragraph
story = []


def wrap_rows(rows, body_style, header_style=None):
    out = []
    for i, row in enumerate(rows):
        s = header_style if (i == 0 and header_style) else body_style
        out.append([P(str(c).replace("\n", "<br/>"), s) for c in row])
    return out


def day(num, date, theme, energy, weather, blocks):
    parts = [P(f"Day {num} — {date}", H2),
             P(f"<b>Theme:</b> {theme}   ·   <b>Energy:</b> {energy}   ·   {weather}", DAYMETA)]
    for title, items in blocks:
        parts.append(P(title, H3))
        for it in items:
            parts.append(P("· " + it, BULL))
    return KeepTogether(parts)


def checklist(title, items):
    story.append(P(title, H2))
    for i in items:
        story.append(P("[  ]  " + i, BULL))


# ---------------- COVER ----------------
story.append(Spacer(1, 60*mm))
story.append(P("INDIA", H_COVER))
story.append(P("Rajasthan, tigers &amp; the Taj — with Holi", SUB_COVER))
story.append(Spacer(1, 10*mm))
story.append(P("Friday 19 March – Friday 2 April 2027", SUB_COVER))
story.append(P("Two travellers · London (LHR) return", SUB_COVER))
story.append(Spacer(1, 6*mm))
rule = Table([[""]], colWidths=[60*mm], rowHeights=[1.2])
rule.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), ORANGE)]))
story.append(rule)
story.append(Spacer(1, 6*mm))
story.append(P("Delhi · Jaipur · Ranthambore · Bundi · Kumbhalgarh · Ranakpur · Udaipur · Agra", SUB_COVER))
story.append(PageBreak())

# ---------------- CONTENTS + OVERVIEW ----------------
story.append(P("Contents", H1))
for n, t in [("1", "Trip overview — why this trip, what it optimises for"),
             ("2", "Day-by-day itinerary"),
             ("3", "Reservations tracker — sorted by deadline"),
             ("4", "Budget summary"),
             ("5", "Packing list"),
             ("6", "Prep checklist"),
             ("7", "Emergency contacts")]:
    story.append(P(f"<b>{n}.</b>  {t}", BODY))
story.append(Spacer(1, 8))

story.append(P("1 · Trip overview", H1))
story.append(P(
    "This trip is built around three passions — <b>nature, architecture and food</b> — and one feeling: "
    "new experiences together. It is timed so that Holi (Monday 22 March 2027) lands on day 4 in Jaipur, "
    "tiger sightings at Ranthambore are near their dry-season peak, and the Easter bank holidays mean "
    "15 days away costs only 8 days of annual leave — landing home Friday with the whole weekend to "
    "reset before work.", BODY))
story.append(P(
    "The route runs one clean arc: land in Delhi, celebrate Holi in Jaipur, track tigers at "
    "Ranthambore, hike the Aravalli hills at Kumbhalgarh (including the through-trek to the Ranakpur Jain "
    "temple), slow down on Udaipur's lakes, and finish with the Taj Mahal at dawn before flying home. "
    "Roughly half the days are outdoors. Hikes and safaris anchor to dawn — by late March the heat owns "
    "the afternoons, so afternoons are for rest, rooftops and pools.", BODY))
story.append(P(
    "Style: mid-tier — family-run heritage havelis and a safari lodge, trains where they work, a car and "
    "driver through the hill country, one lakefront splurge in Udaipur. All-in envelope for two: "
    "£3,000–3,500 including flights.", BODY))
story.append(P("The shape of the trip", H2))
for line in [
    "Days 1–3: fly overnight, land Saturday lunchtime, sleep, early train to Jaipur for the Holika Dahan bonfires.",
    "Days 4–5: the festival days — Holi colours, then Amber Fort and the Pink City.",
    "Days 6–8: the wildlife days — tiger safaris (booked, Thursday 25th), Ranthambore Fort on foot, Chambal river by boat.",
    "Days 9–11: the hiking days — Bundi's stepwells en route, Kumbhalgarh's great wall at dawn, the sanctuary trek to Ranakpur.",
    "Day 12: the slow day — Udaipur's lakes, palace and ghats.",
    "Days 13–15: the finale — a dawn hike above Badi Lake, the Taj Mahal at sunrise, home for the weekend.",
]:
    story.append(P("· " + line, BULL))
story.append(PageBreak())

# ---------------- DAY BY DAY ----------------
story.append(P("2 · Day-by-day itinerary", H1))

story.append(day(1, "Friday 19 March", "Departure", "Low", "London: cool; pack the plane layer.",
    [("Night", [
        "Overnight flight London Heathrow → Delhi (booked; lands 13:15 Saturday local time, GMT+5:30). Eat light and sleep on board.",
        "Air Suvidha self-declaration form done within 24h before departure; e-visa printouts and hotel addresses in hand luggage."])]))

story.append(day(2, "Saturday 20 March", "Land soft in Delhi", "Low", "Delhi: ~33°C, dry, hazy sun.",
    [("Afternoon", [
        "Land 13:15. Allow 60–90 min for immigration and bags, then a prepaid taxi or Uber to a hotel near Connaught Place (~45 min) — 10 minutes from New Delhi station (NDLS) for tomorrow's early train.",
        "Jet-lag rule applies: no monuments, no tickets today. Late lunch near the hotel: Saravana Bhavan on Janpath — the South Indian dosa and thali institution, gentle on a travel stomach.",
        "Rest block, 90+ minutes."]),
     ("Evening", [
        "Optional, light: golden-hour stroll in Sunder Nursery — Mughal tombs in a heritage garden next to Humayun's Tomb (20 min taxi). Skip it without guilt if you're flagging.",
        "Early dinner near the hotel; in bed by 21:00 — the train leaves at 06:10.",
        "Backup: walk Connaught Place's colonnades instead of Sunder Nursery."])]))

story.append(day(3, "Sunday 21 March", "Train to Jaipur + Holika Dahan", "Medium", "Jaipur: ~34°C, clear.",
    [("Morning", [
        "12015 Ajmer Shatabdi, New Delhi (NDLS) 06:10 → Jaipur ~10:40. Chair Car (CC), veg breakfast served on board. Leave the hotel by 05:30 — the station is ~10 min. Sleep on the train.",
        "Check into the heritage haveli (ask for early check-in when you book)."]),
     ("Afternoon", [
        "Lassi at Lassiwala, 312 MI Road — the 1944 original, served in clay kulhads. Then a long nap."]),
     ("Evening", [
        "Holika Dahan after dusk: bonfires across the old city. The Govind Dev Ji temple / City Palace quarter has the traditional ceremony; your haveli's rooftop bonfire is the gentler option.",
        "Dinner: LMB (Laxmi Mishthan Bhandar), Johari Bazaar — Jaipur's vegetarian institution; order the raj kachori and ghewar. Walk-in.",
        "Backup if the Shatabdi is sold out: 20964 BSB SBIB Express from Old Delhi (DLI) 06:20, arriving ~11:00 (book 2A; runs from Varanasi, so delays are likely). Last resort: a car, ~£50–70."])]))

story.append(day(4, "Monday 22 March", "HOLI", "High (morning) / Low (afternoon)", "~34°C; you will be soaked and pink.",
    [("Morning", [
        "Anchor: Holi colours, 09:00–12:30. Best plan: a hosted haveli or hotel Holi (organised colours, music, food — ask your haveli when booking), or the Govind Dev Ji temple's flower-petal Holi for the traditional version.",
        "Wear throwaway whites; oil hair and skin beforehand; phones in waterproof pouches; stick to daytime celebrations and stay together in crowds."]),
     ("Afternoon", [
        "Everything closes on Holi — this is your built-in rest day. Long shower, long lunch at the haveli, sleep."]),
     ("Evening", [
        "Rooftop dinner at the haveli, or a walk once the streets calm (~17:00 onward).",
        "Backup: if your haveli hosts nothing, several Jaipur heritage hotels sell Holi-day passes — ask your haveli to book one the week before."])]))

story.append(day(5, "Tuesday 23 March", "Amber Fort + the Pink City", "High", "~34°C; fort walking done by 11:00.",
    [("Morning", [
        "Anchor: Amber Fort at opening (08:00), on foot up the old stepped path from the road (~15 min climb). 2–3h: Sheesh Mahal, ramparts, courtyards. Rs 500 pp plus optional audio guide.",
        "On the way back: Panna Meena ka Kund stepwell (10 min walk from the fort road) — the geometric stepwell of the photographs, free."]),
     ("Afternoon", [
        "Lunch back in town, then rest through the heat.",
        "City Palace museum (Rs 1,200 pp) or Jantar Mantar observatory — pick one, not both.",
        "Hawa Mahal's facade at golden hour from the cafe terraces opposite."]),
     ("Evening", [
        "Bazaar wander: Johari (gems, textiles) and Bapu (mojari shoes) bazaars.",
        "Dinner: the haveli rooftop, or back to LMB if Sunday's raj kachori earned a repeat.",
        "Backup if forted-out: Nahargarh Fort at sunset instead of City Palace — city panorama, cold drink at the terrace cafe."])]))

story.append(day(6, "Wednesday 24 March", "Train to tiger country", "Medium", "Sawai Madhopur: ~35°C.",
    [("Morning", [
        "12466 Ranthambore Express, Jaipur ~10:00 → Sawai Madhopur Junction (SWM) ~12:20. AC 3-tier (3A), or 2A if available. Lodge pickup from SWM; check in and lunch at the lodge (meals included from here)."]),
     ("Afternoon", [
        "Anchor: Ranthambore Fort on foot — the 1,000-year-old UNESCO hill fort stands inside the park and needs no safari permit: ramparts, temples, langurs, and the view over Padam Talao lake. 2–3h; go ~15:30 when the heat breaks.",
        "Confirm tomorrow's safari pickups with the lodge."]),
     ("Evening", [
        "Early dinner at the lodge; early night — tomorrow starts at 05:30.",
        "Backup if the fort feels too much after the train: the lodge pool and a bird walk in the gardens."])]))

story.append(day(7, "Thursday 25 March", "Safari day (booked)", "High (bookended) / Low (midday)", "Cold at 06:00 in an open jeep; hot by 10:00.",
    [("Morning", [
        "Anchor: dawn safari (~06:00–09:30). Late March is prime: tigers move to the lakes and waterholes. No zone closures on Thursdays.",
        "Big lodge breakfast after."]),
     ("Afternoon", [
        "Rest through the heat — pool, nap."]),
     ("Evening", [
        "Afternoon safari (~15:00–18:30) — different light; sightings are often better as animals return to water.",
        "Dinner at the lodge.",
        "Backup if a drive is cancelled: the lodge naturalist's walk in the buffer zone."])]))

story.append(day(8, "Friday 26 March", "Chambal river + rest", "Medium", "~35°C; the river is the cool place to be.",
    [("Morning", [
        "Anchor: Chambal gharial boat safari at Palighat (~1h drive) — a quiet boat on the National Chambal Sanctuary: gharial and mugger crocodiles, turtles, and 300+ bird species. Book through the lodge on arrival.",
        "Optional swap: a third Ranthambore drive if Thursday left you hungry — decide the night before."]),
     ("Afternoon", [
        "Long lunch, pack, real rest — tomorrow is the big transfer."]),
     ("Evening", [
        "Sunset walk around the lodge village; early dinner.",
        "Backup: lodge pool and a book. This is a planned do-little day."])]))

story.append(day(9, "Saturday 27 March", "The road to the hills, via Bundi", "Medium-High (transit)", "~35°C in Bundi; cooler air by evening at altitude.",
    [("Morning", [
        "Car and driver (~7h driving total): Sawai Madhopur → Bundi (~2.5h).",
        "Anchor: Bundi — Raniji ki Baori stepwell (one of Rajasthan's finest) and the murals of Bundi Palace below Taragarh fort. 2–3h including lunch."]),
     ("Afternoon", [
        "Continue Bundi → Kumbhalgarh/Kelwara (~4.5h through Aravalli backcountry). Check into a lodge near the Kumbhalgarh gate."]),
     ("Evening", [
        "Dinner at the lodge; confirm the trek guide and forest permits for Monday (permits need a day's notice).",
        "Backup if the drive overruns: drop Bundi Palace, keep the stepwell."])]))

story.append(day(10, "Sunday 28 March", "The Great Wall of India", "High (dawn) / Low (rest)", "Hill air: ~30°C; strong sun.",
    [("Morning", [
        "Anchor: Kumbhalgarh Fort at opening — a UNESCO hill fort at 1,100m whose 36km wall is the second-longest in the world. Walk the ramparts out and back as far as your legs vote (2–4h), before the heat.",
        "Architecture and nature together: a fortified ridge with leopard country on both sides."]),
     ("Afternoon", [
        "Lunch and a full rest block at the lodge."]),
     ("Evening", [
        "Short guided village or sanctuary-edge walk at golden hour, or the fort's light-and-sound show from the lawns.",
        "Early night before the trek."])]))

story.append(day(11, "Monday 29 March", "Trek to Ranakpur, arrive Udaipur", "High", "Start 06:30 to beat the heat; ~34°C by noon.",
    [("Morning", [
        "Anchor: the Kumbhalgarh → Ranakpur through-trek: ~4–5h guided descent through the Kumbhalgarh Wildlife Sanctuary (leopard, sambar and four-horned antelope country). Guide Rs 1,500–2,500 plus permits Rs 200–500, arranged via the lodge. Bags go ahead by car.",
        "The finish line: Ranakpur Jain Temple — 1,444 carved marble pillars, no two alike; open to non-Jains from 12:00."]),
     ("Afternoon", [
        "Lunch near Ranakpur, then drive to Udaipur (~2.5h). Check into the lake-view room in Lal Ghat — the splurge stay.",
        "Rest."]),
     ("Evening", [
        "Gangaur Ghat at dusk.",
        "Dinner: Millets of Mewar (Hanuman Ghat) — organic, millet-based Rajasthani cooking. Walk-in.",
        "Backup if legs are gone: rooftop dinner at the guesthouse."])]))

story.append(day(12, "Tuesday 30 March", "Udaipur slow day", "Low-Medium", "~35°C; a lakes-and-shade day.",
    [("Morning", [
        "Old city on foot: Jagdish Temple (morning bhajans), the ghats, lanes of miniature-painting workshops. All within 15 min walk of Lal Ghat."]),
     ("Afternoon", [
        "Anchor: City Palace of Udaipur (Rs 1,000+ pp) — Rajasthan's largest palace complex, 2–3h. 10 min walk.",
        "Sunset boat on Lake Pichola from the palace jetty, looping Jag Mandir island."]),
     ("Evening", [
        "Dinner: Ambrai at Amet Haveli — tables at water level facing the lit City Palace; the romantic dinner of the trip. Reserve 2–3 days ahead.",
        "Backup: Upre by 1559 AD, the rooftop above Lake Pichola Hotel."])]))

story.append(day(13, "Wednesday 31 March", "Dawn hike, fly north, position for the Taj", "High (front-loaded)", "Udaipur dawn cool; Agra ~35°C.",
    [("Morning", [
        "Optional: Bahubali Hills sunrise hike above Badi Lake (taxi 25 min, on the trail by 06:15, back by 08:30). Skip it if the trek legs are done.",
        "Fly Udaipur → Delhi (late-morning or midday, ~1h20)."]),
     ("Afternoon", [
        "Car Delhi → Agra on the Yamuna Expressway (~3.5h). Check in near the Taj's east gate.",
        "Buy tomorrow's Taj tickets online (Rs ~1,300 pp + Rs 200 mausoleum; the Taj is closed on Fridays — tomorrow is Thursday)."]),
     ("Evening", [
        "Sunset view of the Taj across the river from Mehtab Bagh gardens (Rs 300 pp, 20 min drive).",
        "Dinner: Pinch of Spice (Fatehabad Rd) for Mughlai, or Mama Chicken Mama Franky House on a budget. Early night.",
        "Backup if the day overruns: drop Mehtab Bagh."])]))

story.append(day(14, "Thursday 1 April", "Taj at dawn, back to Delhi", "High then done", "~36°C by noon; you'll be at the Taj in the cool.",
    [("Morning", [
        "Anchor: Taj Mahal at sunrise — east gate at opening (~05:45). First light and a fraction of midday's crowds. 2–3h including the mausoleum.",
        "Optional: Agra Fort (Rs 650 pp, 90 min) — the view back to the Taj from Shah Jahan's balcony."]),
     ("Afternoon", [
        "Car back to Delhi (~3.5h). Check into an Aerocity hotel."]),
     ("Evening", [
        "Optional finale: Old Delhi — Karim's near Jama Masjid (Mughlai since 1913) and Paranthe Wali Gali (stuffed parathas since 1875).",
        "Backup: room service and an early night."])]))

story.append(day(15, "Friday 2 April", "Home for the weekend", "Low", "—",
    [("Morning", [
        "Fly Delhi → London (booked). At the airport 3h before departure.",
        "The whole weekend to reset before Monday."])]))

story.append(PageBreak())

# ---------------- RESERVATIONS TRACKER ----------------
story.append(P("3 · Reservations tracker", H1))
story.append(P(
    "Items that need action <b>before</b> the trip, sorted by deadline. Work down from the top. "
    "Anything still unbooked at trip start gets skipped or replaced with the listed backup.", BODY))

tracker_rows = [
    ["#", "What", "Book by", "Where / how", "Notes"],
    ["1", "DONE — Ranthambore safari permits, Thursday 25 Mar", "Booked", "Official Rajasthan forest portal",
     "Check now: both drives (dawn + afternoon) included; zones within 1–6; names and passport numbers exactly match passports (checked at the gate). No zone closures on Thursdays."],
    ["2", "DONE — Flights LHR–DEL (overnight, lands 13:15 Sat 20 Mar) and DEL–LHR (2 Apr). STILL TO BOOK: Udaipur–Delhi one-way x2, 31 Mar",
     "Domestic leg: now", "IndiGo or Air India",
     "Pick a late-morning departure so the optional dawn hike still fits. Avoid IndiGo's Lite fare: no checked bag."],
    ["3", "Travel insurance for both", "Now (if not bought with flights)", "Any UK provider covering India + safari activities",
     "Should already be in place now that flights are booked."],
    ["4", "Trains x2 people:\n(a) Sun 21 Mar — 12015 Ajmer Shatabdi, New Delhi (NDLS) 06:10 → Jaipur ~10:40, Chair Car (CC), veg\n(b) Wed 24 Mar — 12466 Ranthambore Express, Jaipur ~10:00 → Sawai Madhopur Jn (SWM) ~12:20, AC 3-tier (3A) or 2A",
     "Now via Foreign Tourist booking (365 days ahead). Otherwise the general window opens 08:00 IST (02:30 UK): 20 Jan 2027 for (a), 23 Jan 2027 for (b)",
     "irctc.co.in — log in as an international user, then Services → Foreign Tourist Ticket Booking; pay by UK card",
     "Confirm times and running days when booking. Passport details exactly as on passports. Backup for (a): 20964 from Old Delhi (DLI) 06:20, 2A."],
    ["5", "Jaipur haveli, 3 nights 21–24 Mar (Holi week)", "Now", "Booking.com / direct with haveli",
     "Festival week fills early. Ask: do you host Holika Dahan and Holi celebrations? Can we check in early (~11:00) on the 21st?"],
    ["6", "All other hotels: Delhi near Connaught Place (20 Mar), Ranthambore lodge 24–27, Kumbhalgarh 27–29, Udaipur 29–31 Mar (lake-view splurge), Agra east gate (31 Mar), Delhi Aerocity (1 Apr)",
     "By 31 Dec 2026", "Booking.com / direct",
     "Delhi: 10 min from New Delhi station for the 06:10 train. Ranthambore lodge: full board; pickup from SWM station; ask them to arrange the Chambal boat and confirm safari pickups. Kumbhalgarh lodge: ask them to arrange the trek guide and permits."],
    ["7", "Vaccination appointment: Hep A, typhoid, tetanus booster; discuss rabies pre-exposure course (3 doses over 21–28 days)",
     "Clinic visit by 22 Jan 2027", "GP or travel clinic (some free on NHS)",
     "Malaria: Rajasthan's tourist circuit is low-risk — bite avoidance, usually no tablets. Confirm at the clinic."],
    ["8", "Car and driver legs: Sawai Madhopur–Bundi–Kumbhalgarh (27 Mar), Ranakpur–Udaipur (29 Mar), Delhi–Agra–Delhi (31 Mar–1 Apr)",
     "By 15 Feb 2027", "Reputable Rajasthan operator or via your lodges",
     "Quotes in writing including tolls and driver allowance. The airport–hotel transfer on 20 Mar needs no booking: prepaid taxi or Uber."],
    ["9", "Indian e-Tourist visa x2 (30-day, ~US$25 each)", "Apply 19–26 Feb 2027", "Only indianvisaonline.gov.in/evisa — copycat sites overcharge",
     "Issued in ~72h. Valid from the date of issue, so don't apply months early. Print two copies each."],
    ["10", "Holika Dahan ceremony passes, Jaipur (21 Mar)", "Check w/c 15 Mar 2027", "Via your haveli / City Palace office",
     "The Govind Dev Ji temple ceremony is open access; palace events may need passes."],
    ["11", "Air Suvidha self-declaration x2", "18–19 Mar 2027 (within 24h of departure)", "Air Suvidha portal (link via airline)",
     "Screenshot the confirmations."],
    ["12", "Chambal boat safari, Palighat (26 Mar)", "24 Mar, on arrival at the lodge", "Via Ranthambore lodge",
     "Far cheaper locally than the ~$45 pp online tours."],
    ["13", "Kumbhalgarh trek guide + forest permits (29 Mar)", "27 Mar, on arrival at the lodge", "Via lodge",
     "Permits need about a day's notice. Confirm bags go by car to Ranakpur."],
    ["14", "Ambrai dinner, Udaipur (30 Mar)", "By 27 Mar", "Phone via lodge or guesthouse",
     "Ask for a waterside table at sunset. Backup: Upre by 1559 AD."],
    ["15", "Taj Mahal tickets x2 (1 Apr, sunrise)", "31 Mar 2027", "Official ASI site / tajmahal.gov.in",
     "Rs ~1,300 pp + Rs 200 mausoleum; online discount; closed Fridays (you go Thursday). Bring passports."],
]
tt = Table(wrap_rows(tracker_rows, CELL, CELL_HDR),
           colWidths=[8*mm, 46*mm, 30*mm, 40*mm, 46*mm], repeatRows=1)
tt.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), SLATE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
    ("GRID", (0, 0), (-1, -1), 0.4, GRID),
    ("TOPPADDING", (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
]))
story.append(tt)
story.append(PageBreak())

# ---------------- BUDGET ----------------
story.append(P("4 · Budget summary (two people, everything in)", H1))
budget_rows = [
    ["Item", "Estimate (GBP)"],
    ["Flights London–Delhi return x2 (booked — replace with actual)", "1,000 - 1,200"],
    ["Udaipur–Delhi one-way x2", "80 - 110"],
    ["Trains (2 journeys x2), taxis, rickshaws, airport transfers", "120 - 160"],
    ["Car and driver days (27, 29, 31 Mar; 1 Apr)", "180 - 240"],
    ["13 nights' hotels (incl. Udaipur lake-view splurge; Ranthambore full board)", "470 - 570"],
    ["Safaris: 2 Ranthambore drives x2 + Chambal boat", "190 - 230"],
    ["Kumbhalgarh trek guide + permits", "25 - 40"],
    ["Food (eating well, locally, a few big dinners)", "300 - 400"],
    ["Monument entries (Taj, Amber, both City Palaces, forts, gardens)", "110 - 140"],
    ["Visas, insurance, eSIMs, tips, laundry, Holi kit, misc", "200 - 260"],
    ["Subtotal", "2,675 - 3,350"],
    ["Buffer to the £3,500 ceiling", "150 - 825"],
]
bw = wrap_rows(budget_rows, CELL_N, CELL_NH)
bw[-2] = [P(c, CELL_B) for c in budget_rows[-2]]
bw[-1] = [P(c, CELL_B) for c in budget_rows[-1]]
bt = Table(bw, colWidths=[120*mm, 50*mm])
bt.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), SLATE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -3), [colors.white, LIGHT]),
    ("BACKGROUND", (0, -2), (-1, -1), colors.HexColor("#FFE9DF")),
    ("GRID", (0, 0), (-1, -1), 0.4, GRID),
    ("TOPPADDING", (0, 0), (-1, -1), 3.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
]))
story.append(bt)
story.append(Spacer(1, 6))
story.append(P("Swap in your actual flight cost now that it's booked — it's the biggest line. At the top of every "
               "range the buffer is only ~£150, so the levers are a third safari drive (skip) and the Udaipur "
               "splurge room (downgrade). Lodging assumes guesthouse-tier havelis (£25–45/night) except Udaipur "
               "(£60–70) and the safari lodge (£55–75 full board). Rupee prices converted at ~Rs 110/GBP.", SMALL))
story.append(PageBreak())

# ---------------- PACKING ----------------
story.append(P("5 · Packing list", H1))
story.append(P("Tailored for hot, dry days (32–36°C), cool 06:00 starts for hikes and safaris, Holi, temples, and "
               "15 days with same-day laundry available everywhere (~£2/kg). Bag: a 40–45L front-opening travel "
               "backpack each plus a 15–20L daypack; keep checked bags under 15kg for the IndiGo flight.", BODY))
checklist("Travel-day outfit", [
    "Comfortable layers for the flight (the plane is cold; Delhi at lunchtime is ~33°C)",
    "The trainers you'll live in, worn not packed"])
checklist("Daily wear (laundry every 3–4 days: ~5 sets each)", [
    "Light, loose cotton or linen trousers x2–3 and knee-length shorts (fine in cities, not temples)",
    "Breathable tops x5, including at least 2 light long-sleeve shirts (sun, evening mosquitoes, temples)",
    "One smarter outfit each for the Ambrai dinner",
    "Underwear and socks x6–7; sleepwear; light jumper or shell for 06:00 open-jeep safaris"])
checklist("Activity kit", [
    "Holi kit: one throwaway white outfit each; coconut hair oil; 2 waterproof phone pouches; old sandals",
    "Hiking: broken-in trail shoes or grippy trainers; small daypack; 2L water capacity each",
    "Running kit if you're bringing it (dawn only)",
    "Temple wear: scarf or sarong to cover shoulders and knees; easy slip-on shoes",
    "Swimwear (lodge and Udaipur pools)",
    "Wide-brim hat and sunglasses each"])
checklist("Tech and documents", [
    "Passports (6+ months validity beyond 2 Apr 2027) + paper copies kept separately + cloud copies",
    "e-visa printouts x2 each; insurance policy and emergency line on paper",
    "Fee-free cards on 2 networks + one backup card kept separately",
    "Phones, chargers, power bank; adapters x2 (India uses types C, D and M)",
    "eSIM installed before departure",
    "Binoculars (safari and birds) and a camera with zoom if you have one"])
checklist("Health kit", [
    "Prescription meds + 2 days spare, in hand luggage",
    "Stomach kit: anti-diarrhoeal, oral rehydration salts x6+, antacid",
    "Paracetamol or ibuprofen, antihistamine, plasters and blister care, hand sanitiser x2",
    "DEET 50% insect repellent; SPF 50+ sunscreen; SPF lip balm",
    "Electrolyte tablets (late-March heat and hikes)",
    "Filter bottle, or buy sealed bottles — never tap water"])
checklist("Smalls", [
    "Daypack and zipped crossbody; packing cubes; laundry bag",
    "Earplugs and eye masks",
    "Tissue packs and wet wipes",
    "Head torch (dawn trail starts, power cuts)"])
story.append(PageBreak())

# ---------------- PREP ----------------
story.append(P("6 · Prep checklist — counted down", H1))
checklist("Done", [
    "Flights booked: overnight out Friday 19 March (lands 13:15 Saturday), back Friday 2 April",
    "Ranthambore safari permits booked for Thursday 25 March"])
checklist("December 2026", [
    "Check both passports: 6+ months validity beyond 2 Apr 2027; 2+ blank pages",
    "Confirm travel insurance is in place",
    "Confirm leave: 22–25 Mar + 30 Mar–2 Apr 2027 (Good Friday 26 Mar and Easter Monday 29 Mar are bank holidays)",
    "Book the Udaipur–Delhi flight (31 Mar) and the Jaipur Holi-week haveli",
    "IRCTC international-user registration; book both trains via Services → Foreign Tourist Ticket Booking",
    "Book the remaining hotels, including Delhi near Connaught Place (by 31 Dec)",
    "Apply for a fee-free travel card if you don't have one"])
checklist("January – February 2027", [
    "If Foreign Tourist booking failed: book trains when the general window opens — 20 Jan (Delhi–Jaipur) and 23 Jan (Jaipur–Sawai Madhopur), 08:00 IST / 02:30 UK",
    "Travel clinic by 22 Jan: Hep A, typhoid, tetanus booster; discuss rabies pre-exposure; confirm malaria advice",
    "Book car and driver legs by 15 Feb",
    "Apply for e-Tourist visas 19–26 Feb at indianvisaonline.gov.in/evisa only; print approvals"])
checklist("Before Rome (w/c 8 Mar)", [
    "eSIMs; offline Google Maps for Delhi, Jaipur, Ranthambore, Kumbhalgarh, Udaipur and Agra",
    "Cloud and paper copies of passports, visas, insurance and bookings; share the itinerary with someone at home",
    "Buy the Holi whites and hair oil"])
checklist("18–19 March", [
    "Air Suvidha self-declaration forms (within 24h of departure)",
    "Web check-in; screenshot everything; passports, cards and meds in hand luggage"])
story.append(PageBreak())

# ---------------- EMERGENCY ----------------
story.append(P("7 · Emergency contacts — print this page", H1))
em_rows = [
    ["All-India emergency (police, ambulance, fire)", "112"],
    ["National tourist helpline (24h, multilingual)", "1363 (or 1800-11-1363)"],
    ["British High Commission, New Delhi", "+91 11 2419 2100 (24h consular emergency line)\nShantipath, Chanakyapuri, New Delhi 110021"],
    ["FCDO travel advice", "gov.uk/foreign-travel-advice/india"],
    ["Travel insurance 24h line + policy no.", "________________________________"],
    ["Card cancellation lines (both cards)", "________________________________"],
    ["Home contact who has the itinerary", "________________________________"],
    ["Hotels (fill in on booking)", "Delhi: ______________  Jaipur: ______________\nRanthambore: ______________  Kumbhalgarh: ______________\nUdaipur: ______________  Agra: ______________"],
    ["Driver(s)", "________________________________"],
]
et = Table([[P(a, CELL_B), P(b.replace("\n", "<br/>"), CELL_N)] for a, b in em_rows],
           colWidths=[70*mm, 100*mm])
et.setStyle(TableStyle([
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, LIGHT]),
    ("BOX", (0, 0), (-1, -1), 1, SLATE),
    ("INNERGRID", (0, 0), (-1, -1), 0.4, GRID),
    ("TOPPADDING", (0, 0), (-1, -1), 5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
]))
story.append(et)
story.append(Spacer(1, 8))
story.append(P("Health notes: drink only filtered or sealed water; choose busy, high-turnover street-food stalls; "
               "keep clear of stray dog packs (rabies is endemic — any bite or scratch means washing for 15 minutes "
               "with soap and getting post-exposure treatment the same day; call the insurance line on the way).", SMALL))

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=16*mm, rightMargin=16*mm,
                        topMargin=16*mm, bottomMargin=16*mm, title="India - March 2027")
doc.build(story)
print("OK", OUT)
