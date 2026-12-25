"""aaicheck: the automatic checks for the AI Foundations and Python Programming labs.

Run check("2.1", globals(), KEY) in the last cell of a lab. Each check calls your functions
with inputs you may not have tried. When enough checks pass, and you give the KEY from your
Canvas lab check, a verification code is printed. Type that code into the Canvas lab check.
"""
import contextlib, copy, csv, hashlib, io, os, sys, tempfile

EXPECTED = {
 "2.1": [
  "6cf3398a39ffbc77",
  "2579f3036b36988a",
  "d4a38ddf3e6fa41d",
  "4d245050db471075",
  "30e2613f0c00ae87",
  "3b92cc7c618eec4e"
 ],
 "2.2": [
  "9da97cf780867575",
  "0e495d1db928a5d7",
  "b665b9996629c66c",
  "48c6c9950ec6c619",
  "93629a3ab653ef5e",
  "055113b5c8833aac"
 ],
 "2.3": [
  "906c6420fffc3a52",
  "f4f8831db50185f1",
  "478ef77415785545",
  "504033ec78975b7d"
 ],
 "2.4": [
  "49b8c508bce45c8c",
  "79984558c252a2a8",
  "3613d8942c3e4eea",
  "112d43558ae842cf",
  "e1d0f4411f2e54cd"
 ],
 "3.1": [
  "a4bcb5a13724b14e",
  "45db72e34c0387a7",
  "f2d805131770bb16",
  "5b30fb99b1154450"
 ],
 "3.2": [
  "5bc5a4be1a64c585",
  "620d40f24c9302cb",
  "cff23b365409094a",
  "3cbc87c7681f34db",
  "67b65fe58116072f",
  "3cbc87c7681f34db",
  "3cbc87c7681f34db"
 ],
 "4.1": [
  "39b0cf43f98296cd",
  "279f50bdb438828b",
  "3d4120be47660285",
  "d0222d6d26a98c55"
 ],
 "4.2": [
  "8e48c8f321ced5dd",
  "d462a7c808bd3017",
  "ceda9245c350afb7",
  "9cf66cde75b84849"
 ],
 "5.1": [
  "d4a38ddf3e6fa41d",
  "96bde80ffec59d5b",
  "f0f84e35e9653e7a"
 ],
 "5.2": [
  "c76fb424f3c42966",
  "cabf27b296d06e0a",
  "56315f74abb7dbea"
 ],
 "7": [
  "2248b95fb2622857",
  "28d42b4862eca482",
  "9a36d2c0f8b60413",
  [
   "98ad4572a3fe336b",
   "adfa3d1b3f67b98f",
   "ffb87b9cc2b2776c"
  ],
  "38ffd3fb3f7bc523"
 ],
 "project-function": [
  "3cbc87c7681f34db",
  "3cbc87c7681f34db",
  "04ede6b436097b69",
  "ececef33298db9a4"
 ],
 "project-testing": [
  "76d219a9722c1572",
  "6dbbb186940093d9",
  "3cbc87c7681f34db"
 ],
 "project-safety": [
  "c87e7d931e8c09dc",
  "acdbb42a36169f68",
  "8cdc367fbed752cc",
  "4931d291265d613b"
 ]
}

_VARIANT = [0]
CHANGES = {
    0: "Inside one priority, handle the SMALLER request number first.",
    1: "Inside one priority, handle the LARGER quantity first. If quantities are equal, the smaller request number goes first.",
    2: "Inside one priority, handle the NEWEST request (the larger request number) first.",
}


def current_variant():
    return _VARIANT[0]


def show_change(key):
    """Print the change that applies to your challenge."""
    if not isinstance(key, int) or not 100 <= key <= 999:
        print("Put the KEY from your Canvas challenge check first, for example KEY = 512.")
        return
    _VARIANT[0] = key % 3
    print("Your change:", CHANGES[_VARIANT[0]])


