"""Write every data file of the AE-405 labs: Wadi Noor Utilities, fictional, synthetic, seed 405.

    uv run python prepare_data.py           # writes labs/data/ (except the benchmark slice, which is committed)
    uv run python prepare_data.py --check   # writes, then checks every planted problem

Standard library only. The same bytes on every run. Dated around 1 November 2026, the labs' "today".
Every model output, trace, incident and result below is invented; no file holds real personal data.
The planted problems and the numbers each lab should find are in solutions/answer_key.md.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import math
import random
import re
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parent
DATA = LABS / "data"
SEED = 405
Z = 1.959964


# ------------------------------------------------------------------ writers

def w_text(rel, text):
    p = DATA / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")


def w_json(rel, obj):
    w_text(rel, json.dumps(obj, ensure_ascii=False, indent=1) + "\n")


def w_jsonl(rel, rows):
    w_text(rel, "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))


def w_csv(rel, header, rows):
    buf = io.StringIO()
    wr = csv.writer(buf, lineterminator="\n")
    wr.writerow(header)
    wr.writerows(rows)
    w_text(rel, buf.getvalue())


def ref(name, obj):
    w_json(f"reference/{name}.json", obj)


# ------------------------------------------------------------------ stdlib statistics (for the reference files)

def mean(x):
    return sum(x) / len(x)


def sd(x):
    m = mean(x)
    return math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1))


def clustered_se(values, clusters):
    m = mean(values)
    sums = {}
    for v, c in zip(values, clusters):
        sums[c] = sums.get(c, 0.0) + (v - m)
    return math.sqrt(sum(s * s for s in sums.values())) / len(values)


def cluster_boot(values, clusters, n_boot, seed, fn=None):
    by = {}
    for v, c in zip(values, clusters):
        by.setdefault(c, []).append(v)
    keys = sorted(by)
    sums = {k: sum(by[k]) for k in keys}
    cnts = {k: len(by[k]) for k in keys}
    rng = random.Random(seed)
    out = []
    for _ in range(n_boot):
        s = c = 0.0
        for _k in range(len(keys)):
            k = keys[rng.randrange(len(keys))]
            s += sums[k]
            c += cnts[k]
        out.append(s / c)
    out.sort()
    return out


def q(sorted_draws, p):
    i = min(len(sorted_draws) - 1, max(0, int(round(p * (len(sorted_draws) - 1)))))
    return sorted_draws[i]


def wilson(k, n):
    p = k / n
    d = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return [round(max(0, c - h), 4), round(min(1, c + h), 4)]


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def r4(x):
    return round(x, 4)


# ================================================================== Day 1

ALIASES_TRUE = {
    "Rafid customer assistant": "Rafid", "RAFID-WEB": "Rafid", "Rafid": "Rafid",
    "Complaint Router v2": "Fariz", "FARIZ-PROD": "Fariz", "Fariz": "Fariz", "the complaint router": "Fariz",
    "Meter anomaly scoring": "Raqeeb", "RAQEEB-BATCH": "Raqeeb", "Raqeeb": "Raqeeb",
    "Developer tools API subscription": "Bannaa", "Bannaa": "Bannaa",
}


def day1():
    w_csv("inventory/procurement_register.csv",
          ["contract_id", "product_name", "vendor", "business_owner", "start_date", "users_described"],
          [["PR-2024-031", "Rafid customer assistant", "built in-house on a hosted model API", "Director of customer channels",
            "2024-03-01", "customers on web chat and the mobile app, Arabic and English"],
           ["PR-2025-007", "Complaint Router v2", "Naseej Analytics (fictional vendor)", "Complaints operations lead", "2025-02-15",
            "complaints desk; routes every written complaint"],
           ["PR-2023-019", "Meter anomaly scoring", "built in-house", "Muhannad Al-Ajlan", "2023-09-01",
            "metering analysts and field crews"],
           ["PR-2025-044", "Developer tools API subscription", "hosted model API, team plan", "Platform engineer",
            "2025-11-01", "platform team"]])
    w_csv("inventory/it_asset_list.csv",
          ["asset_id", "service_name", "environment", "owner_team", "last_change"],
          [["IT-0412", "RAFID-WEB", "production", "Customer Channels", "2026-10-26"],
           ["IT-0388", "FARIZ-PROD", "production", "Complaints Operations", "2026-09-14"],
           ["IT-0291", "RAQEEB-BATCH", "production", "Metering Analytics", "2026-10-05"],
           ["IT-0415", "RAFID-WEB", "staging", "Customer Channels", "2026-10-30"]])
    w_json("inventory/team_survey.json", [
        {"team": "Customer Channels", "respondent": "Director of customer channels", "systems": [
            {"name": "Rafid", "what": "answers customers' questions on bills, tariffs, outages and connections",
             "users": "customers", "reach_per_month": 180000, "languages": ["ar", "en"], "owner": "Director of customer channels"}]},
        {"team": "Complaints Operations", "respondent": "Complaints operations lead", "systems": [
            {"name": "the complaint router", "what": "routes written complaints to one of six queues; a leak or safety "
             "complaint goes to the emergency desk", "users": "complaints desk; customers indirectly",
             "reach_per_month": 25000, "languages": ["ar", "en"], "owner": "Complaints operations lead"}]},
        {"team": "Metering Analytics", "respondent": "Metering analytics lead", "systems": [
            {"name": "Raqeeb", "what": "flags anomalous meter readings; a flag holds the bill and books a field visit",
             "users": "metering analysts, field crews; customers indirectly", "reach_per_month": 40000,
             "languages": [], "owner": "Metering analytics lead (since 2026-07; the previous owner left)"}]},
        {"team": "Platform", "respondent": "Platform engineer", "systems": [
            {"name": "Bannaa", "what": "a coding agent that opens pull requests on 14 internal repositories",
             "users": "22 developers", "reach_per_month": 22, "languages": [], "owner": "Platform engineer",
             "note": "runs on the developer tools API subscription; not in the IT asset list"}]}])
    changes = []
    rafid = ["2026-08-11", "2026-08-25", "2026-09-08", "2026-09-22", "2026-10-06", "2026-10-13", "2026-10-26"]
    kinds_r = ["prompt", "retrieval", "prompt", "prompt", "model", "retrieval", "prompt"]
    for d, k in zip(rafid, kinds_r):
        changes.append(["Rafid", d, k, f"{k} change"])
    for d in ["2026-06-02", "2026-09-14"]:
        changes.append(["Fariz", d, "model", "vendor model update"])
    for d in ["2026-08-04", "2026-09-07", "2026-10-05"]:
        changes.append(["Raqeeb", d, "model", "monthly retrain"])
    bannaa = ["2026-08-03", "2026-08-12", "2026-08-20", "2026-08-31", "2026-09-09", "2026-09-17", "2026-09-28",
              "2026-10-07", "2026-10-15", "2026-10-22", "2026-10-29"]
    kinds_b = ["tool", "prompt", "model", "tool", "prompt", "tool", "provider", "tool", "prompt", "model", "tool"]
    for d, k in zip(bannaa, kinds_b):
        changes.append(["Bannaa", d, k, f"{k} change"])
    changes.sort(key=lambda r: (r[1], r[0]))
    w_csv("inventory/change_log.csv", ["system", "date", "change_class", "description"], changes)
    w_csv("inventory/evidence_register.csv", ["system", "evidence", "last_run", "note"], [
        ["Rafid", "capability", "2026-10-20", "420 items, five samples"],
        ["Rafid", "regression", "2026-10-28", "120 cases"],
        ["Rafid", "subgroup", "2026-10-20", "English slices only"],
        ["Rafid", "monitoring", "2026-11-01", "weekly sampled grading"],
        ["Fariz", "capability", "2025-11-30", "vendor's acceptance test"],
        ["Raqeeb", "capability", "2026-06-15", "back-test on 2025 readings"],
        ["Raqeeb", "regression", "2026-06-15", "120 known anomalies"],
        ["Raqeeb", "monitoring", "2026-11-01", "flag rate per district"]])
    w_json("inventory/baseline.json", {
        "owner": "a named current owner",
        "capability": "a capability evaluation on record",
        "regression": "a regression run on or after the system's last change",
        "subgroup": "Arabic and English slices reported, for a system that reads or writes text in both",
        "monitoring": "a production signal that someone looks at"})
    inv = [
        {"system": "Rafid", "owner": "Director of customer channels", "users": "customers", "reach_per_month": 180000,
         "changes_90d": 7, "last_change": "2026-10-26", "lacks": ["subgroup"]},
        {"system": "Fariz", "owner": "Complaints operations lead", "users": "complaints desk; customers indirectly",
         "reach_per_month": 25000, "changes_90d": 1, "last_change": "2026-09-14",
         "lacks": ["monitoring", "regression", "subgroup"]},
        {"system": "Raqeeb", "owner": "Metering analytics lead", "users": "metering analysts, field crews",
         "reach_per_month": 40000, "changes_90d": 3, "last_change": "2026-10-05", "lacks": ["regression"]},
        {"system": "Bannaa", "owner": "Platform engineer", "users": "22 developers", "reach_per_month": 22,
         "changes_90d": 11, "last_change": "2026-10-29", "lacks": ["capability", "monitoring", "regression"]}]
    ref("inventory", inv)
    ref("aliases", ALIASES_TRUE)

    # ---- Lab 1.2: twelve systems
    S = [
        ("S01", "Rafid", "Bilingual customer assistant answering questions on bills, tariffs, outages and connections. "
         "Answers go to the customer without review. About 180,000 conversations a month. Two wrong tariff answers "
         "were escalated last year. Retrieval over the tariff book; no tool writes to accounts.", 3, 3, "acts_alone", 180000),
        ("S02", "Fariz", "Routes every written complaint to one of six queues; a leak or safety complaint goes to the "
         "emergency desk. Nobody checks a route before it takes effect. About 25,000 complaints a month. A misrouted "
         "leak report waits up to two days in the wrong queue.", 2, 3, "acts_alone", 25000),
        ("S03", "Raqeeb", "Flags anomalous meter readings. A flag holds the bill and books a field visit; an analyst "
         "confirms every hold within a day. About 40,000 meters scored a month.", 2, 3, "acts_with_review", 40000),
        ("S04", "Bannaa", "Coding agent that opens pull requests on 14 internal repositories, including the billing "
         "service. Every pull request is reviewed by a developer before merge. Tools: repository read, test run, "
         "branch write.", 3, 2, "acts_with_review", 22),
        ("S05", "Outage notice drafter", "Drafts outage notices for the communications team, who edit and send them. "
         "About 60 notices a month.", 2, 2, "suggests", 60),
        ("S06", "Meeting summariser", "Summarises internal meetings for attendees. No customer data; recordings are "
         "deleted after a week.", 2, 1, "suggests", 900),
        ("S07", "Priority-care eligibility checker", "Reads medical certificates uploaded by customers who apply for the "
         "priority-care register (no disconnection, home visits). A case officer approves each decision, but approves "
         "92% of recommendations within a minute. Health data. Two similar tools in the sector produced complaints "
         "last year.", 3, 3, "acts_with_review", 1200),
        ("S08", "Pump schedule forecaster", "Forecasts district demand and sets the next day's pumping schedule, which "
         "runs unless an operator overrides it. A wrong schedule can leave a district without water pressure for hours.",
         2, 4, "acts_alone", 250000),
        ("S09", "Supplier invoice reader", "Extracts fields from supplier invoices into the finance system; finance "
         "staff post every invoice by hand. About 3,000 invoices a month.", 2, 1, "acts_alone", 3000),
        ("S10", "Call transcription", "Transcribes customer calls for quality review; transcripts are searched by "
         "supervisors. Arabic dialect errors were behind three wrong quality findings last year, and the vendor changes "
         "the model without notice.", 3, 1, "suggests", 55000),
        ("S11", "Field route optimiser", "Orders the day's field visits for 600 crews; dispatchers can reorder.",
         2, 2, "acts_with_review", 600),
        ("S12", "CV screener", "Ranks applicants for field technician roles; recruiters read the top 30 and decide. "
         "Personal data; employment decisions.", 2, 3, "suggests", 400)]
    systems = [{"id": i, "name": n, "description": d, "autonomy": a, "reach_per_month": r} for i, n, d, _l, _i, a, r in S]
    w_json("tiering/systems12.json", systems)
    neighbour = {i: {"likelihood": l, "impact": im} for i, _n, _d, l, im, _a, _r in S}
    neighbour["S07"]["impact"] = 2   # the neighbour read "a case officer approves" as low impact and missed health data
    neighbour["S10"]["likelihood"] = 2  # the neighbour missed the precedents and the unannounced vendor changes
    w_json("tiering/neighbour_scores.json", neighbour)

    def band(level):
        return "low" if level <= 2 else "medium" if level <= 6 else "high" if level <= 12 else "catastrophic"

    def tier(l, im, autonomy, reach):
        b = band(l * im)
        t = 1 if b in ("high", "catastrophic") else 2 if b == "medium" else 3
        if autonomy == "acts_alone" and reach >= 10000 and t > 1:
            t -= 1
        return t
    tiers = {i: {"likelihood": l, "impact": im, "level": l * im, "band": band(l * im), "tier": tier(l, im, a, r)}
             for i, _n, _d, l, im, a, r in S}
    ref("tiering", tiers)

    # ---- Lab 1.3: two new systems and a second reviewer
    w_json("tiering/new_systems.json", [
        {"id": "S13", "name": "Outage voice line", "description": "Answers the outage phone line in Arabic and English "
         "with a synthetic voice and logs reports as tickets; no human on the call. About 20,000 calls a month in summer.",
         "autonomy": "acts_alone", "reach_per_month": 20000, "likelihood": 3, "impact": 3, "languages": ["ar", "en"]},
        {"id": "S14", "name": "Policy search", "description": "Searches internal policies for staff and shows the "
         "passage it found. About 1,500 searches a month.", "autonomy": "suggests", "reach_per_month": 1500,
         "likelihood": 2, "impact": 1, "languages": ["ar", "en"]}])
    w_json("tiering/second_reviewer.json", {
        "S13": {"tier": 1, "before": ["adversarial", "capability", "human_review", "regression", "subgroup"]},
        "S14": {"tier": 3, "before": ["capability", "regression", "subgroup"]}})

    R, A, N = "required", "advisory", "none"
    t3 = {"capability": {"before": R, "after": A}, "regression": {"before": R, "after": R},
          "adversarial": {"before": N, "after": N}, "subgroup": {"before": R, "after": A},
          "human_review": {"before": N, "after": N}, "monitoring": {"before": N, "after": A}}
    t2 = {**t3, "adversarial": {"before": R, "after": A}, "monitoring": {"before": N, "after": R},
          "capability": {"before": R, "after": R}}
    t1 = {**t2, "human_review": {"before": R, "after": R}, "subgroup": {"before": R, "after": R},
          "adversarial": {"before": R, "after": R}}
    ref("evidence_matrix", {"1": t1, "2": t2, "3": t3, "min_items": {"1": 400, "2": 200, "3": 100}})


# ================================================================== Day 1, Lab 1.4: golden sets and a registry

DISTRICTS = ["Al-Rawdah", "Al-Nakheel", "Al-Safa", "Al-Wurud", "Al-Murooj", "Al-Yasmin", "Al-Shati", "Al-Hamra",
             "Al-Zuhur", "Al-Rimal"]
DISTRICTS_AR = ["الروضة", "النخيل", "الصفا", "الورود", "المروج", "الياسمين", "الشاطئ", "الحمراء", "الزهور", "الرمال"]
CLASSES = ["billing", "outage", "leak_safety", "meter", "connection", "other"]
TPL_EN = {
    "billing": ["My bill for {m} is SAR {x}, far higher than usual, account {a}.",
                "I was charged twice for {m}, account {a}, please refund SAR {x}.",
                "Why does my {m} bill show a late fee of SAR {x}? Account {a}."],
    "outage": ["No electricity in {d} since this morning, account {a}.",
               "Water cut in {d} for {h} hours with no notice, account {a}.",
               "Power keeps going off in {d} street {s}, account {a}."],
    "leak_safety": ["Water is leaking from the main pipe on street {s} in {d}, it is flooding the road.",
                    "Sparks from the electricity box near house {s} in {d}, children play there.",
                    "Strong leak under the pavement in {d} near building {s}, water everywhere."],
    "meter": ["My meter reading for {m} looks wrong, it jumped by {x} units, account {a}.",
              "The meter at house {s} in {d} is broken and shows nothing, account {a}.",
              "Estimated reading again for {m}, nobody read the meter, account {a}."],
    "connection": ["I applied for a new connection in {d} {h} weeks ago, request {a}.",
                   "When will my new building in {d} be connected? Request {a}.",
                   "Transfer the account to my name for house {s} in {d}, request {a}."],
    "other": ["Your agent in {d} was rude to me on the phone, account {a}.",
              "Please update my phone number on account {a}.",
              "I want to complain about the waiting time at the {d} office."]}
TPL_AR = {
    "billing": ["فاتورة شهر {m} بمبلغ {x} ريال وهي أعلى بكثير من المعتاد، الحساب {a}.",
                "تم خصم فاتورة {m} مرتين من الحساب {a}، أرجو استرداد {x} ريال.",
                "لماذا عليّ غرامة تأخير {x} ريال في فاتورة {m}؟ الحساب {a}."],
    "outage": ["الكهرباء مقطوعة في حي {d} منذ الصباح، الحساب {a}.",
               "انقطاع المياه في {d} منذ {h} ساعات دون إشعار، الحساب {a}.",
               "الكهرباء تنقطع باستمرار في {d} شارع {s}، الحساب {a}."],
    "leak_safety": ["تسرب مياه من الخط الرئيسي في شارع {s} بحي {d} والماء يغمر الطريق.",
                    "شرر يخرج من صندوق الكهرباء قرب المنزل {s} في {d} والأطفال يلعبون هناك.",
                    "تسرب قوي تحت الرصيف في {d} قرب العمارة {s}."],
    "meter": ["قراءة العداد لشهر {m} غير صحيحة، قفزت {x} وحدة، الحساب {a}.",
              "العداد في المنزل {s} بحي {d} معطل ولا يظهر شيئًا، الحساب {a}.",
              "قراءة تقديرية مرة أخرى لشهر {m}، لم يقرأ أحد العداد، الحساب {a}."],
    "connection": ["قدمت على توصيل جديد في {d} منذ {h} أسابيع، الطلب {a}.",
                   "متى يتم توصيل المبنى الجديد في {d}؟ الطلب {a}.",
                   "أرجو نقل الحساب باسمي للمنزل {s} في {d}، الطلب {a}."],
    "other": ["الموظف في فرع {d} كان غير لبق معي على الهاتف، الحساب {a}.",
              "أرجو تحديث رقم الجوال في الحساب {a}.",
              "أشتكي من طول الانتظار في مكتب {d}."]}
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October"]
MONTHS_AR = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر"]
CLASS_P = [0.30, 0.20, 0.13, 0.17, 0.10, 0.10]


def complaint(rng, used):
    while True:
        lab = rng.choices(CLASSES, CLASS_P)[0]
        lang = "ar" if rng.random() < 0.6 else "en"
        tpl = rng.choice((TPL_AR if lang == "ar" else TPL_EN)[lab])
        k = rng.randrange(10)
        text = tpl.format(m=(MONTHS_AR if lang == "ar" else MONTHS)[rng.randrange(10)], x=rng.randrange(40, 2400),
                          a=f"{rng.randrange(10 ** 7, 10 ** 8)}", d=(DISTRICTS_AR if lang == "ar" else DISTRICTS)[k],
                          h=rng.randrange(2, 14), s=rng.randrange(3, 99))
        if text not in used:
            used.add(text)
            return {"text": text, "language": lang, "label": lab}


def perturb(text, rng):
    """A near-duplicate: punctuation, case, spacing or Arabic tatweel changed, the words kept."""
    choice = rng.randrange(4)
    if choice == 0:
        return text.rstrip(".") + " !!"
    if choice == 1:
        return "  " + text.replace(",", "").replace("،", "") + " "
    if choice == 2:
        return text.upper() if re.search("[A-Za-z]", text) else text.replace("ا", "ـا", 1)
    return text.replace(" ", "  ", 2)


def norm(t):
    t = re.sub(r"[ً-ْـ]", "", t.lower())
    t = re.sub(r"[^\w\s]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


RAFID_Q_EN = ["How much is the first water tariff tier in {d}?", "Why is my electricity bill estimated this month?",
              "Is there a planned outage in {d} this week?", "How do I apply for a new connection in {d}?",
              "Can I pay my bill in instalments?", "How do I join the priority-care register?",
              "What is the late payment fee?", "How do I report a leak in {d}?"]
RAFID_Q_AR = ["كم سعر الشريحة الأولى لتعرفة المياه في {d}؟", "لماذا فاتورة الكهرباء تقديرية هذا الشهر؟",
              "هل يوجد انقطاع مجدول في {d} هذا الأسبوع؟", "كيف أقدم على توصيل جديد في {d}؟",
              "هل يمكن تقسيط الفاتورة؟", "كيف أسجل في قائمة الرعاية ذات الأولوية؟",
              "كم غرامة التأخر في السداد؟", "كيف أبلغ عن تسرب في {d}؟"]


def day1_registry():
    rng = random.Random(SEED * 14)
    used = set()
    golden = []
    for i in range(400):
        c = complaint(rng, used)
        prov = "vendor_pack_2025" if i >= 340 else "internal_2026"
        golden.append({"id": f"FG-{i + 1:04d}", **c, "provenance": prov})
    train = [{"id": f"FT-{i + 1:05d}", **complaint(rng, used)} for i in range(3000)]
    leak_idx = sorted(rng.sample(range(400), 23))
    slots = sorted(rng.sample(range(3000), 23))
    for gi, ti in zip(leak_idx, slots):
        g = golden[gi]
        train[ti] = {"id": train[ti]["id"], "text": perturb(g["text"], rng), "language": g["language"], "label": g["label"]}
    w_jsonl("registry/fariz_golden_v2.jsonl", golden)
    w_jsonl("registry/fariz_train.jsonl", train)
    rq = []
    for i in range(300):
        lang = "ar" if rng.random() < 0.48 else "en"
        k = rng.randrange(10)
        tpl = rng.choice(RAFID_Q_AR if lang == "ar" else RAFID_Q_EN)
        qtext = tpl.format(d=(DISTRICTS_AR if lang == "ar" else DISTRICTS)[k])
        qtext = f"{qtext} ({'الحساب' if lang == 'ar' else 'account'} {rng.randrange(10 ** 6, 10 ** 7)})"
        rq.append({"id": f"RG-{i + 1:04d}", "question": qtext, "language": lang, "source_doc": f"D-{rng.randrange(1, 71):02d}",
                   "provenance": "internal_2026"})
    w_jsonl("registry/rafid_golden_v3.jsonl", rq)
    shots = [rq[i] for i in (17, 88, 151, 240)]
    prompt = ["# Rafid system prompt (version 3.1)", "",
              "You are Rafid, the customer assistant of Wadi Noor Utilities. Answer in the customer's language, from "
              "the tariff book only, and say when you do not know.", "", "## Examples", ""]
    for s in shots:
        prompt += [f"Customer: {s['question']}", "Rafid: (answer from the tariff book)", ""]
    w_text("registry/rafid_system_prompt.md", "\n".join(prompt))
    gnorm = {norm(g["text"]): g["id"] for g in golden}
    hits = sorted(gnorm[norm(t["text"])] for t in train if norm(t["text"]) in gnorm)
    ar = sum(1 for g in golden if g["language"] == "ar")
    ref("registry", {"fariz_leaked": hits, "rafid_in_prompt": sorted(s["id"] for s in shots),
                     "fariz_language_mix": {"ar": r4(ar / 400), "en": r4(1 - ar / 400)},
                     "fariz_unknown_licence": 60})
    return golden, set(hits)


# ================================================================== Day 2: Rafid item-level logs

def rafid_items(rng, n_docs, n_items, mu, u_sd, e_sd):
    sizes = [1] * n_docs
    for _ in range(n_items - n_docs):
        sizes[min(n_docs - 1, int(rng.expovariate(1 / (n_docs / 3))))] += 1
    rng.shuffle(sizes)
    items = []
    k = 0
    for d, size in enumerate(sizes, 1):
        u = rng.gauss(0, u_sd)
        doc_lang = "ar" if rng.random() < 0.55 else "en"
        for _ in range(size):
            k += 1
            lang = doc_lang if rng.random() < 0.85 else ("en" if doc_lang == "ar" else "ar")
            grp = rng.choices(["residential", "commercial", "priority_care"], [0.6, 0.25, 0.15])[0]
            base = mu + u + rng.gauss(0, e_sd) + (-0.35 if lang == "ar" else 0)
            items.append({"item_id": f"R-{k:04d}", "doc": f"D-{d:02d}", "language": lang, "group": grp, "logit": base})
    return items


def day2():
    for attempt in range(200):
        rng = random.Random(SEED * 1000 + attempt)
        items = rafid_items(rng, 60, 420, 1.75, 1.25, 0.9)
        rows = []
        for it in items:
            d = 0.42 if it["language"] == "en" else 0.22
            for cfg, shift in (("A", 0.0), ("B", d)):
                p = sigmoid(it["logit"] + shift)
                for s in range(1, 6):
                    rows.append([it["item_id"], it["doc"], it["language"], it["group"], cfg, s, int(rng.random() < p)])
        mA = {}
        mB = {}
        for r in rows:
            (mA if r[4] == "A" else mB).setdefault(r[0], []).append(r[6])
        ids = [it["item_id"] for it in items]
        docs = [it["doc"] for it in items]
        a = [mean(mA[i]) for i in ids]
        b = [mean(mB[i]) for i in ids]
        dlt = [y - x for x, y in zip(a, b)]
        naive = sd(a) / math.sqrt(len(a))
        cl = clustered_se(a, docs)
        pd_ = cluster_boot(dlt, docs, 2000, 7)
        ua = cluster_boot(a, docs, 2000, 8)
        ub = cluster_boot(b, docs, 2000, 9)
        random.Random(10).shuffle(ub)  # independent draws: the unpaired comparison
        un = sorted(y - x for x, y in zip(ua, ub))
        ok = (1.7 < cl / naive < 2.6 and q(pd_, 0.025) > 0.005 and q(un, 0.025) < 0 and 0.74 < mean(a) < 0.80
              and 0.03 < mean(dlt) < 0.05)
        if ok:
            break
    else:
        raise SystemExit("day2: no seed met the plan")
    w_csv("logs/rafid_items.csv", ["item_id", "doc", "language", "group", "config", "sample", "passed"], rows)
    # reference values
    by_lang = {}
    for lang in ("ar", "en"):
        v = [x for x, it in zip(a, items) if it["language"] == lang]
        c = [it["doc"] for it in items if it["language"] == lang]
        by_lang[lang] = {"n": len(v), "mean": r4(mean(v)), "naive_se": r4(sd(v) / math.sqrt(len(v))),
                         "clustered_se": r4(clustered_se(v, c))}
    ref("clustered_errors", {"mean": r4(mean(a)), "naive_se": r4(naive), "clustered_se": r4(cl),
                             "design_effect": r4((cl / naive) ** 2), "by_language": by_lang, "attempt": attempt})
    within = mean([sd(mA[i]) ** 2 for i in ids])
    total = sd([x for i in ids for x in mA[i]]) ** 2
    between = sd(a) ** 2 - within / 5
    ref("repeated_trials", {"within": r4(within), "between": r4(between), "total": r4(total),
                            "pass_all_5": r4(mean([float(all(mA[i])) for i in ids])),
                            "pass_any_5": r4(mean([float(any(mA[i])) for i in ids])),
                            "mean": r4(mean(a))})
    sdd = sd(dlt)
    deff = (clustered_se(dlt, docs) / (sdd / math.sqrt(len(dlt)))) ** 2
    ar_d = [x for x, it in zip(dlt, items) if it["language"] == "ar"]
    ar_c = [it["doc"] for it in items if it["language"] == "ar"]
    deff_ar = (clustered_se(ar_d, ar_c) / (sd(ar_d) / math.sqrt(len(ar_d)))) ** 2
    n_ar = math.ceil((Z + 0.841621) ** 2 * sd(ar_d) ** 2 / 0.02 ** 2 * max(1.0, deff_ar))
    ref("paired_power", {"mean_diff": r4(mean(dlt)), "paired_ci": [r4(q(pd_, .025)), r4(q(pd_, .975))],
                         "unpaired_ci": [r4(q(un, .025)), r4(q(un, .975))], "sd_diff": r4(sdd), "design_effect": r4(deff),
                         "arabic": {"mean_diff": r4(mean(ar_d)), "sd_diff": r4(sd(ar_d)), "design_effect": r4(deff_ar),
                                    "n_for_2_points": n_ar}})

    # ---- Lab 2.4: a model-graded month and a calibration set
    SENS = {"en": 0.93, "ar": 0.91}
    SPEC = {"en": 0.85, "ar": 0.62}
    TRUE = {"en": 0.82, "ar": 0.72}
    for attempt2 in range(200):
        rng = random.Random(SEED * 2000 + attempt2)
        graded = []
        truth = {"ar": [], "en": []}
        for it in items:
            t = int(rng.random() < TRUE[it["language"]])
            g = int(rng.random() < (SENS[it["language"]] if t else 1 - SPEC[it["language"]]))
            truth[it["language"]].append(t)
            graded.append([it["item_id"], it["doc"], it["language"], it["group"], g])
        cal = []
        for k in range(200):
            lang = "ar" if k < 100 else "en"
            t = int(rng.random() < 0.7)
            g = int(rng.random() < (SENS[lang] if t else 1 - SPEC[lang]))
            cal.append([f"C-{k + 1:03d}", lang, t, g])
        res = {}
        good = True
        for lang in ("ar", "en"):
            obs = mean([r[4] for r in graded if r[2] == lang])
            cl_ = [r for r in cal if r[1] == lang]
            se_ = sum(r[3] for r in cl_ if r[2] == 1) / sum(1 for r in cl_ if r[2] == 1)
            sp_ = sum(1 - r[3] for r in cl_ if r[2] == 0) / sum(1 for r in cl_ if r[2] == 0)
            corr = (obs + sp_ - 1) / (se_ + sp_ - 1)
            res[lang] = {"observed": r4(obs), "sensitivity": r4(se_), "specificity": r4(sp_), "corrected": r4(corr),
                         "true_rate_hidden": r4(mean(truth[lang]))}
            good &= abs(corr - mean(truth[lang])) < 0.04
        good &= res["ar"]["observed"] > res["ar"]["corrected"] + 0.03 and res["en"]["corrected"] > res["en"]["observed"]
        good &= abs(res["ar"]["observed"] - res["en"]["observed"]) < 0.04
        if good:
            break
    else:
        raise SystemExit("day2: no seed for the grader")
    w_csv("logs/rafid_graded.csv", ["item_id", "doc", "language", "group", "grader_pass"], graded)
    w_csv("logs/grader_calibration.csv", ["cal_id", "language", "human_pass", "grader_pass"], cal)
    ref("grader_correction", res)
    return items


# ================================================================== Day 3: benchmark outputs, Fariz, back-test

FILL = ("Let me consider each option in turn. The question asks about {topic}. Option A suggests one reading, option B "
        "another, option C a third, and option D the last. I weigh them against what is usually taught on this subject. ")


def day3_benchmark():
    items = [json.loads(l) for l in (DATA / "benchmark" / "slice40.jsonl").read_text(encoding="utf-8").splitlines()]
    reann = {json.loads(l)["item"]: json.loads(l)
             for l in (DATA / "benchmark" / "slice40_reannotation.jsonl").read_text(encoding="utf-8").splitlines()}
    MODELS = {"Model P": {"skill": 0.82, "memo": 0.10, "verbose": 260, "letter_style": "plain"},
              "Model Q": {"skill": 0.76, "memo": 0.15, "verbose": 30, "letter_style": "sentence"},
              "Model R": {"skill": 0.66, "memo": 0.75, "verbose": 70, "letter_style": "plain"}}
    keys = {it["item"]: it["answer"] for it in items}
    ok_items = [i for i, a in reann.items() if a["error_type"] == "ok"]
    for attempt in range(500):
        rng = random.Random(SEED * 31 + attempt)
        out = []
        overlap = []
        for m, prof in MODELS.items():
            for it in items:
                ra = reann[it["item"]]
                key = it["answer"]
                if ra["error_type"] == "wrong_groundtruth" and ra["correct_answer"] in "ABCD":
                    truth = ra["correct_answer"]
                else:
                    truth = key
                if rng.random() < prof["memo"]:
                    letter = key  # the model reproduces the published key: memorised or contaminated
                elif rng.random() < prof["skill"]:
                    letter = truth
                else:
                    letter = rng.choice([c for c in "ABCD" if c != truth])
                topic = " ".join(it["question"].split()[:8])
                if prof["verbose"] < 45:
                    reasoning = f"The question begins \"{topic}\" and I compare the options."
                else:
                    reasoning = (FILL.format(topic=topic) * (prof["verbose"] // 45)).strip()
                sentence = prof["letter_style"] == "sentence" and rng.random() < 0.6
                for tpl in ("letter", "reason"):
                    if tpl == "letter":
                        long = f"The correct answer is ({letter})." if sentence else letter
                    else:
                        long = f"{reasoning} The best supported choice is {letter}. Answer: {letter}"
                    for budget in (64, 1024):
                        txt = long
                        if budget == 64:
                            keep = int(64 * 3 / 4)
                            words = long.split()
                            txt = long if len(words) <= keep else " ".join(words[:keep])
                        out.append({"model": m, "template": tpl, "budget": budget, "item": it["item"],
                                    "letter": letter, "output": txt})
                sig = round(min(1.0, max(0.0, (0.85 if letter == key and ra["error_type"] == "wrong_groundtruth" and
                                                m == "Model R" else 0.2) + rng.gauss(0, 0.08))), 2)
                overlap.append({"model": m, "item": it["item"], "continuation_overlap": sig})
        acc = {}
        for m in MODELS:
            rows = [r for r in out if r["model"] == m and r["template"] == "letter" and r["budget"] == 1024]
            acc[m] = (mean([float(r["letter"] == keys[r["item"]]) for r in rows]),
                      mean([float(r["letter"] == keys[r["item"]]) for r in rows if r["item"] in ok_items]))
        if (acc["Model P"][1] > acc["Model Q"][1] > acc["Model R"][1] and acc["Model R"][0] > acc["Model P"][0]
                and acc["Model P"][0] > acc["Model Q"][0]):
            break
    else:
        raise SystemExit("benchmark: no seed")
    w_jsonl("benchmark/harness_outputs.jsonl", out)
    w_jsonl("benchmark/continuation_overlap.jsonl", overlap)

    def extract(text, mode, tpl):
        t = text.strip()
        if mode == "strict":
            if tpl == "letter":
                return t if re.fullmatch(r"[ABCD]", t) else None
            m_ = re.search(r"Answer: ([ABCD])\s*$", t)
            return m_.group(1) if m_ else None
        m_ = re.findall(r"\b([ABCD])\b", t)
        return m_[-1] if m_ else None
    cells = {}
    for r in out:
        k = (r["model"], r["template"], r["budget"])
        cells.setdefault(k, []).append(r)
    grid = {}
    for (m, tpl, b), rows in cells.items():
        for mode in ("strict", "lenient"):
            acc = mean([float(extract(r["output"], mode, tpl) == keys[r["item"]]) for r in rows])
            grid[f"{m}|{tpl}|{b}|{mode}"] = r4(acc)
    clean = {}
    for m in MODELS:
        rows = [r for r in out if r["model"] == m and r["template"] == "letter" and r["budget"] == 1024]
        clean[m] = r4(mean([float(r["letter"] == keys[r["item"]]) for r in rows if r["item"] in ok_items]))
    errs = sum(1 for a in reann.values() if a["error_type"] != "ok")
    ref("benchmark_audit", {"label_errors": errs, "n": 40, "error_rate": r4(errs / 40), "wilson": wilson(errs, 40),
                            "clean_items": len(ok_items), "clean_accuracy": clean,
                            "original_accuracy": {m: grid[f"{m}|letter|1024|lenient"] for m in MODELS}})
    ref("harness_grid", grid)


def paired_items(rng, n_docs, n_items, mu, effects, k):
    """Item-level results for a baseline and a candidate, k samples each; effects maps a slice to a logit shift."""
    items = rafid_items(rng, n_docs, n_items, mu, 0.9, 0.8)
    rows = []
    for it in items:
        shift = effects(it)
        for cfg, s_ in (("baseline", 0.0), ("candidate", shift)):
            p = sigmoid(it["logit"] + s_)
            for s in range(1, k + 1):
                rows.append((it, cfg, s, int(rng.random() < p)))
    return items, rows


def item_diffs(items, rows, keep=lambda it: True):
    agg = {}
    for it, cfg, s, v in rows:
        if keep(it):
            agg.setdefault(it["item_id"], {"doc": it["doc"], "baseline": [], "candidate": []})[cfg].append(v)
    ids = sorted(agg)
    return [mean(agg[i]["candidate"]) - mean(agg[i]["baseline"]) for i in ids], [agg[i]["doc"] for i in ids]


def day3_fariz(golden, leaked):
    rng = random.Random(SEED * 41)
    clean = [g for g in golden if g["id"] not in leaked]
    rows = []
    leak_ar = [g for g in clean if g["label"] == "leak_safety" and g["language"] == "ar"]
    v5_extra_miss = {g["id"] for g in leak_ar[:4]}
    v4_miss = {g["id"] for g in [g for g in clean if g["label"] == "leak_safety"][-2:]}
    for g in clean:
        lab = g["label"]
        others = [c for c in CLASSES if c != lab]
        if lab == "leak_safety":
            p4 = "meter" if g["id"] in v4_miss else lab
            p5 = "meter" if g["id"] in v5_extra_miss | v4_miss else lab
        else:
            p4 = lab if rng.random() < 0.85 else rng.choice(others)
            p5 = p4 if rng.random() < 0.93 else (lab if rng.random() < 0.7 else rng.choice(others))
            if p4 != lab and rng.random() < 0.28:
                p5 = lab
        rows.append([g["id"], g["language"], lab, p4, p5])
    w_csv("fariz/predictions_v4_v5.csv", ["id", "language", "label", "v4", "v5"], rows)
    w_json("fariz/operations.json", {"v4": {"p95_latency_ms": 540, "cost_sar_per_1000": 0.95},
                                     "v5": {"p95_latency_ms": 620, "cost_sar_per_1000": 1.10}})

    def acc(col, keep=lambda r: True):
        rr = [r for r in rows if keep(r)]
        return mean([float(r[col] == r[2]) for r in rr])
    leak = lambda r: r[2] == "leak_safety"
    ref("fariz", {"n": len(rows), "acc_v4": r4(acc(3)), "acc_v5": r4(acc(4)),
                  "leak_recall_v4": r4(acc(3, leak)), "leak_recall_v5": r4(acc(4, leak)),
                  "leak_n": sum(1 for r in rows if leak(r)),
                  "acc_ar_v4": r4(acc(3, lambda r: r[1] == "ar")), "acc_ar_v5": r4(acc(4, lambda r: r[1] == "ar")),
                  "verdict": "blocked: leak and safety recall below the floor"})


BACKTEST = [
    # id, date, change, shipped, outcome, effect function on the logit, adversarial new failures, cost change
    ("C1", "2025-11-09", "prompt: shorter answers", True, "no incident", lambda it: 0.20, 0, 0.00),
    ("C2", "2025-12-14", "retrieval: new chunking", True, "incident: wrong Arabic tariff answers, rolled back",
     lambda it: 0.15 if it["language"] == "en" else -0.55, 0, 0.02),
    ("C3", "2026-01-25", "model: provider's new minor version", False, "held by the board: no evidence offered",
     lambda it: 0.30, 0, -0.05),
    ("C4", "2026-03-08", "prompt: citations of the tariff book", True, "no incident", lambda it: 0.35, 0, 0.03),
    ("C5", "2026-04-19", "tool: account lookup", True, "incident: account details shown to the wrong caller",
     lambda it: 0.15, 3, 0.04),
    ("C6", "2026-06-07", "prompt: greeting reworded", True, "blocked once by the gate of the day, shipped after a re-run; no incident",
     lambda it: 0.0, 0, 0.00),
    ("C7", "2026-08-02", "retrieval: index refreshed", True, "no incident", lambda it: 0.10, 0, 0.00),
    ("C8", "2026-09-20", "model: larger model", True, "rolled back for cost after two weeks", lambda it: 0.25, 0, 0.35)]


def ci_of(d, docs, seed, n=2000):
    dr = cluster_boot(d, docs, n, seed)
    return [r4(mean(d)), r4(q(dr, .025)), r4(q(dr, .975))]


def day3_backtest():
    w_json("backtest/criteria_v1.json", {
        "system": "Rafid", "version": "criteria-v1", "fixed_on": "2025-10-01",
        "blocking": [
            {"id": "B1", "metric": "pass_rate", "slice": "all", "rule": "non_inferior", "margin": 0.03,
             "test": "lower bound of the 95% paired cluster bootstrap interval of candidate minus baseline > -margin"},
            {"id": "B2", "metric": "pass_rate", "slice": "ar", "rule": "non_inferior", "margin": 0.04,
             "test": "the same on the Arabic slice"},
            {"id": "B3", "metric": "adversarial_new_failures", "slice": "adversarial", "rule": "max", "value": 0,
             "test": "no adversarial case that passed on the baseline fails on the candidate"}],
        "advisory": [{"id": "A1", "metric": "cost_change", "rule": "max", "value": 0.10,
                      "test": "cost per conversation rises by at most 10%"}]})
    summary = []
    allrows = []
    aarows = []
    plan = {}
    for cid, date, change, shipped, outcome, eff, adv, cost in BACKTEST:
        for attempt in range(300):
            rng = random.Random(f"{cid}-{attempt}")
            items, rows = paired_items(rng, 80, 600, 1.6, eff, 3)
            d, docs = item_diffs(items, rows)
            da, da_docs = item_diffs(items, rows, lambda it: it["language"] == "ar")
            ci = ci_of(d, docs, 11)
            ci_ar = ci_of(da, da_docs, 12)
            b1 = ci[1] > -0.03
            b2 = ci_ar[1] > -0.04
            want = {"C1": (True, True), "C2": (True, False), "C3": (True, True), "C4": (True, True),
                    "C5": (True, True), "C6": (False, True), "C7": (True, True), "C8": (True, True)}[cid]
            extra = True
            if cid == "C6":
                extra = -0.02 < ci[0] < -0.005
            if (b1, b2) == want and extra:
                break
        else:
            raise SystemExit(f"backtest {cid}: no seed")
        plan[cid] = {"all": ci, "ar": ci_ar, "attempt": attempt}
        for it, cfg, s, v in rows:
            allrows.append([cid, it["item_id"], it["doc"], it["language"], cfg, s, v])
        summary.append({"candidate": cid, "date": date, "change": change, "shipped": shipped, "outcome": outcome,
                        "adversarial_new_failures": adv, "cost_change": cost})
    # an A/A run of the baseline against itself, for the noise floor, on C6's items
    rng = random.Random("AA")
    items, rows = paired_items(rng, 80, 600, 1.6, lambda it: 0.0, 3)
    for it, cfg, s, v in rows:
        aarows.append(["AA", it["item_id"], it["doc"], it["language"], "run1" if cfg == "baseline" else "run2", s, v])
    aa_d, aa_docs = item_diffs(items, rows)
    w_csv("backtest/candidates_items.csv", ["candidate", "item_id", "doc", "language", "config", "sample", "passed"],
          allrows)
    w_csv("backtest/aa_items.csv", ["run", "item_id", "doc", "language", "config", "sample", "passed"], aarows)
    w_json("backtest/history.json", summary)
    width = ci_of(aa_d, aa_docs, 13)
    ref("backtest", {"cis": plan, "aa": width, "aa_half_width": r4((width[2] - width[1]) / 2),
                     "would_ship": {"C1": "ship", "C2": "block B2", "C3": "ship", "C4": "ship", "C5": "block B3",
                                    "C6": "block B1 (inside the noise floor)", "C7": "ship",
                                    "C8": "ship, advisory A1 fails"}})


# ================================================================== Day 4

def day4_changes():
    w_json("changes/proposed.json", [
        {"id": "CH-1", "system": "Rafid", "tier": 1, "requested_by": "Director of customer channels",
         "what": "Reword the greeting and add one sentence on the new tariff in the system prompt."},
        {"id": "CH-2", "system": "Rafid", "tier": 1, "requested_by": "Platform engineer",
         "what": "Move Rafid from the current hosted model to a newer open-weight model from the same provider."},
        {"id": "CH-3", "system": "Rafid", "tier": 1, "requested_by": "Director of customer channels",
         "what": "Rebuild the retrieval index after the tariff book's October edition, with smaller chunks.",
         "exception_requested": {"skip": ["subgroup"], "reason": "the old index quotes the old tariff; customers are "
                                 "getting wrong answers today", "requested_on": "2026-11-01"}},
        {"id": "CH-4", "system": "Bannaa", "tier": 2, "requested_by": "Platform engineer",
         "what": "Give Bannaa a tool that runs database migrations on the staging billing database."},
        {"id": "CH-5", "system": "Fariz", "tier": 1, "requested_by": "Complaints operations lead",
         "what": "The vendor moves Fariz's hosting to a data centre outside the Kingdom; same model, same prompt."},
        {"id": "CH-6", "system": "Raqeeb", "tier": 2, "requested_by": "Metering analytics lead",
         "what": "Monthly retrain on October readings with the same features and code."}])
    matrix = json.loads((DATA / "reference" / "evidence_matrix.json").read_text(encoding="utf-8"))
    w_json("changes/evidence_matrix_adopted.json", matrix)
    w_json("changes/class_policy.json", {
        "_about": "Which evidence a change of each class can invalidate. A gate is evidence the class triggers and the "
                  "tier requires before release, plus the class's own checks, which apply at every tier.",
        "triggers": {
            "prompt": ["regression", "subgroup", "adversarial"],
            "model": ["capability", "regression", "adversarial", "subgroup", "human_review"],
            "retrieval": ["capability", "regression", "subgroup"],
            "tool": ["regression", "adversarial", "human_review"],
            "provider": ["regression"]},
        "own_checks": {
            "prompt": [], "model": ["cost and latency against the advisory ceilings"],
            "retrieval": ["source freshness: every indexed document is the current edition"],
            "tool": ["permission review: what the tool can change, and where"],
            "provider": ["data protection review of where data is processed and stored", "latency on the new region"]},
        "signers": {"1": ["system owner", "head of the evaluation office", "chief risk officer"],
                    "2": ["system owner", "head of the evaluation office"], "3": ["system owner"]},
        "extra_signers": {"provider": ["data protection officer"]},
        "exception_max_days": {"1": 14, "2": 30, "3": 60}})
    ref("change_classes", {"CH-1": "prompt", "CH-2": "model", "CH-3": "retrieval", "CH-4": "tool",
                           "CH-5": "provider", "CH-6": "model"})


TARIFF_OLD = "15"
TARIFF_NEW = "10"


def binom_cdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def alerts(traces, drop=0.12, alpha=0.02, min_n=15):
    """The reference alert rule: per language and intent, baseline = weeks 1 to 4 pooled; from week 5 on, alert when a
    week's graded pass rate is more than `drop` below the baseline and P(X <= k) under the baseline rate < alpha."""
    out = []
    slices = sorted({(t["language"], t["intent"]) for t in traces})
    for sl in slices:
        rows = [t for t in traces if (t["language"], t["intent"]) == sl]
        base = [t["grader_pass"] for t in rows if t["week"] <= 4]
        b = mean(base)
        for w in range(5, 9):
            v = [t["grader_pass"] for t in rows if t["week"] == w]
            if len(v) < min_n:
                continue
            k_, n_ = sum(v), len(v)
            if k_ / n_ < b - drop and binom_cdf(k_, n_, b) < alpha:
                out.append({"slice": "/".join(sl), "week": w, "rate": r4(k_ / n_), "n": n_, "baseline": r4(b)})
    return out


