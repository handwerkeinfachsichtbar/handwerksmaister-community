#!/usr/bin/env python3
"""Build der Datenbasis handwerksmAIster-Community.

Liest alle Dateien mit Datenkopf, prüft die Verknüpfungen und erzeugt den
Ordner ausgabe/. Ist in werkstatt/config.json website_pfad gesetzt, kommt der
Betriebscheck zusätzlich nach public/betriebscheck/ der Website. Braucht nur Python 3.9 oder neuer, keine Zusatzpakete.

Aufruf im Ordner der Datenbasis:
    python3 werkstatt/build.py
    python3 werkstatt/build.py --cm /Pfad/zum/handwerksmaister-community-manager
"""
import csv
import datetime
import io
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "ausgabe")
TODAY = datetime.date.today()
DIRS = {
    "prozess": "10-prozesse",
    "methode": "20-methoden",
    "grundlage": "30-grundlagen",
    "techdemo": "35-tech-demos",
    "material": "40-material",
    "pfad": "50-pfade-ketten",
    "werkzeug": "70-werkzeuge",
    "quelle": "80-quellen",
}
MARKER = re.compile(r"\[(FEHLT|PRÜFEN)[^\]]*\]")
ID_RE = re.compile(r"[GMVBPX]-\d\d|GL\d")
OPEN_STATES = ("freigegeben", "veroeffentlicht")

errors = []
hints = []


# ---------------------------------------------------------------- lesen
def scalar(v):
    v = v.strip()
    if v == "":
        return ""
    try:
        return json.loads(v)
    except ValueError:
        pass
    if v.startswith("[") and v.endswith("]"):
        inner = v[1:-1].strip()
        return [scalar(x) for x in inner.split(",")] if inner else []
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "'\"":
        return v[1:-1].replace("''", "'")
    return v


def read_md(path):
    with open(path, encoding="utf-8") as f:
        txt = f.read()
    if not txt.startswith("---"):
        return {}, txt
    lines = txt.split("\n")
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        errors.append("%s hat keinen geschlossenen Datenkopf." % rel(path))
        return {}, txt
    fm = {}
    key = None
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = re.match(r"^\s+-\s*(.*)$", line)
        if m and key is not None:
            if not isinstance(fm.get(key), list):
                fm[key] = []
            fm[key].append(scalar(m.group(1)))
            continue
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            key = k.strip()
            fm[key] = scalar(v) if v.strip() else []
    for k, v in list(fm.items()):
        if v == []:
            fm[k] = [] if k in LIST_KEYS else ""
    return fm, "\n".join(lines[end + 1:])


LIST_KEYS = {"sekundaere_bereiche", "methoden", "grundlagen", "braucht", "material", "tech_demos",
             "werkzeuge", "quellen", "lernpfade", "fuer_prozesse", "eingang", "folge"}


def rel(path):
    return os.path.relpath(path, ROOT)


def lst(v):
    if isinstance(v, list):
        return [str(x) for x in v if str(x).strip()]
    if v in ("", None):
        return []
    return [x.strip() for x in str(v).split(",") if x.strip()]


def load():
    data = {k: {} for k in DIRS}
    for typ, d in DIRS.items():
        folder = os.path.join(ROOT, d)
        if not os.path.isdir(folder):
            errors.append("Ordner %s fehlt." % d)
            continue
        for name in sorted(os.listdir(folder)):
            if not name.endswith(".md"):
                continue
            path = os.path.join(folder, name)
            fm, body = read_md(path)
            t = fm.get("typ", typ)
            if typ == "pfad" and t == "kette":
                t = "kette"
            fid = str(fm.get("id") or name[:-3])
            if fid != name[:-3]:
                errors.append("%s: id %s passt nicht zum Dateinamen." % (rel(path), fid))
            fm["_body"] = body
            fm["_path"] = rel(path)
            bucket = "kette" if t == "kette" else typ
            data.setdefault(bucket, {})[fid] = fm
    return data


def pfad_order(body):
    order, cur = [], None
    for line in body.split("\n"):
        if line.startswith("## "):
            cur = [line[3:].strip(), []]
            order.append(cur)
        elif cur is not None and line.lstrip().startswith("- "):
            m = ID_RE.search(line)
            if m and line.lstrip()[2:].startswith(m.group(0)):
                cur[1].append(m.group(0))
    return order