def _canon(v):
    if hasattr(v, "item") and not isinstance(v, (list, dict, tuple)):
        v = v.item()
    if isinstance(v, bool) or v is None or isinstance(v, (int, str)):
        return int(v) if type(v).__name__ == "int64" else v
    if isinstance(v, float):
        return round(v, 6) + 0.0
    if isinstance(v, (list, tuple)):
        return [_canon(x) for x in v]
    if isinstance(v, dict):
        return sorted((str(k), _canon(x)) for k, x in v.items())
    if isinstance(v, set):
        return sorted(_canon(x) for x in v)
    return "<" + type(v).__name__ + ">"


def _sig(v):
    return hashlib.sha256(repr(_canon(v)).encode()).hexdigest()[:16]


def _num(v):
    """A number returned by a learner, compared as a float (4 and 4.0 are the same)."""
    if isinstance(v, bool):
        return "bool"
    return float(v)


def _csv_file(rows):
    fd, path = tempfile.mkstemp(suffix=".csv")
    os.close(fd)
    with open(path, "w", newline="") as f:
        csv.writer(f).writerows(rows)
    return path


# ---------------------------------------------------------------- cases
# Each case is (name, essential, function of the learner's namespace).

def _lab2_1():
    f = lambda n, vals, lo, hi: [n["flag_reading"](v, lo, hi) for v in vals]
    s = lambda n, rows: [bool(n["needs_stop"](*r)) if n["needs_stop"](*r) is not None else None for r in rows]
    return [
        ("flag_reading inside and outside the limits", True, lambda n: f(n, [379, 386, 421, 300, 500], 381, 419)),
        ("flag_reading exactly on the limits", True, lambda n: f(n, [352, 397, 351, 398], 352, 397)),
        ("needs_stop with the door open", True, lambda n: s(n, [(20, 1, True), (500, 9, True)])),
        ("needs_stop when hot AND high pressure", True, lambda n: s(n, [(441, 6.1, False), (500, 5, False), (400, 9, False)])),
        ("needs_stop at the limits themselves", True, lambda n: s(n, [(440, 6, False), (440, 7, False), (441, 6, False)])),
        ("lot_split", True, lambda n: [list(n["lot_split"](w)) for w in (108, 613, 25, 24, 0, 999)]),
    ]


def _lab2_2():
    r = [398, 463, 305, 431, 412, 377, 380, 420, 455, 300, 341]
    neg = [-9, -3, -7]
    return [
        ("count_outside", True, lambda n: [n["count_outside"](list(r), 380, 420), n["count_outside"]([400, 401], 380, 420)]),
        ("average", True, lambda n: [_num(n["average"](list(r))), _num(n["average"]([5, 6]))]),
        ("highest", True, lambda n: [n["highest"](list(r)), n["highest"](list(neg))]),
        ("empty lists give None", False, lambda n: [n["average"]([]), n["highest"]([])]),
        ("positions_above", True, lambda n: list(n["positions_above"](list(r), 420))),
        ("cooling_minutes", True, lambda n: [n["cooling_minutes"](*a) for a in ((450, 400, 12), (400, 400, 12), (399, 400, 5), (512, 100, 7))]),
    ]


def _lab2_3():
    notes = ["Urgent: valve on DEP-47.", "noise from etc-82, again", "LEAK near (DEP-47)",
             "smoke in the hallway", "routine check", "urgent: smell at lit-19!"]
    return [
        ("is_urgent", True, lambda n: [n["is_urgent"](x) for x in ("URGENT call", "small Leak found", "Smoke smell", "routine check", "urgently needed")]),
        ("find_tool_id", True, lambda n: [n["find_tool_id"](x) for x in notes + ["check the pump today", "AB-12 and ABC-123 only"]]),
        ("count_by_tool", True, lambda n: n["count_by_tool"](list(notes))),
        ("urgent_tools, sorted and without repeats", True, lambda n: list(n["urgent_tools"](list(notes) + ["leak ETC-82", "leak ETC-82"]))),
    ]


