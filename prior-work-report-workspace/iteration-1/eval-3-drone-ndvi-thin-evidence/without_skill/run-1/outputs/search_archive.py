"""Prior-work search over the ProjectHub SQL dump (stdlib only, no DB server needed).

Usage: python search_archive.py [path/to/projecthub26maydump.sql]
Prints: corpus summary, concept keyword hits (title+abstract+tags), TF-IDF top matches.
"""
import math, re, sys
from collections import Counter, defaultdict

DUMP = sys.argv[1] if len(sys.argv) > 1 else r"D:\RAG\sql\projecthub26maydump.sql"
PROPOSAL = ("low-cost drones capture aerial images of paddy fields in the Terai, "
            "compute NDVI to spot crop stress early, and farmers get an SMS alert")

ESC = {"0": "\0", "n": "\n", "r": "\r", "t": "\t", "b": "\b", "Z": "\x1a"}
TOK = re.compile(r"\s*(?:'((?:[^'\\]|\\.|'')*)'|(NULL)|([-+0-9.eE]+)|([(),;]))", re.S)


def unescape(s):
    return re.sub(r"\\(.)", lambda m: ESC.get(m.group(1), m.group(1)), s, flags=re.S).replace("''", "'")


def load_tables(text):
    tables = {}
    for m in re.finditer(r"INSERT INTO `(\w+)` VALUES", text):
        rows, row, i = [], None, m.end()
        while True:
            t = TOK.match(text, i)
            if not t:
                raise ValueError(f"parse error in {m.group(1)} at {i}: {text[i:i+80]!r}")
            i = t.end()
            s, null, num, p = t.groups()
            if p == "(":
                row = []
            elif p == ")":
                rows.append(row)
            elif p == ";":
                break
            elif p == ",":
                pass
            elif null:
                row.append(None)
            elif num is not None:
                row.append(num)
            else:
                row.append(unescape(s))
        tables.setdefault(m.group(1), []).extend(rows)
    return tables


def build_projects(T):
    types = {r[0]: r[1] for r in T["project_types"]}
    years = {r[0]: r[1] for r in T["graduation_years"]}
    streams = {r[0]: r[1] for r in T["streams"]}
    authors = {r[0]: r for r in T["authors"]}
    tags = {r[0]: r[1].strip() for r in T["tags"]}
    p_auth, p_tags = defaultdict(list), defaultdict(list)
    for _, pid, aid in T["author_project"]:
        p_auth[pid].append(authors[aid])
    for _, tid, pid in T["project_tag"]:
        p_tags[pid].append(tags[tid])
    projects = []
    for r in T["projects"]:
        pid, title, slug, abstract, type_id, college, sem, dl, path, created, updated = r
        ys = sorted({years[a[5]] for a in p_auth[pid]})
        m = re.search(r"(20\d\d)", path)
        projects.append(dict(
            id=pid, title=title.strip(), abstract=abstract.strip(), type=types.get(type_id, type_id),
            semester=sem, path=path, created=created, tags=p_tags[pid],
            grad_years=ys, path_year=m.group(1) if m else None,
            streams=sorted({streams[a[6]] for a in p_auth[pid]}), n_authors=len(p_auth[pid])))
    return projects


# Concept groups for the proposal: platform, index/sensing, domain, region, alerting (+ adjacent tech).
CONCEPTS = {
    "aerial_platform": r"\bdrones?\b|\buavs?\b|unmanned|quadcopter|quadrotor|multirotor|multi-rotor|hexacopter|\baerial\b|aircraft|ardupilot|\bpx4\b|\bdji\b|airborne",
    "vegetation_index_remote_sensing": r"\bndvi\b|vegetation index|normali[sz]ed difference|multispectral|multi-spectral|hyperspectral|infrared|\bnir\b|remote sensing|remotely sensed|satellite|sentinel|landsat|\bmodis\b|spectral|orthomosaic|georeferenc|\bgis\b",
    "agriculture_crop": r"agricultur|\bcrops?\b|paddy|\brice\b|wheat|maize|\bfarm|harvest|\byield|\bplants?\b|\bleaf|leaves|\bsoil\b|irrigat|fertili[sz]er|pesticide|\bpests?\b|greenhouse|vegetable|agro|cultivat|chlorophyll|drought",
    "region_terai": r"terai|tarai|chitwan|jhapa|morang|sunsari|saptari|siraha|dhanusha|mahottari|sarlahi|rautahat|\bbara\b|parsa|nawalparasi|rupandehi|kapilvastu|\bdang\b|banke|bardiya|kailali|kanchanpur|madhesh|rural",
    "sms_alerting": r"\bsms\b|text message|short message|\bgsm\b|twilio|sparrow|notif|\balerts?\b|alerting|early warning|warning system",
    "iot_hardware_camera": r"\biot\b|internet of things|arduino|raspberry|esp8266|esp32|nodemcu|microcontroller|\bsensors?\b|\bcamera\b",
    "stress_disease_detection": r"\bstress\b|disease|blight|infect|health monitor|crop health|plant health|wilt|deficien",
}