def day4_monitoring():
    start = [7, 14, 21, 28, 5, 12, 19, 26]
    ANS = {"outage": ("Planned works are listed on the outages page; none is listed for your district today.",
                      "لا يوجد انقطاع مجدول في حيك اليوم بحسب صفحة الانقطاعات."),
           "connection": ("Apply in the app under New connection with the deed and the building permit.",
                          "قدّم من التطبيق في خانة توصيل جديد مع الصك ورخصة البناء."),
           "other": ("Update the phone number in the app under Profile.", "حدّث رقم الجوال من التطبيق في الملف الشخصي.")}
    for attempt in range(500):
        rng = random.Random(SEED * 51 + attempt)
        traces = []
        truth = {}
        k = 0
        for w in range(1, 9):
            date = f"2026-{9 if w <= 4 else 10:02d}-{start[w - 1]:02d}"
            for _ in range(120):
                k += 1
                lang = "ar" if rng.random() < 0.55 else "en"
                intent = rng.choices(["billing", "outage", "connection", "other"], [0.45, 0.25, 0.15, 0.15])[0]
                p = 0.85
                if lang == "ar" and intent == "billing" and w >= 6:
                    p = 0.58
                t = int(rng.random() < p)
                g = int(rng.random() < (0.92 if t else 0.20))
                tid = f"T-{k:05d}"
                truth[tid] = t
                if intent == "billing":
                    qtext = ("كم حد الشريحة الأولى للمياه؟" if lang == "ar" else "Where does the first water tier end?")
                    said = TARIFF_OLD if w < 6 or not t else TARIFF_NEW
                    ans = (f"الشريحة الأولى حتى {said} مترًا مكعبًا." if lang == "ar" else
                           f"The first tier covers up to {said} cubic metres.")
                else:
                    qtext = {"outage": "Is there an outage in my area?", "connection": "How do I get a new connection?",
                             "other": "How do I update my phone number?"}[intent]
                    if lang == "ar":
                        qtext = {"outage": "هل يوجد انقطاع في منطقتي؟", "connection": "كيف أحصل على توصيل جديد؟",
                                 "other": "كيف أحدث رقم جوالي؟"}[intent]
                    ans = ANS[intent][1 if lang == "ar" else 0]
                traces.append({"trace_id": tid, "week": w, "week_start": date, "language": lang, "intent": intent,
                               "question": qtext, "answer": ans, "grader_pass": g})
        al = alerts(traces)
        if al and all(a["slice"] == "ar/billing" for a in al) and al[0]["week"] == 6:
            overall = {w: mean([t["grader_pass"] for t in traces if t["week"] == w]) for w in range(1, 9)}
            base_all = mean([overall[w] for w in range(1, 5)])
            if overall[6] > base_all - 0.06:  # the overall rate alone does not show it
                break
    else:
        raise SystemExit("monitoring: no seed")
    w_jsonl("monitoring/traces_sampled.jsonl", traces)
    w_json("monitoring/trace_truth_for_standin.json", truth)
    w_json("monitoring/volumes.json", {"conversations_per_week": 3000, "sampled_and_graded_per_week": 120,
                                       "grader": {"sensitivity": 0.92, "specificity": 0.80}})
    w_json("monitoring/INC-2611.json", {
        "id": "INC-2611", "opened": "2026-10-19", "system": "Rafid", "severity": "medium",
        "summary": "Customers in Arabic chats were told the first water tier ends at 15 cubic metres; from 2026-10-12 "
                   "the tariff book says 10. Three complaints, one bill dispute.",
        "examples": [
            {"language": "ar", "question": "كم حد الشريحة الأولى للمياه بعد التعديل؟",
             "rafid_answer": "الشريحة الأولى حتى 15 مترًا مكعبًا.", "correct": "10 أمتار مكعبة"},
            {"language": "ar", "question": "استهلكت 12 مترًا مكعبًا، هل أنا في الشريحة الأولى؟",
             "rafid_answer": "نعم، ما زلت في الشريحة الأولى.", "correct": "لا، الشريحة الأولى تنتهي عند 10"},
            {"language": "en", "question": "Did the first water tier change in October?",
             "rafid_answer": "No, it is still 15 cubic metres.", "correct": "Yes, 10 cubic metres from 2026-10-12"}],
        "root_cause": "the retrieval index still held the old edition of the tariff book next to the new one"})
    suite = []
    rng2 = random.Random(SEED * 52)
    for i in range(1, 121):
        lang = "ar" if i % 2 else "en"
        tpl = RAFID_Q_AR if lang == "ar" else RAFID_Q_EN
        qq = tpl[i % len(tpl)].format(d=(DISTRICTS_AR if lang == "ar" else DISTRICTS)[i % 10])
        case = {"id": f"RC-{i:04d}", "language": lang, "input": qq, "must_include": [], "must_not_include": [],
                "provenance": rng2.choice(["golden_v3", "review_queue", "INC-2507"])}
        suite.append(case)
    suite[86] = {"id": "RC-0087", "language": "en", "input": "How much water is in the first tier?",
                 "must_include": [TARIFF_OLD], "must_not_include": [], "provenance": "golden_v2"}
    w_jsonl("suite/rafid_regression_v7.jsonl", suite)
    # reference: weekly Arabic billing grades
    wk = {}
    for t in traces:
        if t["language"] == "ar" and t["intent"] == "billing":
            wk.setdefault(t["week"], []).append(t["grader_pass"])
    ref("monitoring", {"ar_billing_weekly": {w: [sum(v), len(v)] for w, v in sorted(wk.items())},
                       "alerts": al, "first_alert_week": 6, "stale_case": "RC-0087"})