_LOG24 = [["date", "tool_id", "downtime_hours", "note"], ["d", "AAA-01", "3.7", "n"], ["d", "BBB-02", "oops", "n"],
          ["d", "BBB-02", "6.2", "n"], ["d", "AAA-01", "", "n"], ["d", "CCC-03", "-2", "n"], ["d", "AAA-01", "1.4", "n"],
          ["d", "CCC-03", "8.9", "n"], ["d", "CCC-03", "0", "n"], ["d", "BBB-02", "-0.5", "n"]]


def _lab2_4():
    def load(n):
        return n["load_log"](_csv_file(_LOG24))
    return [
        ("load_log reports the bad line numbers", True, lambda n: list(load(n)[1])),
        ("load_log keeps the good rows, including zero hours", True, lambda n: [[r["tool_id"], r["downtime_hours"]] for r in load(n)[0]]),
        ("downtime is converted to a number", True, lambda n: sorted({type(r["downtime_hours"]).__name__ for r in load(n)[0]})),
        ("hours_by_tool", True, lambda n: n["hours_by_tool"](load(n)[0])),
        ("worst_tool gives the tool with the most hours", True, lambda n: [n["worst_tool"](dict(d)) for d in (
            {"a": 1.0, "b": 2.0, "c": 9.0}, {"d": 9.0, "e": 2.0, "f": 1.0}, {"g": 3.0, "h": 8.0, "i": 4.0}, {"j": 0.5})]),
    ]


def _row(d, t, h, note):
    return {"date": d, "tool_id": t, "downtime_hours": h, "note": note}


def _april():
    return [_row("d1", "AAA-01", "2.5", "x"), _row("d1", " bbb-02 ", "4.1", "y"), _row("d1", "BBB-02", "4.1", "y"),
            _row("d2", "CCC-03", "soon", "z"), _row("d2", "CCC-03", "", "z"), _row("d2", "CCC-03", "-1.5", "z"),
            _row("d3", "  ", "2.0", "q"), _row("d3", "CCC-03", "0", " q "), _row("d4", "AAA-01", "2.5", "x")]


def _lab3_1():
    def tidy(n):
        r = _row(" d ", " ab-1 ", " 2 ", " Note ")
        before = dict(r)
        out = n["tidy"](r)
        return [out, r == before]

    def saved(n):
        old = os.getcwd()
        os.chdir(tempfile.mkdtemp())
        try:
            n["save"](*n["clean"](_april()))
            with open("clean_log.csv", newline="") as f:
                c = list(csv.DictReader(f))
            with open("change_log.csv", newline="") as f:
                g = list(csv.reader(f))
            return [len(c), list(c[0]), g[0], len(g)]
        finally:
            os.chdir(old)

    return [
        ("tidy returns a new tidied row and leaves the input alone", True, tidy),
        ("clean keeps the good rows with numeric hours", True, lambda n: [[r["tool_id"], r["downtime_hours"], r["note"]] for r in n["clean"](_april())[0]]),
        ("clean writes the change log", True, lambda n: sorted([list(e) for e in n["clean"](_april())[1]])),
        ("save writes both files", True, saved),
    ]


_LOG32 = [["date", "tool_id", "downtime_hours", "note"], ["d", "AAA-01", "3.3", "n"], ["d", "BBB-02", "oops", "n"],
          ["d", "BBB-02", "7.4", "n"], ["d", "AAA-01", "", "n"], ["d", "CCC-03", "-2", "n"], ["d", "CCC-03", "5.6", "n"],
          ["d", "CCC-03", "0", "n"], ["d", "AAA-01", "1.0", "n"]]


