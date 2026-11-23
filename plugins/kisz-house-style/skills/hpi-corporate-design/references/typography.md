# Typography

Manual pages 11 to 14.

| Context | Family | Weights | Notes |
|---|---|---|---|
| Print, licensed | Neo Sans | Regular body; Medium/Bold headlines and emphasis; Light for display; Italic for quotations only | Also the logo typeface. Use only when the license is available. |
| Office documents, slides | Verdana | Regular, Bold, Italic | System font on Windows and macOS. Fira Sans or Arial when Verdana is unavailable (Google Docs, open-source suites). |
| Screen, web, notebooks | Inter (Google Fonts, variable) | 300 Light, 400 Regular, 500 Medium, 700 Bold | High x-height, designed for displays. Load from fonts.googleapis.com or bundle. |

## Sizes and spacing

- Body text is the base. Print body at least 9 pt; on screen 16 px works.
- Body line-height 135 % of the size, rounded (12 pt → 16 pt; 16 px → 22 px, so `line-height: 1.35`).
- Headlines, subheads and body text shorter than three lines may drop to 120 %, never below.
- Derive every other size from the body: a scale of 1.1 rem / 1.35 rem / 1.75 rem for h3 / h2 / h1 keeps the hierarchy legible without shouting.
- All caps is permitted for striking headlines but should be rare; never for labels, eyebrows or table headers in teaching material.
- Emphasis inside text: Medium weight, not color. Italic only for quotations and foreign terms.
- Measure: 60 to 72 characters per line for body text. Set `max-width: 72ch` on prose blocks.
