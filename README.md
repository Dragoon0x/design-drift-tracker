# Design Drift Tracker

> **Experimental Project** | This is exploratory, not production-ready. Read [DISCLAIMER.md](DISCLAIMER.md) and [DYOR.md](DYOR.md) before using. No warranties. No professional advice. Use at your own risk.


**Version-controlled monitoring for brand coherence in an agentic world.**

AI agents will make thousands of micro-design decisions on behalf of your brand. Each one looks fine individually. Over months, the brand drifts. This tool catches it.

Created by Dragoon

---

## Quick Start

```bash
git clone https://github.com/Dragoon0x/design-drift-tracker.git
cd design-drift-tracker
pip install -r requirements.txt
python core/snapshot-collector.py --channel social --output snapshots/
python core/drift-score.py --baseline baseline/brand-baseline.yaml --snapshot snapshots/latest.json
```

## Alert Thresholds

- **Green (0-15)**: Normal variance
- **Yellow (16-35)**: Notable drift, review recommended
- **Orange (36-60)**: Significant drift, action required
- **Red (61-100)**: Critical drift, pause agent content

## Drift Dimensions

| Dimension | What Gets Tracked |
|-----------|------------------|
| Color Usage | Hex values vs brand palette |
| Typography | Fonts, sizes, weights |
| Tone | Sentiment, formality, vocabulary |
| Layout Density | Whitespace ratios |
| Imagery Style | Photo treatments, illustration |
| CTA Language | Call-to-action phrasing |

## Legal

This project is experimental. See [DISCLAIMER.md](DISCLAIMER.md), [DYOR.md](DYOR.md), and [LEGAL.md](LEGAL.md) for important information.

MIT License. See [LICENSE](LICENSE) for full terms.

---

*Part of the Agentic Brand Infrastructure collection by Dragoon*