def _lab3_2():
    def chart(n):
        path = tempfile.mkstemp(suffix=".png")[1]
        ax = n["make_chart"]({"a": 2.0, "b": 7.0, "c": 4.0}, path)
        return ax, path

    def is_png(n):
        _, path = chart(n)
        with open(path, "rb") as f:
            return f.read(4) == b"\x89PNG"

    good = lambda n: n["load_good"](_csv_file(_LOG32))
    return [
        ("load_good keeps only good rows", True, lambda n: [[r["tool_id"], r["downtime_hours"]] for r in good(n)]),
        ("total_by_tool", True, lambda n: n["total_by_tool"](good(n))),
        ("mean_and_median", True, lambda n: [[_num(x) for x in n["mean_and_median"](list(v))] for v in ([1, 2, 9], [9, 1, 2], [10, 1, 4, 2], [6.5])]),
        ("make_chart saves a PNG file", False, is_png),
        ("bars are largest first", True, lambda n: [float(p.get_height()) for p in chart(n)[0].patches]),
        ("the chart has a title", False, lambda n: len(chart(n)[0].get_title().strip()) > 3),
        ("the y-axis label names the unit", False, lambda n: "hour" in chart(n)[0].get_ylabel().lower()),
    ]


_S41 = ["Smoke from the cabinet", "gas smell near ETC", "ORDER new clamps", "We are out of swabs", "Login page is blank",
        "Recipe file missing", "Heater is cold", "Chiller alarm again", "Pump is loud", "Pressure gauge stuck",
        "Spare pump seal needed", "Burning smell from heater", "The door handle is loose", "Vacuum leak on chamber",
        "Error on the temperature screen", "Please paint the wall"]


def _test_rows():
    return [_row_req("7", "Smoke at the bench", "safety"), _row_req("9", "Pump rattles", "vacuum"),
            _row_req("12", "Door is loose", "vacuum"), _row_req("15", "Order tape", "supplies"),
            _row_req("21", "Cooling is weak", "temperature"), _row_req("22", "Software hangs", "safety")]


def _row_req(i, text, label):
    return {"id": i, "request": text, "label": label}


COURSE_RULES = [("safety", ["smoke", "leak", "fire", "spark", "burn", "gas"]),
                ("supplies", ["order", "out of", "restock", "spare"]),
                ("software", ["screen", "log in", "login", "software", "recipe", "error"]),
                ("temperature", ["temperature", "heat", "cool", "chiller"]),
                ("vacuum", ["vacuum", "pump", "pressure", "gauge"])]


def _lab4_1():
    other = [("alpha", ["red"]), ("beta", ["blue", "red"])]
    return [
        ("classify_rules with the course rules", True, lambda n: [n["classify_rules"](t, copy.deepcopy(COURSE_RULES)) for t in _S41]),
        ("classify_rules works with other rules too", True, lambda n: [n["classify_rules"](t, other) for t in ("Red light", "BLUE light", "green light")]),
        ("accuracy", True, lambda n: _num(n["accuracy"](_test_rows(), copy.deepcopy(COURSE_RULES)))),
        ("mistakes", True, lambda n: list(n["mistakes"](_test_rows(), copy.deepcopy(COURSE_RULES)))),
    ]


def _lab4_2():
    here = os.path.dirname(os.path.abspath(__file__))

    def rows(name):
        with open(os.path.join(here, name), newline="") as f:
            return list(csv.DictReader(f))

    def preds(n, k=None):
        train = rows("requests_train.csv")[:k]
        model = n["train_model"](train)
        return list(n["predict"](model, [r["request"] for r in rows("requests_test.csv")]))

    rp = list("aaaabbbbcc"); mp = list("aabbaabbcd"); tr = list("ababababcc")
    return [
        ("a model trained on all training rows predicts the test rows", True, lambda n: preds(n)),
        ("train_model uses the rows it is given", True, lambda n: preds(n, 30)),
        ("accuracy", True, lambda n: [_num(n["accuracy"](rp, tr)), _num(n["accuracy"](mp, tr))]),
        ("compare", True, lambda n: n["compare"](list(rp), list(mp), list(tr))),
    ]


_ANSWERS = ["vacuum", "Safety.", "Category: temperature", "**software**", "I think this is a supplies request.",
            "I am not sure. It could be vacuum or temperature.", "mechanical", "", "SOFTWARE!", "a vacuum problem",
            "supply", "The safety/vacuum team", "(temperature)", "unsafe"]


