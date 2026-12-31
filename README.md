[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001161-blue)](https://doi.org/10.82901/nemar.nm001161)

# Frontal Cortex Hyperactivation and Gamma Desynchrony in Fragile X Syndrome: Correlates of Auditory Hypersensitivity

## Overview (Source-Localized BIDS-EEG Derivative)

Source-localized BIDS-EEG derivative (`BIDS 1.10.0`, `DatasetType: derivative`, BrainVision `.vhdr`/`.vmrk`/`.eeg` in `IEEE_FLOAT_32` at `500.0 Hz`) of **Frontal Cortex Hyperactivation and Gamma Desynchrony in Fragile X Syndrome: Correlates of Auditory Hypersensitivity** (`https://doi.org/10.5281/zenodo.14967041`, `v1`, `CC-BY-4.0`), accompanying Pedapati, Ethridge, Liu, Liu, Sweeney, DeStefano, Miyakoshi, Razak, Schmitt, Moore, Gilbert, Wu, Smith, Shaffer, Dominick, Horn, Binder, & Erickson (2025, *PLOS ONE*, `20`(5), `e0306157`, `https://doi.org/10.1371/journal.pone.0306157`; preprint `https://doi.org/10.1101/2024.06.13.598957`).

- **Participants (`75` of `75` study & Zenodo subjects):** `36` individuals with Fragile X Syndrome (`FXS`; `23` males, `13` females, aged `10`–`53` years) and `39` age- and sex-matched typically developing controls (`TDC`; `22` males, `17` females, aged `12`–`57` years) = **`75` participant folders (`sub-D0179` through `sub-D3478`)**, with per-subject `group` (`FXS` / `TDC`) and `sex` (`M` / `F`) populated in `participants.tsv` from upstream `chirpsource_grouplist.csv`.
- **Task naming key (`task-chirp` vs. upstream `chirp-ST_postcomp`):** Upstream EEGLAB files are named `D<XXXX>_chirp-ST_postcomp.set`, where `chirp` denotes the passive auditory chirp listening task and `-ST_postcomp` denotes the processing export stage (`ST` = single-trial epoched export, `postcomp` = post-ICA artifact-component removal). In BIDS, the task entity is named `task-chirp` (`sub-D<XXXX>_task-chirp_eeg.*`).
- **Epoched trial structure and events (`10696` trials across `75` recordings, `9.662012` hours):** Every recording consists of concatenated `1,626`-sample (`3.252 s` at `500.0 Hz`, spanning `-500 ms` pre-stimulus baseline to `+2,750 ms` post-stimulus) artifact-free single trials (`66`–`195` retained trials per participant out of `200` presented chirps; `10696` total trials across all `75` files). All `75` `*_eeg.json` sidecars set `RecordingType: "epoched"` and `EpochLength: 3.252`, and all `75` `*_events.tsv` files (described by `task-chirp_events.json`) mark every `1,626`-sample `epoch_start` boundary and `+0.500 s` `auditory_chirp` (`2.000 s` duration) stimulus onset. Automated quality-control summaries are provided in `derivatives/neuralreport/`.

## Original scalp acquisition, cortical source localization, and channel units

- **Original scalp EEG acquisition (`1000.0 Hz`, Cincinnati Children's Hospital Medical Center, `60 Hz` mains):** Recorded continuously using a **Magstim/EGI NetAmp 400** amplifier with a `128`-channel **HydroCel Geodesic Sensor Net** (`Cz` online reference, `1000 Hz`) while participants listened diotically (`65 dB SPL`) to `200` repetitions of a `2000 ms` `0`–`100 Hz` linearly amplitude-modulated pink-noise chirp (`1500`–`2000 ms` ISI) during silent video viewing (raw scalp EEG is archived separately in NDAR `#1227`).
- **Upstream preprocessing and cortical source localization (`500.0 Hz`, `68` Desikan-Killiany nodes):** Zero-phase `0.5`–`120 Hz` bandpass and `60 Hz` notch filtering, spherical-spline bad-channel interpolation in `BESA 6.1`, ocular/cardiac/muscle artifact removal via extended-infomax ICA in `EEGLAB 2021a`, average re-referencing, segmentation into `-500` to `+2750 ms` (`1,626`-sample) artifact-free trials resampled to `500.0 Hz`, and depth-weighted minimum-norm estimation (`wMNE`) in `Brainstorm` / `OpenMEEG` (`ICBM152` 3-shell BEM, `15,002` cortical vertices parcellated into `68` Desikan-Killiany cortical nodes: `banksstsL/R` through `transversetemporalL/R`).
- **Source-node units (`units: n/a` in `*_channels.tsv`):** Because the `68` channels represent Brainstorm depth-weighted MNE cortical source dipole time series rather than scalp voltages and the upstream EEGLAB `.set` export carries no explicit physical unit string, `units` in all `75` `*_channels.tsv` files is set to `n/a` (note that `pybv` requires a nominal `µV` unit token with `0.1` resolution in `.vhdr` `[Channel Infos]` so MNE/BrainVision readers recover the exact upstream `.set` `float32` values to `6.0e-08` relative precision).

## Channel type (since version 1.0.7)

All `68` channels are typed `MISC`, because they are computed source signals and not electrode signals. Programs that select channels by type therefore find no EEG channel in this dataset; select the `MISC` channels instead. Up to version 1.0.6 they were typed `EEG`.

## Citation, licence, and ethics (`2026-12-06`)

- **Source dataset (`SourceDatasets`):** Ernest V. Pedapati (2025). *Frontal Cortex Hyperactivation and Gamma Desynchrony in Fragile X Syndrome: Correlates of Auditory Hypersensitivity* (`v1`). Zenodo, `https://doi.org/10.5281/zenodo.14967041`.
- **Associated publications:** Pedapati et al. (2025, *PLOS ONE*, `https://doi.org/10.1371/journal.pone.0306157`); preprint `https://doi.org/10.1101/2024.06.13.598957`.
- **Licence:** `CC-BY-4.0` (Creative Commons Attribution 4.0 International; see `LICENSE`).
- **Ethics approvals (`EthicsApprovals`):** `"All procedures were approved by the Cincinnati Children’s Hospital Institutional Board (IRB 2015–8425)."` (verbatim from Materials and methods of Pedapati et al., 2025, `https://doi.org/10.1371/journal.pone.0306157`, `PMC12091838`).

## Directory layout

```
CHANGES
LICENSE                         CC-BY-4.0 licence text
README
dataset_description.json
participants.tsv                participant_id, sex, group (75 rows)
participants.json
task-chirp_events.json          events.tsv column and trial_type descriptions
derivatives/
  neuralreport/                 automated QC report: README.md, summary.json,
                                dataset_description.json, report.html
sub-D0179/ ... sub-D3478/       75 participant folders
  sub-<ID>_scans.tsv
  eeg/
    sub-<ID>_task-chirp_eeg.vhdr    BrainVision header
    sub-<ID>_task-chirp_eeg.vmrk    BrainVision markers
    sub-<ID>_task-chirp_eeg.eeg     BrainVision data (IEEE_FLOAT_32)
    sub-<ID>_task-chirp_eeg.json    recording sidecar
    sub-<ID>_task-chirp_channels.tsv
    sub-<ID>_task-chirp_events.tsv  epoch_start and auditory_chirp events
```

Hidden platform metadata (`.bidsignore`, `.gitignore`, `.nemar/`, `.github/`) is not part of the BIDS dataset.
