# First-Principles Chemistry of UV Photoresists (365, 248 and 193 nm)

**Chase Adamson** · Course project, Computational Chemistry, University of North Texas · November–December 2026

Chips are patterned by shining UV light through a mask onto a photoresist, a film whose chemistry changes where the light hits so that a basic developer can wash it away. This project models the key reactions of three generations of photolithography with density functional theory (Gaussian 16) and checks the results against experiment:

| Generation | Wavelength | Light-sensitive part | Resin (single-unit model) |
|---|---|---|---|
| 1 (1980s) | 365 nm (i-line) | DNQ (diazonaphthoquinone) | novolac (not modeled) |
| 2 (1990s) | 248 nm (KrF) | TPS⁺ photoacid generator | t-Boc polyhydroxystyrene → **t-Boc cresol** |
| 3 (2000s) | 193 nm (ArF) | TPS⁺ photoacid generator | methacrylate → **t-butyl isobutyrate** |

**Main result:** the calculations reproduce why each process works and why the industry had to change resins at each step down in wavelength:
- **365 → 248 nm:** DNQ absorbs about 3× more strongly at 248 nm than at 365 nm (calculated 3.3, measured 3.4), so a DNQ resist would absorb all the light near the top of the film.
- **248 → 193 nm:** t-Boc cresol barely absorbs at 248 nm (oscillator strength 0.004), but its benzene ring absorbs strongly at 193 nm (0.46). The acrylate resin absorbs essentially nothing at 193 nm (0.000).

## Key numbers

| | |
|---|---|
| Gaussian 16 calculations | **38** (DFT and TD-DFT; opt + freq, relaxed scans, TS searches, IRC, SMD water) |
| DNQ 248/365 nm absorbance ratio | **3.3** calculated vs **3.4** measured |
| Light speeds up N₂ loss from DNQ | barrier ~5 kcal/mol in the excited state vs ΔG‡ = 36.0 in the ground state (half-life 850,000 years → ~1 ns) |
| Wolff ring contraction (carbene → ketene) | ΔG‡ = **3.0** kcal/mol (half-life ≈ 18 ps), ΔG = −58.7; TS has one imaginary frequency (346i cm⁻¹), IRC connects carbene and ketene |
| IR bands vs experiment | within **9–49 cm⁻¹** (isobutyric acid C=O 1769 vs 1778; O–H 3536 vs 3578; p-cresol O–H 3601 vs 3650) |
| Relative acid strength, p-cresol vs isobutyric acid | 11.1 kcal/mol calculated vs 7.4 from measured pKa; same order |

## 365 nm: DNQ

![365 nm scheme](figures/fig_365_scheme.png)

DNQ absorbs 365 nm light and loses N₂ (step 1). The carbene's ring shrinks to a ketene (step 2), water turns the ketene into indene acid (step 3), and the developer dissolves the acid (step 4).

| Step | ΔG (kcal/mol) | Other results |
|---|---|---|
| 1. N₂ loss, ground state | ΔG‡ = 36.0 | t½ ≈ 8.5 × 10⁵ years |
| 1. N₂ loss, excited state (S₁) | ΔE‡ ≈ 5 | t½ ~ 1 ns (rough); measured: ketene forms within 300 fs |
| 2. carbene → ketene | ΔG‡ = 3.0; ΔG = −58.7 | t½ ≈ 18 ps; IRC confirms the path |
| 3. ketene + H₂O → indene acid | −25.9 | |
| 4. indene acid + OH⁻ (SMD water) | −23.9 | K ≈ 3 × 10¹⁷ |

**Bleaching:** the product, indene acid, does not absorb at 365 nm (oscillator strength 0.000 vs 0.134 for DNQ), so exposed resist lets light through to the bottom of the film.

![365 nm UV](figures/fig_365_uv.png)

**IR check:** DNQ's diazo band (2145 cm⁻¹) disappears and the acid's C=O (1743) and O–H (3549) bands appear, matching a measured DNQ film where the diazo bands vanish and an acid C=O band appears after exposure.

![365 nm IR](figures/fig_365_ir.png)

## 248 nm: t-Boc resin with a photoacid generator

![248 nm model](figures/fig_248_model.png)

| Step | ΔG (kcal/mol) | Other results |
|---|---|---|
| 1. TPS⁺ → Ph₂S•⁺ + Ph• | +50.8 | a 248 nm photon carries 115 kcal/mol, more than enough |
| 2. t-Boc cresol → p-cresol + CO₂ + isobutylene (acid-catalyzed) | −12.3 (25 °C); ≈ −19.9 (120 °C bake) | ΔH = +11.5: entropy from releasing two gases drives it |
| 3. p-cresol + OH⁻ (SMD water) | −11.7 | weak acid, still dissolves |

The resin stays nearly transparent at 248 nm (0.004), so the light reaches the photoacid generator (0.075) through the whole film.

![248 nm UV](figures/fig_248_uv.png)

## 193 nm: acrylate resin

![193 nm model](figures/fig_193_model.png)

| Step | ΔG (kcal/mol) | Notes |
|---|---|---|
| 2. t-butyl isobutyrate → isobutyric acid + isobutylene | +3.7 (25 °C); ≈ −0.4 (120 °C) | only spontaneous at bake temperature |
| 3. isobutyric acid + OH⁻ (SMD water) | −22.9 | K ≈ 6 × 10¹⁶, fully deprotonated |

![193 nm UV](figures/fig_193_uv.png)

## Methods

- **Software:** Gaussian 16 (Rev. A.03) on UNT's CRUNTch4 cluster.
- **Ground-state structures, IR, thermochemistry:** B3LYP/6-31G(d) (IR scaled by 0.96), at 298.15 K and 1 atm.
- **UV spectra and DNQ barriers:** TD-DFT CAM-B3LYP/6-31+G(d), 20 excited states, 0.3 eV Gaussian broadening.
- **Developer (aqueous) steps:** B3LYP/6-31+G(d) with the SMD water model.
- **Reaction paths:** relaxed scans (0.1 Å steps), TS optimization with frequency check, IRC in both directions.
- **Starting geometries:** PubChem 3D conformers ([`geometries/`](geometries/)).
- Claude (Anthropic) helped write and submit the jobs, gather experimental data and make figures, under my direction.

## Limitations

The resins are modeled as single gas-phase units rather than a solid polymer film. TD-DFT can't properly describe the region where S₁ meets S₀. No barriers were calculated for the TPS photolysis, the ketene + water step or the acid-catalyzed bake steps.

## Repository layout

```
README.md     results and key numbers (this page)
report/       full report (PDF), with all tables and references
inputs/       Gaussian input files (.gjf), numbered as in the report
geometries/   PubChem starting structures (.xyz)
data/         extracted results (CSV): reaction energies, barriers, UV, IR, comparison with experiment
figures/      figures from the report
scripts/      plotting scripts
```

All 43 input files are included (the 38 calculations in the report plus 5 runs not discussed there). `%oldchk` lines name the checkpoint of the earlier job whose geometry or wavefunction is reused (see the report's Table A1).