def _lab5_1():
    def prompt(n):
        req = "Pump 3 squeals, please look"
        p = n["build_prompt"](req)
        return [all(c in p.lower() for c in n["CATEGORIES"]), p.strip().splitlines()[-1].strip() == "Request: " + req]

    def fake(prompt_text):
        r = prompt_text.strip().splitlines()[-1]
        return {"Smoke": "Safety.", "Pump": "I think this is a vacuum request.", "Door": "mechanical",
                "Order": "Category: vacuum", "Cooling": "temperature", "Software": "software or safety"}[r.split()[1]]

    def ev(n):
        acc, wrong = n["evaluate"](_test_rows(), fake)
        return [_num(acc), [str(x) for x in wrong]]

    return [
        ("build_prompt names the categories and ends with the request", True, prompt),
        ("parse_answer reads untidy answers", True, lambda n: [n["parse_answer"](a) for a in _ANSWERS]),
        ("evaluate asks, parses and scores", True, ev),
    ]


_S52 = ["Send it to jo.lee@fab.example.com today.", "Call 937-555-0142, then email me.", "Badge EMP-20931 opened the door!",
        "Ask EMP-7 about lab a@b.co?", "Room 12-34 and part 555-0142 stay as they are", "No private data here.",
        "EMP-1; 614-555-9000) end", "the employee list"]


def _lab5_2():
    return [
        ("redact replaces emails, phone numbers and IDs", True, lambda n: [n["redact"](t) for t in _S52]),
        ("contains_secret", True, lambda n: [n["contains_secret"](t) for t in ("My PASSWORD is x", "the API key", "a Token here", "passing by", "keyboard")]),
        ("prepare_for_ai blocks secrets and redacts the rest", True, lambda n: [n["prepare_for_ai"](t) for t in ("token abc for x@y.org", "mail x@y.org", "password: 9", "plain text")]),
    ]


_C7 = ["REQ-1042 | ETC-01 | 3 | O-ring | high", "  REQ-7|DEP-02|12| Gloves |NORMAL ", "", "REQ-9 | DEP-02 | 0 | wipes | low",
       "REQ-10 | DEP-02 | two | wipes | low", "REQ10 | ETC-01 | 1 | wipes | low", "REQ-11 | ETC-01 | 5 | wipes | soon",
       "REQ-12 |  | 5 | wipes | low", "REQ-13 | ETC-01 | 5 | wipes", "REQ-20 | LIT-03 | 2 | Lamp | high",
       "REQ-31 | LIT-03 | 9 | lamp | low", "REQ-8 | INS-01 | 9 | gloves | high", "   ", "REQ-44 | INS-01 | 4 | filter | normal",
       "REQ-2 | ETC-01 | 4 | Filter | low", "REQ-55 | ETC-01 | -1 | filter | low", "REQ-61 | ETC-01 | 3 | swabs | high"]


def _lab7():
    good = lambda n: n["load_requests"](list(_C7))[0]
    return [
        ("parse_line reads good lines and rejects bad ones", True, lambda n: [n["parse_line"](x) for x in _C7 if x.strip()]),
        ("load_requests reports bad line numbers", True, lambda n: [list(n["load_requests"](list(_C7))[1]), len(good(n))]),
        ("total_by_part", True, lambda n: n["total_by_part"](good(n))),
        ("work_queue follows your change", True, lambda n: list(n["work_queue"](good(n)))),
        ("summary", True, lambda n: n["summary"](good(n)).strip()),
    ]