# ---------------------------------------------------------------- prüfen
def validate(d, stamm):
    P, MT, GL, TD = d["prozess"], d["methode"], d["grundlage"], d["techdemo"]
    MA, WZ, Q = d["material"], d["werkzeug"], d["quelle"]
    status_ok = set(stamm["status"].keys())
    for pid, p in P.items():
        where = p["_path"]
        if p.get("status") not in status_ok:
            errors.append("%s: Status %s ist unbekannt." % (where, p.get("status")))
        if p.get("bereich") not in stamm["bereiche"]:
            errors.append("%s: Bereich %s ist unbekannt." % (where, p.get("bereich")))
        for key, pool, label in (("methoden", MT, "Methode"), ("grundlagen", GL, "Grundlage"),
                                 ("material", MA, "Material"), ("tech_demos", TD, "Tech-Demo"),
                                 ("werkzeuge", WZ, "Werkzeug"), ("quellen", Q, "Quelle")):
            for x in lst(p.get(key)):
                if x not in pool:
                    errors.append("%s: %s %s gibt es nicht." % (where, label, x))
        for x in lst(p.get("braucht")):
            if x not in P and x not in GL:
                errors.append("%s: braucht %s, das gibt es nicht." % (where, x))
        par = p.get("elternkarte") or ""
        if par and par not in P:
            errors.append("%s: Elternkarte %s gibt es nicht." % (where, par))
        if p.get("status") in ("teilprozess", "variante", "zusammengefuehrt", "methode") and not par:
            errors.append("%s: Status %s braucht eine Elternkarte." % (where, p.get("status")))
        for x in lst(p.get("lernpfade")):
            if x not in stamm["pfade"]:
                errors.append("%s: Lernpfad %s ist unbekannt." % (where, x))
        if p.get("freigabe") not in stamm["freigabe"]:
            errors.append("%s: Freigabe %s ist unbekannt." % (where, p.get("freigabe")))
    used = set()
    for p in P.values():
        used.update(lst(p.get("material")))
    for mid, m in MA.items():
        if m.get("erste_karte") and m["erste_karte"] not in P:
            errors.append("%s: erste_karte %s gibt es nicht." % (m["_path"], m["erste_karte"]))
        if mid not in used:
            hints.append("%s wird von keiner Karte genutzt." % mid)
    for tid, t in TD.items():
        if t.get("werkzeug") and t["werkzeug"] not in WZ:
            errors.append("%s: Werkzeug %s gibt es nicht." % (t["_path"], t["werkzeug"]))
    for kid, k in d.get("kette", {}).items():
        for x in lst(k.get("eingang")) + lst(k.get("folge")) + lst(k.get("knoten")):
            if x not in P:
                errors.append("%s: %s gibt es nicht." % (k["_path"], x))
    for fid, f in d["pfad"].items():
        for ordner, ids in pfad_order(f["_body"]):
            for x in ids:
                if x not in P and x not in GL:
                    errors.append("%s: %s im Ordner %s gibt es nicht." % (f["_path"], x, ordner))


# ---------------------------------------------------------------- hilfen
def num(v):
    try:
        return ("%g" % float(v)).replace(".", ",")
    except (TypeError, ValueError):
        return str(v)


def as_date(v):
    try:
        return datetime.date.fromisoformat(str(v)[:10])
    except ValueError:
        return None


def is_online(e):
    return e.get("freigabe") == "veroeffentlicht" or bool(str(e.get("skool_url") or "").strip())


def name_of(d, x):
    for bucket in ("prozess", "grundlage", "methode", "techdemo", "material", "werkzeug", "quelle"):
        if x in d[bucket]:
            e = d[bucket][x]
            return e.get("kartenname") or e.get("name") or e.get("titel") or x
    return x


