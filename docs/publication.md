# Published article and evidence versions

**Article:** [Modular CNN-Transformer Specialist Cascades for Multi-Source
12-Lead ECG Rhythm and Pathology Classification](https://doi.org/10.3390/life16122009).
*Life* 2026, 16(12), article 2009. Published 26 November 2026.
The [publisher page](https://www.mdpi.com/2075-1729/16/12/2009) and
[Crossref metadata](https://api.crossref.org/works/10.3390/life16122009)
were checked on 10 December 2026. The ordered article authors and deposited
ORCIDs are recorded in [CITATION.cff](../CITATION.cff), under
`preferred-citation`. The software's existing authorship, version and release
date remain separate and unchanged. Article 2009 is an article number, not
a page range; the CFF `start` field carries that number.

## Immutable sources

The article identifies release v0.1.0 and specific source references, not
one single Git commit for every reported analysis. The following map
preserves that distinction; it is not a new release or an assertion that
all of current `main` is the exact code used for publication.

| Scope | Immutable identifier | What the link establishes |
| --- | --- | --- |
| Original released software and model assets, article Table A11 | [v0.1.0](https://github.com/Mateo197802/titan-v45-ecg-multihead/releases/tag/v0.1.0), tag commit `8487b51666c1b8d930ec58c4ce4e26e5667df32f` | Original release; later evidence is not retroactively part of the June release. The published table identifies five weight files. |
| Article references 23, 24 and 25 | [`3f072de59413f0bc341726f0266400895eaa0ea4`](https://github.com/Mateo197802/titan-v45-ecg-multihead/tree/3f072de59413f0bc341726f0266400895eaa0ea4) | Exact commit embedded in these three published references. Their files are unchanged in the integration snapshot below. |
| Frozen within-CODE evaluation source | [PR #10 commit `63c74b3fde2c51f7f8cde4ad396d77a1bd16cb29`](https://github.com/Mateo197802/titan-v45-ecg-multihead/tree/63c74b3fde2c51f7f8cde4ad396d77a1bd16cb29/docs/domain_adaptation) | Provenance of the evaluation on 4,921 ECGs / 3,891 patients and five endpoints. This mapping comes from repository receipts, not a claim that the article explicitly cites this SHA. |
| Consolidated evidence before this bibliographic update | [`72f179c5db5dc8d956e43b8586f37f463d55b3fe`](https://github.com/Mateo197802/titan-v45-ecg-multihead/tree/72f179c5db5dc8d956e43b8586f37f463d55b3fe) | Inspectable integration snapshot, not a separately author-certified publication release. Includes other development studies; inclusion does not make every study an article result. |
| Downloadable aggregate CODE evidence | [Pinned ZIP](https://raw.githubusercontent.com/Mateo197802/titan-v45-ecg-multihead/72f179c5db5dc8d956e43b8586f37f463d55b3fe/docs/external_evidence/TITAN_V45_EXTERNAL_EVIDENCE_PACKAGE.zip) | SHA-256 `ae5c3457d49f07cca4978d37a3ef711bb326e3dd4cadb4a2f718d0f162470520`; offline audit instructions are included. |

The [machine-readable map](publication_evidence.json) records exact bytes
and SHA-256 values for the selected public evidence files at these commits.
Git hashes and file SHA-256 values serve different purposes. No checksum
demonstrates patient isolation, training provenance or clinical validation.
The [journal supplement](https://www.mdpi.com/article/10.3390/life16122009/s1)
is the publisher's supporting material; repository draft manuscripts are
not the version of record.

## Scope preserved

The selected historical profiles, within-CODE adaptation, later
development experiments and independent institutional validation remain
different evidence categories. The CODE result is patient-held-out within
the adapted source, not independent institutional validation. Publication
does not promote a checkpoint or resolve the documented historical
loader, split and provenance limitations. The original release tag,
weights, thresholds, archived predictions and experimental decisions
are unchanged by this citation update.