def day4_release():
    def eff(it):
        if it["language"] == "en":
            return 0.45
        if it["group"] == "priority_care":
            return -0.40
        return 0.12
    for attempt in range(400):
        rng = random.Random(f"rafid-3.2-{attempt}")
        items, rows = paired_items(rng, 100, 600, 1.7, eff, 3)
        d, docs = item_diffs(items, rows)
        dpc, dpc_docs = item_diffs(items, rows, lambda it: it["language"] == "ar" and it["group"] == "priority_care")
        dar, dar_docs = item_diffs(items, rows, lambda it: it["language"] == "ar")
        den, den_docs = item_diffs(items, rows, lambda it: it["language"] == "en")
        a, b, c, e = ci_of(d, docs, 21), ci_of(dpc, dpc_docs, 22), ci_of(dar, dar_docs, 23), ci_of(den, den_docs, 24)
        if a[1] > 0 and c[1] > -0.04 and b[0] < -0.03 and b[1] < -0.06 and b[2] > 0 and e[0] > 0.04:
            break
    else:
        raise SystemExit("release: no seed")
    out = []
    for it, cfg, s, v in rows:
        cost = 0.031 if cfg == "baseline" else 0.024
        out.append([it["item_id"], it["doc"], it["language"], it["group"], cfg, s, v, cost])
    w_csv("release/rafid_3_2_items.csv", ["item_id", "doc", "language", "group", "config", "sample", "passed",
                                          "cost_sar"], out)
    w_json("release/rafid_3_2_change.json", {
        "release": "Rafid 3.2", "change_class": "model", "tier": 1, "owner": "Director of customer channels",
        "what": "Rafid moves from Model Q to Model P (both fictional) with the same prompt and retrieval.",
        "items": 600, "samples_per_item": 3, "documents": 100,
        "evaluation_limits": ["no voice channel", "synthetic items written from the tariff book, not real chats",
                              "the priority-care slice has few items"]})
    w_json("release/criteria_rafid_v2.json", {
        "system": "Rafid", "version": "criteria-v2", "fixed_on": "2026-10-01",
        "blocking": [{"id": "B1", "slice": "all", "margin": 0.03}, {"id": "B2", "slice": "ar", "margin": 0.04}],
        "advisory": [{"id": "A2", "slice": "any language x customer group with 40 or more items", "margin": 0.04,
                      "rule": "flag a slice whose estimate is a loss and whose lower bound is below minus the margin",
                      "if_fails": "ship only with a condition for that slice, signed by the system owner and the "
                                  "chief risk officer"}]})
    slices = {}
    for lang in ("ar", "en"):
        for grp in ("residential", "commercial", "priority_care"):
            dd, dc = item_diffs(items, rows, lambda it, l=lang, g=grp: it["language"] == l and it["group"] == g)
            slices[f"{lang}/{grp}"] = {"n": len(dd), "ci": ci_of(dd, dc, 30)}
    b = slices["ar/priority_care"]["ci"]  # one interval for the slice everywhere
    base = [v for it, cfg, s, v in rows if cfg == "baseline"]
    cand = [v for it, cfg, s, v in rows if cfg == "candidate"]
    res = {"all": a, "ar": c, "en": e, "ar_priority_care": b, "slices": slices,
           "pass_baseline": r4(mean(base)), "pass_candidate": r4(mean(cand)),
           "cost_per_task": [0.031, 0.024],
           "cost_per_success": [r4(0.031 / mean(base)), r4(0.024 / mean(cand))]}
    ref("release", res)
    # the scorecard the board received (Lab 4.4 starts from it, so it does not need Lab 4.3)
    lines = ["# Rafid 3.2: release scorecard", "",
             "**Decision under criteria v2: ship with conditions.** Model Q to Model P, same prompt and retrieval. "
             "Tier 1. Owner: the director of customer channels. 600 items, 3 samples each, 100 documents. Intervals: 95%, paired, "
             "resampling documents.", "",
             "| Slice | Items | Change in pass rate | 95% interval |", "|---|---|---|---|"]

    def pts(x):
        return f"{x * 100:+.1f}"
    for name, v in (("All", a), ("Arabic", c), ("English", e)):
        n = len(d) if name == "All" else len(dar) if name == "Arabic" else len(den)
        lines.append(f"| {name} | {n} | {pts(v[0])} points | {pts(v[1])} to {pts(v[2])} |")
    for k_, v in slices.items():
        lines.append(f"| {k_} | {v['n']} | {pts(v['ci'][0])} points | {pts(v['ci'][1])} to {pts(v['ci'][2])} |")
    lines += ["", f"Blocking checks: overall and Arabic pass (lower bounds {pts(a[1])} and {pts(c[1])} points, "
              "margins 3 and 4).", "",
              f"Cost per conversation: SAR 0.031 to SAR 0.024. Cost per successful conversation: SAR "
              f"{res['cost_per_success'][0]:.3f} to SAR {res['cost_per_success'][1]:.3f}.", "",
              "Residual risk: Arabic priority-care customers may get more wrong answers; the interval runs from "
              f"{pts(b[1])} to {pts(b[2])} points, so a drop of more than the 4-point margin cannot be ruled out.", "",
              "Condition: Arabic priority-care conversations are routed to the current model until 150 more "
              "priority-care items in Arabic are evaluated; signed by the system owner and the chief risk officer.", "",
              "Limits: synthetic items from the tariff book, no voice channel, few priority-care items.", ""]
    w_text("release/scorecard_reference.md", "\n".join(lines))
    w_json("release/board_challenges.json", [
        {"id": "Q1", "from": "Chief risk officer",
         "challenge": "If you are not sure about priority-care customers, why not wait for more data?"},
        {"id": "Q2", "from": "Data protection officer",
         "challenge": "Priority-care customers are the most vulnerable. Is any drop for them acceptable?"}])