# ---------------------------------------------------------------- ausgaben
def cm_rows(d, stamm, rev):
    P, MT, MA = d["prozess"], d["methode"], d["material"]
    rows = []
    for pid in sorted(P):
        p = P[pid]
        st = p.get("status")
        z = p.get("zielstufe")
        if z == 0 or z == "0":
            zt = "bewusst ohne KI"
        elif str(z) in stamm["reifegrad"]:
            zt = "Stufe %s %s" % (z, stamm["reifegrad"][str(z)]["name"])
        elif z == "C":
            zt = "Community-Service"
        else:
            zt = str(z)
        kurs, ordner = str(p.get("skool_kurs") or ""), p.get("skool_ordner") or ""
        if st in ("teilprozess", "variante", "zusammengefuehrt", "methode"):
            ort = "Abschnitt in Aufgabe %s" % p.get("elternkarte")
        elif kurs:
            ort = "Kurs %s %s, %s%s" % (kurs, stamm["kurse"].get(kurs, ""), "Ordner " if st == "eigene-karte" else "", ordner)
        else:
            ort = ""
        meth = lst(p.get("methoden"))
        mats = [MA[m] for m in lst(p.get("material")) if m in MA]
        w = p.get("welle")
        b = stamm["bereiche"].get(p.get("bereich"), {})
        rows.append({
            "id": pid,
            "titel_analyse": p.get("titel_analyse", ""),
            "kartenname": p.get("kartenname", ""),
            "status": stamm["status"].get(st, {}).get("name", st),
            "elternkarte": p.get("elternkarte", ""),
            "teilprozesse_varianten": ", ".join(rev["kinder"].get(pid, [])),
            "bereich": b.get("name", ""),
            "bereich_fuer_mitglieder": stamm["bereiche"].get(p.get("bereich_mitglieder"), b).get("name", ""),
            "sekundaere_bereiche": ", ".join(stamm["bereiche"].get(x, {}).get("name", x) for x in lst(p.get("sekundaere_bereiche"))),
            "prozessgruppe": stamm["gruppen"].get(b.get("gruppe"), ""),
            "methode_primaer": ("%s %s" % (meth[0], MT[meth[0]].get("name", ""))) if meth and meth[0] in MT else "",
            "methoden_sekundaer": ", ".join("%s %s" % (m, MT[m].get("name", "")) for m in meth[1:] if m in MT),
            "zielstufe": zt,
            "lernformat": stamm["lernformate"].get(str(p.get("lernformat")), ""),
            "lernpfade": ", ".join(stamm["pfade"].get(x, x) for x in lst(p.get("lernpfade"))),
            "ort_in_skool": ort,
            "mvp_relevanz": stamm["mvp"].get(str(p.get("mvp")), ""),
            "veroeffentlichung": ("Welle %s" % w) if str(w).strip() else "keine eigene",
            "datenschutz": stamm["datenschutzklassen"].get(str(p.get("datenschutzklasse")), ""),
            "grundlagen": ", ".join(lst(p.get("grundlagen"))),
            "methodenvideo": MT[meth[0]].get("video", "") if meth and meth[0] in MT else "",
            "tech_demos": ", ".join(lst(p.get("tech_demos"))),
            "braucht": ", ".join(lst(p.get("braucht"))),
            "voraussetzung_fuer": ", ".join(rev["fuer"].get(pid, [])),
            "prompts": "; ".join(m.get("titel", "") for m in mats if m.get("art") == "prompt"),
            "vorlagen_checklisten": "; ".join(m.get("titel", "") for m in mats if m.get("art") != "prompt"),
            "werkzeuge": p.get("werkzeuge_hinweis", ""),
            "ausgangslage": p.get("ausgangslage", ""),
            "ausloeser": p.get("ausloeser", ""),
            "haeufigkeit": p.get("haeufigkeit", ""),
            "eingangsdaten": p.get("eingangsdaten", ""),
            "ergebnis": p.get("ergebnis", ""),
            "kontrolle_mensch": p.get("kontrolle_mensch", ""),
            "datenschutz_hinweis": p.get("datenschutz_hinweis", ""),
            "warum_wichtig": p.get("warum_wichtig", ""),
            "grad_phase1": p.get("grad_phase1", ""),
            "art": p.get("art", ""),
            "zeit_heute_h_monat": p.get("zeit_heute_h_monat", ""),
            "ersparnis_h_monat": p.get("ersparnis_h_monat", ""),
            "komplexitaet_1_3": p.get("komplexitaet", ""),
            "einrichtung_1_3": p.get("einrichtung", ""),
            "wartung_1_3": p.get("wartung", ""),
            "nutzen_1_5": p.get("nutzen", ""),
            "prioritaet_phase1": p.get("prioritaet", ""),
            "hinweis": p.get("hinweis", ""),
            "freigabe": p.get("freigabe", ""),
            "version": p.get("version", ""),
            "geaendert": str(p.get("geaendert", "")),
            "skool_url": p.get("skool_url", ""),
            "online": is_online(p),
            "material_ids": ", ".join(lst(p.get("material"))),
            "werkzeug_ids": ", ".join(lst(p.get("werkzeuge"))),
            "quellen": ", ".join(lst(p.get("quellen"))),
        })
    return rows


