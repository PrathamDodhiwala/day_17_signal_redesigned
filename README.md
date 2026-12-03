# SIGNAL — Day 17 Experimentation & A/B Testing Lab

A complete, responsive Streamlit experimentation dashboard with a midnight-blue sidebar, violet/teal metrics, interactive Plotly charts, experiment builder, statistical inference, synthetic archive and CSV upload/export.

## Setup (Windows / Python 3.10)

```powershell
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt --timeout 600 --retries 10
streamlit run app.py
```

Keep `.streamlit/config.toml` inside the extracted folder.

## Pages
1. Overview — experiment KPIs, cumulative conversion-rate chart, decision brief
2. Experiment Builder — configure visitors, underlying conversion probabilities and random seed
3. Statistical Analysis — two-sided pooled two-proportion z-test and unpooled Wald confidence interval
4. Experiment History — reproducible synthetic experiment archive
5. Data & Export — upload validated daily CSV data and export CSV/text reports

## Upload schema

CSV columns: `date,variant,visitors,conversions`.

Example:
```csv
date,variant,visitors,conversions
2026-11-01,Control,200,23
2026-11-01,Treatment,210,30
2026-11-02,Control,190,21
2026-11-02,Treatment,205,27
```

Variant labels must be exactly `Control` and `Treatment`. Visitors and conversions must be nonnegative integers, and conversions <= visitors. Both variants must have at least one visitor.

## Notes
- Demo data are synthetic, not real product data.
- Statistical analysis uses large-sample approximations, not causal proof.
- The historical archive is simulated, not persisted.
- Repeated peeking and multiple comparisons invalidate unadjusted significance claims.


## V2 visual redesign
This release fixes the sidebar contrast regression in V1 by removing the global white background from Streamlit border wrappers. It scopes white metric cards to the main workspace and explicitly styles sidebar navigation, labels, and containers in dark navy. The design reference is illustrative, not a screenshot.