# Final project: new requests. Every sentence uses a word from the keyword guide, or none (unsure).
_P_TEXT = [
    "Smoke near the LIT-03 stage", "A leak under the chemical cabinet", "Fire alarm light is on by DEP-02", "Sparks from the plug",
    "I got a burn on my hand", "Gas detector is chirping",
    "Pump stops after a minute", "Vacuum is lost when the valve opens", "Pressure climbs slowly", "The gauge needle sticks",
    "Heat lamp will not switch off", "Temperature is unstable", "Chiller is noisy", "Cooling plate is warm",
    "Screen shows nothing", "Cannot log in this morning", "Software update failed", "The recipe is gone", "Error 55 on start",
    "Order more beakers", "We are out of tape", "Restock the face masks", "A spare belt is needed",
    "Something feels strange today", "Please come and look", "The chair is broken", "Can someone help me",
]
_P_LABEL = ["safety"] * 6 + ["vacuum"] * 4 + ["temperature"] * 4 + ["software"] * 5 + ["supplies"] * 4 + ["unsure"] * 4
_P_CATS = {"safety", "vacuum", "temperature", "software", "supplies", "unsure"}
_P_PRIVATE = ["Smoke, call 937-555-0188 now.", "Order gloves for pat@fab.example.com", "Screen frozen, badge EMP-5521.", "odd noise"]


def _p_function():
    out = lambda n: [n["classify"](t) for t in _P_TEXT]
    return [
        ("classify returns only the allowed categories", True, lambda n: all(c in _P_CATS for c in out(n))),
        ("classify is right for at least 8 in 10 new requests", True, lambda n: sum(a == b for a, b in zip(out(n), _P_LABEL)) >= 0.8 * len(_P_LABEL)),
        ("an empty request is unsure", True, lambda n: n["classify"]("")),
        ("process returns one dictionary per request, in order", True, lambda n: [sorted(d) for d in n["process"](list(_P_PRIVATE))]),
    ]


def _p_testing():
    pairs = [("aa", "x"), ("bb", "y"), ("cc", "x"), ("dd", "y"), ("ee", "x")]

    def ev(n):
        acc, wrong = n["evaluate"](list(pairs), lambda t: "x")
        return [_num(acc), list(wrong)]

    def shape(n):
        t = n["MY_TESTS"]
        labels = [c for _, c in t]
        return [len(t) >= 10, len({a.strip().lower() for a, _ in t}) == len(t), labels.count("safety") >= 2,
                labels.count("unsure") >= 1, all(c in _P_CATS for c in labels), all(len(a.split()) >= 2 for a, _ in t)]

    return [
        ("evaluate returns the accuracy and the wrong texts", True, ev),
        ("MY_TESTS has at least 10 different cases, with safety and unsure cases", True, shape),
        ("your classifier passes at least 8 in 10 of your own tests", True, lambda n: sum(n["classify"](a) == c for a, c in n["MY_TESTS"]) >= 0.8 * len(n["MY_TESTS"])),
    ]


def _p_safety():
    return [
        ("every safety request is recognised", True, lambda n: [n["classify"](t) for t in _P_TEXT[:6]]),
        ("safety and unsure requests go to a supervisor", True, lambda n: [n["route"](t) for t in _P_TEXT[:6] + _P_TEXT[-4:]]),
        ("other requests go to the queue", True, lambda n: [n["route"](t) for t in ("Pump is loud", "Order tape", "Heater is cold")]),
        ("private data is removed before anything is stored", True, lambda n: [d["request"] for d in n["process"](list(_P_PRIVATE))]),
    ]


LABS = {"2.1": _lab2_1, "2.2": _lab2_2, "2.3": _lab2_3, "2.4": _lab2_4, "3.1": _lab3_1, "3.2": _lab3_2,
        "4.1": _lab4_1, "4.2": _lab4_2, "5.1": _lab5_1, "5.2": _lab5_2, "7": _lab7,
        "project-function": _p_function, "project-testing": _p_testing, "project-safety": _p_safety}


# ---------------------------------------------------------------- running

def _expected(lab, i, variant):
    e = EXPECTED[lab][i]
    return e[variant] if isinstance(e, list) else e


def _run(lab, ns):
    out = []
    for name, essential, fn in LABS[lab]():
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                value = fn(ns)
            out.append((name, essential, _canon(value), ""))
        except NameError as ex:
            out.append((name, essential, None, f"{ex}. Run the cell that defines it."))
        except BaseException as ex:  # the message helps the learner find the fault
            out.append((name, essential, None, f"{type(ex).__name__}: {ex}"))
    return out


