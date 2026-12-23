"""Channels of the nm001161 recordings vs the source-space description of the data (receipt).

python 2026-12-23_source-nodes-misc.py <nm001161 clone> <Europe PMC full-text XML of PMC12091838>

The XML is https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12091838/fullTextXML
Reads only the two paths given; prints text matches and counts, no signal values.
"""

import collections
import csv
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

DESIKAN_KILLIANY = {  # the 34 cortical labels per hemisphere
    "bankssts", "caudalanteriorcingulate", "caudalmiddlefrontal", "cuneus", "entorhinal", "frontalpole", "fusiform",
    "inferiorparietal", "inferiortemporal", "insula", "isthmuscingulate", "lateraloccipital", "lateralorbitofrontal",
    "lingual", "medialorbitofrontal", "middletemporal", "paracentral", "parahippocampal", "parsopercularis",
    "parsorbitalis", "parstriangularis", "pericalcarine", "postcentral", "posteriorcingulate", "precentral",
    "precuneus", "rostralanteriorcingulate", "rostralmiddlefrontal", "superiorfrontal", "superiorparietal",
    "superiortemporal", "supramarginal", "temporalpole", "transversetemporal",
}
clone, xml = Path(sys.argv[1]), Path(sys.argv[2])
head = subprocess.run(["git", "-C", str(clone), "rev-parse", "HEAD"], capture_output=True, text=True, check=True)
print("nm001161 HEAD:", head.stdout.strip())
print("PMC12091838 XML sha256:", hashlib.sha256(xml.read_bytes()).hexdigest())
text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", xml.read_text("utf8")))
for pattern in (r"[^.]*parcellated into 68 cortical nodes[^.]*\.", r"source-localized tracings .*?zenodo\.14967041"):
    print("paper:", re.search(pattern, text).group(0).strip())

channels = sorted(clone.glob("sub-*/eeg/*_channels.tsv"))
types, names, descriptions = collections.Counter(), collections.Counter(), collections.Counter()
for path in channels:
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    types.update(r["type"] for r in rows)
    names[frozenset(r["name"] for r in rows)] += 1
    descriptions.update("Desikan-Killiany cortical source node" in r["description"] for r in rows)
labels = {s + h for s in DESIKAN_KILLIANY for h in "LR"}
counts = collections.Counter(
    (j["EEGChannelCount"], j["MiscChannelCount"])
    for j in (json.loads(p.read_text("utf8")) for p in sorted(clone.glob("sub-*/eeg/*_eeg.json")))
)
print(f"\nchannels.tsv files: {len(channels)}; channel sets: {len(names)}, each the 68 Desikan-Killiany labels "
      f"(34 x L/R): {all(n == labels for n in names)}")
print(f"rows by type: {dict(types)}; rows whose description says 'Desikan-Killiany cortical source node': "
      f"{descriptions[True]} of {sum(descriptions.values())}")
print(f"*_eeg.json (EEGChannelCount, MiscChannelCount): {dict(counts)}")