def concept_hits(p):
    text = " ".join([p["title"], p["abstract"], " ".join(p["tags"])]).lower()
    return {c: sorted(set(m.group(0) for m in re.finditer(rx, text))) for c, rx in CONCEPTS.items()
            if re.search(rx, text)}


STOP = set("""a an the and or of to in on for with by from is are was were be been this that these those it its
as at into using use used based system project which can our we their they than then also such via not""".split())


def tokens(s):
    return [w for w in re.findall(r"[a-z][a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2]


def tfidf_rank(projects, query, k=25):
    docs = [tokens(" ".join([p["title"]] * 2 + [p["abstract"]] + p["tags"])) for p in projects]
    df = Counter(w for d in docs for w in set(d))
    n = len(docs)
    idf = {w: math.log((n + 1) / (c + 1)) + 1 for w, c in df.items()}

    def vec(ws):
        tf = Counter(ws)
        v = {w: (1 + math.log(c)) * idf.get(w, math.log(n + 1) + 1) for w, c in tf.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1
        return {w: x / norm for w, x in v.items()}

    q = vec(tokens(query))
    scored = [(sum(q.get(w, 0) * x for w, x in vec(d).items()), p) for d, p in zip(docs, projects)]
    return sorted(scored, key=lambda t: -t[0])[:k]


def year_of(p):
    return "/".join(map(str, p["grad_years"])) or p["path_year"] or "?"


def main():
    T = load_tables(open(DUMP, encoding="utf8").read())
    projects = build_projects(T)
    assert len(projects) == len(T["projects"]) and all(p["title"] for p in projects)

    print(f"== Corpus: {len(projects)} projects, {len(T['authors'])} authors, {len(T['tags'])} tags")
    print("   by graduation year:", sorted(Counter(year_of(p) for p in projects).items()))
    print("   by type:", Counter(p["type"] for p in projects).most_common())
    print("   by stream:", Counter("/".join(p["streams"]) or "?" for p in projects).most_common())

    hits = {p["id"]: concept_hits(p) for p in projects}
    for c in CONCEPTS:
        ids = [p for p in projects if c in hits[p["id"]]]
        print(f"\n== {c}: {len(ids)} projects")
        for p in ids:
            print(f"   [{p['id']}] ({year_of(p)}, {p['type']}) {p['title'][:90]}  <- {hits[p['id']][c]}")

    core = ["aerial_platform", "vegetation_index_remote_sensing", "agriculture_crop", "region_terai", "sms_alerting"]
    print("\n== Projects touching >=2 core concepts (platform/index/crop/region/SMS):")
    multi = sorted(((sum(c in hits[p["id"]] for c in core), p) for p in projects), key=lambda t: -t[0])
    for n_c, p in multi:
        if n_c >= 2:
            print(f"   {n_c} [{p['id']}] ({year_of(p)}) {p['title'][:80]}  <- {[c for c in core if c in hits[p['id']]]}")

    print("\n== TF-IDF cosine vs proposal (top 25):")
    for s, p in tfidf_rank(projects, PROPOSAL):
        print(f"   {s:.3f} [{p['id']}] ({year_of(p)}, {p['type']}) {p['title'][:90]}")


if __name__ == "__main__":
    main()