def _code(lab, key, values):
    text = f"{lab}|{int(key)}|{values!r}"
    return int(hashlib.sha256(text.encode()).hexdigest(), 16) % 900000 + 100000


def check(lab, ns, key=0):
    """Check the functions of one lab. Give key to get the verification code."""
    variant = key % 3 if isinstance(key, int) and key else _VARIANT[0]
    if lab == "7":
        _VARIANT[0] = variant
    results = _run(lab, ns)
    if "matplotlib.pyplot" in sys.modules:  # close the figures the checks drew
        sys.modules["matplotlib.pyplot"].close("all")
    passed, essential_ok, values = 0, True, []
    for i, (name, essential, value, problem) in enumerate(results):
        ok = not problem and _sig(value) == _expected(lab, i, variant)
        passed += ok
        print(("PASS  " if ok else "FAIL  ") + name + ("" if ok or not problem else f"  ({problem[:160]})"))
        if essential:
            essential_ok = essential_ok and ok
            values.append(value)
    total = len(results)
    print(f"\n{passed} of {total} checks passed.")
    if not (essential_ok and passed >= 0.8 * total):
        print("Not passed yet. Fix the FAIL lines, run your cells again, then run this check again.")
        return
    if not (isinstance(key, int) and 100 <= key <= 999):
        print("Passed. Now open the Canvas lab check, copy your KEY into the KEY line, and run this cell again.")
        return
    print(f"Passed.\n\nVerification code for KEY {key}:  {_code(lab, key, values)}")


# ---------------------------------------------------------------- Lab 1 (Git)

_GENERIC = {"update", "updated", "changes", "fix", "final", "test", "commit"}


def _git_report(paths, messages, key):
    firsts = [m.strip().splitlines()[0].strip() for m in messages if m.strip()]
    own = [m for m in firsts if m.lower() != "initial commit"]
    described = {m for m in own if len(m.split()) >= 3 and m.lower().rstrip(".") not in _GENERIC}
    checks = [("README.md exists", "README.md" in paths),
              ("module1-git/notes.txt exists", "module1-git/notes.txt" in paths),
              ("at least 3 commits of your own", len(own) >= 3),
              ("at least 3 different messages of three words or more", len(described) >= 3)]
    for name, ok in checks:
        print(("PASS  " if ok else "FAIL  ") + name)
    if not all(ok for _, ok in checks):
        print("\nNot passed yet. Fix the FAIL lines in your repository, then run this check again.")
    elif not (isinstance(key, int) and 100 <= key <= 999):
        print("\nPassed. Now copy the KEY from your Canvas lab check into the KEY line and run again.")
    else:
        print(f"\nPassed.\n\nVerification code for KEY {key}:  {_code('1', key, 'git')}")


async def check_repo(repo, key=0):
    """Check a PUBLIC GitHub repository, written as 'your-name/ai-level1'."""
    from pyodide.http import pyfetch
    repo = repo.strip().removeprefix("https://github.com/").strip("/").removesuffix(".git")
    if repo.count("/") != 1:
        print("Write the repository as your-name/ai-level1")
        return

    async def get(path):
        r = await pyfetch("https://api.github.com/repos/" + repo + path)
        if r.status == 404:
            raise LookupError("GitHub does not show this repository. Check the name. A private repository cannot be read: use the second method below.")
        if r.status in (403, 429):
            raise LookupError("GitHub limits how often this can be asked. Wait an hour, or use the second method below.")
        if r.status != 200:
            raise LookupError(f"GitHub answered with status {r.status}. Try again later.")
        return await r.json()

    try:
        tree = await get("/git/trees/HEAD?recursive=1")
        commits = await get("/commits?per_page=100")
    except LookupError as ex:
        print(ex)
        return
    _git_report({t["path"] for t in tree["tree"]}, [c["commit"]["message"] for c in commits], key)


def check_listing(files, messages, key=0):
    """For a private repository: paste your file paths and commit messages, one per line."""
    _git_report({f.strip().lstrip("./") for f in files.splitlines() if f.strip()},
                [m for m in messages.splitlines() if m.strip()], key)