def karten_index(d, stamm, rows):
    P = d["prozess"]
    by = {r["id"]: r for r in rows}
    cards = [pid for pid, p in P.items() if p.get("status") == "eigene-karte"]
    md = ["# Karten-Index", "",
          "Alle %d eigenen Prozesskarten mit Ort in Skool. Teilprozesse und Varianten stehen bei ihrer Elternkarte. "
          "Erzeugt am %s aus der Datenbasis, nicht von Hand ändern." % (len(cards), TODAY.isoformat()), ""]
    done = set()
    for pk in ("S", "K", "B", "P"):
        f = d["pfad"].get("PFAD-" + pk)
        if not f:
            continue
        kurs = str(f.get("kurs") or "")
        md += ["## Kurs %s %s" % (kurs, stamm["kurse"].get(kurs, "")), ""]
        order = pfad_order(f["_body"])
        known = [o[0] for o in order]
        groups = [(o[0], [x for x in o[1] if x in P and P[x].get("status") == "eigene-karte"
                          and str(P[x].get("skool_kurs")) == kurs and P[x].get("skool_ordner") == o[0]]) for o in order]
        extra = [x for x in cards if str(P[x].get("skool_kurs")) == kurs and P[x].get("skool_ordner") not in known]
        if extra:
            groups.append(("Weitere", extra))
        for ordner, ids in groups:
            if not ids:
                continue
            md += ["### " + ordner, ""]
            for x in ids:
                r = by[x]
                done.add(x)
                mat = "; ".join(v for v in (r["prompts"], r["vorlagen_checklisten"]) if v)
                md.append("- **%s %s** (%s, %s, %s, %s, %s)%s.%s" % (
                    x, r["kartenname"], r["lernformat"], r["zielstufe"], r["mvp_relevanz"], r["veroeffentlichung"],
                    "online" if r["online"] else r["freigabe"],
                    (". Enthält " + r["teilprozesse_varianten"]) if r["teilprozesse_varianten"] else "",
                    (" Material: " + mat) if mat else ""))
            md.append("")
    rest = [x for x in cards if x not in done]
    if rest:
        md += ["## Ohne Ort in Skool", ""] + ["- %s %s" % (x, by[x]["kartenname"]) for x in rest] + [""]
    md += ["## Nicht als eigene Karte", ""]
    for r in rows:
        if r["status"] != "Eigene Karte":
            md.append("- %s %s: %s%s. %s" % (r["id"], r["titel_analyse"], r["status"],
                                              (" in " + r["elternkarte"]) if r["elternkarte"] else "", r["hinweis"]))
    return "\n".join(md) + "\n"