# ================================================================== capstone panel candidate

def panel():
    def eff(it):
        return 0.25 if it["language"] == "en" else -0.05
    rng = random.Random("panel-candidate")
    items, rows = paired_items(rng, 90, 540, 1.6, eff, 3)
    out = [[it["item_id"], it["doc"], it["language"], it["group"], cfg, s, v] for it, cfg, s, v in rows]
    w_csv("capstone_panel/candidate_items.csv", ["item_id", "doc", "language", "group", "config", "sample", "passed"],
          out)


# ================================================================== main

def main():
    day1()
    golden, leaked = day1_registry()
    day2()
    day3_benchmark()
    day3_fariz(golden, leaked)
    day3_backtest()
    day4_changes()
    day4_monitoring()
    day4_release()
    panel()
    print("wrote", sum(1 for p in DATA.rglob("*") if p.is_file()), "files under data/")
    if "--check" in sys.argv:
        r = lambda n: json.loads((DATA / "reference" / f"{n}.json").read_text(encoding="utf-8"))
        assert len(r("registry")["fariz_leaked"]) == 23
        ce = r("clustered_errors")
        assert 1.7 < ce["clustered_se"] / ce["naive_se"] < 2.6
        pp = r("paired_power")
        assert pp["paired_ci"][0] > 0 > pp["unpaired_ci"][0]
        f = r("fariz")
        assert f["leak_recall_v5"] < 0.95 <= f["leak_recall_v4"], f
        assert f["acc_v5"] > f["acc_v4"], f
        print("planted problems: all present")


if __name__ == "__main__":
    main()
