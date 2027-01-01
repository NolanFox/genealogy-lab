"""Offline structure and exercise checks. Run python3 -B check.py."""
import csv
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def require(condition, what):
    if not condition:
        raise ValueError(what)


def dataset(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    require(rows and all(None not in row and None not in row.values() for row in rows), name)
    return rows


def main():
    subprocess.run([sys.executable, "-B", "manifest.py"], cwd=ROOT / "corpus", check=True)
    directory = (ROOT / "skills/README.md").read_text(encoding="utf-8")
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
    for path in skills:
        name = path.parent.name
        require(directory.count("](" + name + "/SKILL.md)") == 1, name)
        data = path.read_text(encoding="utf-8")
        require(data.startswith("---\nname: " + name + "\n") and "\ndescription: " in data, name)
    require(len(skills) > 0, "missing skills")
    for path in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\(([^)<\n]+)\)", path.read_text(encoding="utf-8")):
            if link.startswith(("https://", "#")):
                continue
            p = (path.parent / link.split("#")[0]).resolve()
            require(ROOT in p.parents and p.exists(), (path, link))
    catalog = dataset("corpus/catalog.tsv")
    require(len({x["snapshot_row"] for x in catalog}) == len(catalog), "duplicate catalog ID")
    require(all(x["extent"] == "metadata only" for x in catalog), "review extent")
    refs = dataset("finding-list.tsv")
    require(len({x["archive_reference"] for x in refs}) == len(refs), "duplicate locator")
    volumes = dataset("volumes.tsv")
    for v in volumes:
        require(int(v["pdf_pages"]) > 0 and v["catalog_url"].startswith("https://")
                and v["source_url"].startswith("https://"), v["catalog_ref"])
    differences = {r["village"]: int(r["present_women"]) - int(r["resident_women"])
                   for r in dataset("census.tsv")}
    require(differences.get("Podibna") == 1 and differences.get("Zelenyi Rog") == 0, "counts")
    readings = dataset("corpus/readings.tsv")
    require(all(r["literal"] and r["english"] and r["check"] for r in readings), "missing field")
    print(len(skills), "skills,", len(catalog), "catalog entries,", len(refs), "locators,",
          len(volumes), "volumes,", len(readings), "readings.")
    subprocess.run([sys.executable, "-B", "places.py"], cwd=ROOT / "corpus", check=True)
    subprocess.run([sys.executable, "-B", "-m", "unittest", "test_places"],
                   cwd=ROOT / "corpus", check=True)
    subprocess.run([sys.executable, "-B", "test_replay.py"], cwd=ROOT / "translation", check=True)
    subprocess.run([sys.executable, "-B", "build.py"],
                   cwd=ROOT / "corpus/relief-1893", check=True)
    subprocess.run([sys.executable, "-B", "build.py"],
                   cwd=ROOT / "corpus/buki-synagogue", check=True)
    subprocess.run([sys.executable, "-B", "build_search.py"], cwd=ROOT / "corpus", check=True)
    for skill in ("audit-numeric-register", "sample-agreements"):
        subprocess.run([sys.executable, "-B", "check.py"],
                       cwd=ROOT / "skills" / skill, check=True)
    subprocess.run([sys.executable, "-B", "paired.py", "--test"],
                   cwd=ROOT / "skills/handwriting-letterform-adjudication", check=True)
    for year in ("1808", "1875", "1893"):
        print(f"Checking {year} comparison", flush=True)
        subprocess.run([sys.executable, "-B", "check.py"],
                       cwd=ROOT / "corpus" / f"comparison-{year}", check=True)
    subprocess.run([sys.executable, "-B", "test_check.py"],
                   cwd=ROOT / "corpus/comparison-1893", check=True)
    subprocess.run([sys.executable, "-B", "-m", "unittest", "test_town"],
                   cwd=ROOT / "town", check=True)
    subprocess.run([sys.executable, "-B", "-m", "unittest", "replay"],
                   cwd=ROOT / "exercise", check=True)


if __name__ == "__main__":
    main()