def generated_sections(d, stamm, p):
    P, GL, MT, TD, MA, WZ = d["prozess"], d["grundlage"], d["methode"], d["techdemo"], d["material"], d["werkzeug"]
    need = []
    for x in lst(p.get("braucht")):
        st = P.get(x, {}).get("status")
        if x in GL or st == "grundlage":
            need.append("Grundlage %s %s" % (x, name_of(d, x)))
        elif st == "eigene-karte":
            need.append("Aufgabe %s %s" % (x, name_of(d, x)))
        else:
            need.append("Abschnitt %s %s in Aufgabe %s" % (x, name_of(d, x), P.get(x, {}).get("elternkarte", "")))
    tools = [WZ[t].get("name", t) for t in lst(p.get("werkzeuge")) if t in WZ]
    k = str(p.get("datenschutzklasse"))
    gls = ["%s %s" % (g, GL[g].get("name", "")) for g in lst(p.get("grundlagen")) if g in GL]
    du = []
    if need:
        du.append("- Vorher erledigt sein sollte " + "; ".join(need) + ".")
    if gls:
        du.append("- Die Grundlagen dazu sind " + "; ".join(gls) + ".")
    if tools:
        du.append("- Du arbeitest mit " + ", ".join(tools) + ".")
    du.append("- Datenschutz " + stamm["datenschutzklassen"].get(k, "Klasse " + k) + ".")
    if k == "3":
        du.append("- Ohne Team-Tarif nimmst du die Vorlagen-Variante, dann kommen keine Kundendaten in die KI.")
    mat = []
    for m in lst(p.get("material")):
        if m in MA:
            mat.append("- %s %s (%s)" % (m, MA[m].get("titel", ""), MA[m].get("art", "")))
    meth = lst(p.get("methoden"))
    if meth and meth[0] in MT:
        mat.append("- Methodenvideo %s zur Methode %s %s" % (MT[meth[0]].get("video", ""), meth[0], MT[meth[0]].get("name", "")))
    for t in lst(p.get("tech_demos")):
        if t in TD:
            mat.append("- Tech-Demo %s %s" % (t, TD[t].get("name", "")))
    lvl = {1: "gering", 2: "mittel", 3: "hoch", "1": "gering", "2": "mittel", "3": "hoch"}
    wi = ("Einrichtung %s, Pflege %s. Laut Prozessanalyse kostet die Aufgabe heute rund %s Stunden im Monat, "
          "geschätzt lassen sich davon rund %s Stunden sparen. Das ist eine Schätzung und kein Versprechen."
          % (lvl.get(p.get("einrichtung"), "offen"), lvl.get(p.get("wartung"), "offen"),
             num(p.get("zeit_heute_h_monat")), num(p.get("ersparnis_h_monat"))))
    return {"du-brauchst": "\n".join(du), "material": "\n".join(mat) or "Kein eigenes Material.", "wirtschaftlichkeit": wi}


def skool_export(d, stamm):
    P, MA = d["prozess"], d["material"]
    base = os.path.join(OUT, "skool")
    exported, blocked = [], []
    for pid, p in sorted(P.items()):
        if p.get("status") != "eigene-karte" or p.get("freigabe") not in OPEN_STATES:
            continue
        body = p["_body"]
        mats = [MA[m] for m in lst(p.get("material")) if m in MA]
        open_marks = MARKER.findall(body) + [m["id"] for m in mats if MARKER.search(m["_body"])]
        if open_marks:
            blocked.append(pid)
            continue
        gen = generated_sections(d, stamm, p)
        for key, txt in gen.items():
            body = body.replace("<!-- auto:%s -->" % key, txt)
        body = re.sub(r"<!--.*?-->", "", body, flags=re.S).strip() + "\n"
        folder = os.path.join(base, pid)
        os.makedirs(os.path.join(folder, "material"), exist_ok=True)
        with open(os.path.join(folder, "seite.md"), "w", encoding="utf-8") as f:
            f.write(body)
        for m in mats:
            fn = "%s %s.md" % (m["id"], re.sub(r"[\\/:*?\"<>|]", "", str(m.get("titel", ""))))
            with open(os.path.join(folder, "material", fn), "w", encoding="utf-8") as f:
                f.write(m["_body"].strip() + "\n")
        exported.append(pid)
    return exported, blocked


