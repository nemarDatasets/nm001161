# The 68 channels are Desikan-Killiany source estimates, typed MISC

**Claim.** Every channel of the 75 recordings is one of the 68 Desikan-Killiany cortical source nodes (a depth-weighted minimum-norm source estimate), not an electrode signal, yet `main` types all 5100 channel rows `EEG` and counts them as `EEGChannelCount: 68`. This PR types them `MISC` and sets `EEGChannelCount: 0`, `MiscChannelCount: 68`.

**Source.**
- Pedapati et al. 2025, PLOS ONE, doi:10.1371/journal.pone.0306157 (PMC12091838), full text from Europe PMC (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12091838/fullTextXML`, saved 2026-12-23, sha256 4fc8e710fe47cf69f75015d1bb338a401d6d6790e01ab6443a4b3c75dcba5888): its Methods describe the parcellation into 68 nodes, and its Data Availability statement names the Zenodo deposit this dataset was converted from (`SourceDatasets`) as the source-localized tracings.
- nm001161 `main`: 62cc70884369babef2983d77f86c9f38025872c5, every `sub-*/eeg/*_channels.tsv` and `*_eeg.json`. No annexed content was read. README and `GeneratedBy` on `main` already describe the files as source-localized.

**Method** (`2026-12-23_source-nodes-misc.py`, Python standard library): print the two sentences of the paper; for every `*_channels.tsv`, compare the set of channel names with the 68 Desikan-Killiany labels (34 cortical labels x `L`/`R`), count rows by `type` and rows whose `description` says "Desikan-Killiany cortical source node"; tabulate `EEGChannelCount` / `MiscChannelCount` of every `*_eeg.json`.

**Result** (on `main` 62cc708):

```
paper: The vertices were parcellated into 68 cortical nodes (Nodes) according to the Desikan-Killiany (DK) atlas [ 46 ].
paper: source-localized tracings in EEGLAB SET format are deposited in Zenodo and can be accessed at 10.5281/zenodo.14967041

channels.tsv files: 75; channel sets: 1, each the 68 Desikan-Killiany labels (34 x L/R): True
rows by type: {'EEG': 5100}; rows whose description says 'Desikan-Killiany cortical source node': 5100 of 5100
*_eeg.json (EEGChannelCount, MiscChannelCount): {(68, 0): 75}
```

| changed in this PR | files | rows / fields |
|---|---|---|
| `*_channels.tsv` `type` `EEG` → `MISC` | 75 | 5100 rows (68 per file) |
| `*_eeg.json` `EEGChannelCount` 68 → 0, `MiscChannelCount` 0 → 68 | 75 | 150 fields |

**Coverage.** 75 of 75 `*_channels.tsv` and 75 of 75 `*_eeg.json`.