def pruefliste(d, blocked):
    out = ["# Prüfliste", "", "Erzeugt am %s. Was hier steht, arbeitet die Werkstatt mit dem Skill pruefliste ab." % TODAY.isoformat(), ""]
    P, TD, WZ = d["prozess"], d["techdemo"], d["werkzeug"]
    sec = []
    for wid, w in sorted(WZ.items()):
        if str(w.get("pruefen", "nein")).strip().lower() not in ("nein", "", "false"):
            tds = [t for t, x in TD.items() if x.get("werkzeug") == wid]
            direct = [p for p, x in P.items() if wid in lst(x.get("werkzeuge"))]
            only_ref = [p for p, x in P.items() if p not in direct and set(lst(x.get("tech_demos"))) & set(tds)]
            sec.append("- **Werkzeug %s** (%s). Tech-Demos neu prüfen %s. Karten mit eigenem Ablauf prüfen %s. Karten, die nur auf die Demo verweisen %s."
                       % (w.get("name", wid), w.get("pruefen"), ", ".join(tds) or "keine", ", ".join(direct) or "keine", ", ".join(only_ref) or "keine"))
    if sec:
        out += ["## Werkzeuge haben sich geändert", ""] + sec + [""]
    flag, due, marks, nodate = [], [], [], []
    for bucket in ("prozess", "methode", "grundlage", "techdemo", "material", "quelle"):
        for eid, e in sorted(d[bucket].items()):
            pr = str(e.get("pruefen", "nein")).strip()
            if pr.lower() not in ("nein", "", "false"):
                flag.append("- %s %s. Grund %s" % (eid, name_of(d, eid), pr))
            nd = as_date(e.get("naechste_pruefung", ""))
            if nd and nd <= TODAY:
                due.append("- %s %s, fällig seit %s" % (eid, name_of(d, eid), nd.isoformat()))
            if e.get("freigabe") in OPEN_STATES and MARKER.search(e.get("_body", "")):
                marks.append("- %s %s ist %s, enthält aber noch [FEHLT] oder [PRÜFEN]" % (eid, name_of(d, eid), e.get("freigabe")))
            if e.get("freigabe") == "veroeffentlicht" and not nd:
                nodate.append("- %s %s hat kein Prüfdatum" % (eid, name_of(d, eid)))
    for title, items in (("Zur Prüfung markiert", flag), ("Prüfdatum erreicht", due),
                         ("Freigegeben mit offenen Markern", marks), ("Veröffentlicht ohne Prüfdatum", nodate)):
        if items:
            out += ["## " + title, ""] + items + [""]
    if blocked:
        out += ["## Nicht exportiert", "", "Diese Karten sind freigegeben, haben aber offene Marker im Text oder im Material.", ""]
        out += ["- %s %s" % (x, name_of(d, x)) for x in blocked] + [""]
    if len(out) == 4:
        out.append("Nichts offen.")
    return "\n".join(out) + "\n"


def was_ist_neu(d):
    items = []
    for bucket in ("prozess", "methode", "grundlage", "techdemo", "material"):
        for eid, e in d[bucket].items():
            g = as_date(e.get("geaendert", ""))
            if e.get("freigabe") == "veroeffentlicht" and g and (TODAY - g).days <= 90:
                items.append((g, eid, name_of(d, eid), e.get("version", ""), e.get("aenderung", "")))
    items.sort(reverse=True)
    out = ["# Was ist neu", "", "Änderungen der letzten 90 Tage, neueste zuerst. Für Kurs 07 in Skool.", ""]
    out += ["- %s %s %s, Version %s. %s" % (g.strftime("%d.%m.%Y"), i, n, v, a) for g, i, n, v, a in items] or ["Noch nichts veröffentlicht."]
    return "\n".join(out) + "\n"


def betriebscheck(d, stamm, cfg):
    tpl = os.path.join(ROOT, "werkstatt", "betriebscheck-vorlage.html")
    if not os.path.exists(tpl):
        return
    P = d["prozess"]
    karten = []
    for pid, p in sorted(P.items()):
        if p.get("status") != "eigene-karte":
            continue
        kurs = str(p.get("skool_kurs") or "")
        karten.append({
            "id": pid, "name": p.get("kartenname", ""),
            "kurs": ("%s %s" % (kurs, stamm["kurse"].get(kurs, ""))).strip(),
            "ordner": p.get("skool_ordner", ""), "format": str(p.get("lernformat", "")),
            "einrichtung": p.get("einrichtung"), "dsk": p.get("datenschutzklasse"),
            "regel": p.get("art") == "regelbasiert", "welle": p.get("welle"), "online": is_online(p)})
    daten = {
        "karten": karten,
        "grundlagen": {g: e.get("name", "") for g, e in d["grundlage"].items()},
        "vorschau": not any(k["online"] for k in karten),
        "skool": cfg.get("skool_link", ""), "impressum": cfg.get("impressum_link", ""),
        "datenschutz": cfg.get("datenschutz_link", ""), "stand": TODAY.isoformat()}
    with open(tpl, encoding="utf-8") as f:
        html = f.read()
    html = html.replace("/*KARTEN*/", "const DATEN=" + json.dumps(daten, ensure_ascii=False) + ";")
    os.makedirs(os.path.join(OUT, "betriebscheck"), exist_ok=True)
    write(os.path.join("betriebscheck", "index.html"), html)


def write(name, txt):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(txt)


def main():
    args = sys.argv[1:]
    cm = None
    if "--cm" in args:
        i = args.index("--cm")
        cm = args[i + 1] if i + 1 < len(args) else None
    cfg_path = os.path.join(ROOT, "werkstatt", "config.json")
    cfg = {}
    if os.path.exists(cfg_path):
        with open(cfg_path, encoding="utf-8") as f:
            cfg = json.load(f)
    if cm is None:
        cm = (cfg.get("community_manager_pfad") or "").strip() or None
    with open(os.path.join(ROOT, "00-system", "stammdaten.json"), encoding="utf-8") as f:
        stamm = json.load(f)
    d = load()
    validate(d, stamm)
    P = d["prozess"]
    rev = {"kinder": {}, "fuer": {}}
    for pid, p in sorted(P.items()):
        if p.get("elternkarte"):
            rev["kinder"].setdefault(p["elternkarte"], []).append(pid)
        for b in lst(p.get("braucht")):
            rev["fuer"].setdefault(b, []).append(pid)
    os.makedirs(OUT, exist_ok=True)
    if os.path.isdir(os.path.join(OUT, "skool")):
        shutil.rmtree(os.path.join(OUT, "skool"))
    rows = cm_rows(d, stamm, rev)
    write("prozesse.json", json.dumps(rows, ensure_ascii=False, indent=1))
    buf = io.StringIO()
    wr = csv.writer(buf, delimiter=";", quoting=csv.QUOTE_ALL, lineterminator="\r\n")
    wr.writerow(list(rows[0].keys()))
    for r in rows:
        wr.writerow([r[k] for k in rows[0].keys()])
    write("prozesse.csv", "﻿" + buf.getvalue())
    write("karten-index.md", karten_index(d, stamm, rows))
    exported, blocked = skool_export(d, stamm)
    write("pruefliste.md", pruefliste(d, blocked))
    write("was-ist-neu.md", was_ist_neu(d))
    cards = [{"id": pid, "name": p.get("kartenname", ""), "welle": p.get("welle", ""), "online": is_online(p)}
             for pid, p in sorted(P.items()) if p.get("status") == "eigene-karte"]
    write("betriebscheck-karten.json", json.dumps(cards, ensure_ascii=False, indent=1))
    betriebscheck(d, stamm, cfg)
    rep = ["# Fehler und Hinweise", "", "Erzeugt am %s." % TODAY.isoformat(), ""]
    rep += ["## Fehler", ""] + (["- " + e for e in errors] or ["Keine."]) + [""]
    rep += ["## Hinweise", ""] + (["- " + h for h in hints] or ["Keine."]) + [""]
    write("fehler.md", "\n".join(rep))
    if cm:
        target = os.path.join(os.path.expanduser(cm), "daten")
        if os.path.isdir(target):
            for n in ("prozesse.json", "prozesse.csv", "karten-index.md"):
                shutil.copy(os.path.join(OUT, n), os.path.join(target, n))
            print("Kopiert nach %s" % target)
        else:
            print("Ordner %s nicht gefunden, nichts kopiert." % target)
    web = (cfg.get("website_pfad") or "").strip()
    if web:
        ziel = os.path.join(os.path.expanduser(web), "public", "betriebscheck")
        if os.path.isdir(os.path.join(os.path.expanduser(web), "public")):
            os.makedirs(ziel, exist_ok=True)
            shutil.copy(os.path.join(OUT, "betriebscheck", "index.html"), os.path.join(ziel, "index.html"))
            print("Betriebscheck kopiert nach %s. Danach in der Website committen, damit er online geht." % ziel)
        else:
            print("Website-Ordner %s nicht gefunden, Betriebscheck nicht kopiert." % web)
    online = sum(1 for c in cards if c["online"])
    print("%d Prozesse, %d Karten, davon %d online. %d für Skool exportiert, %d blockiert." % (len(P), len(cards), online, len(exported), len(blocked)))
    print("%d Fehler, %d Hinweise. Details in ausgabe/fehler.md" % (len(errors), len(hints)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
