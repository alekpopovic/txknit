# TxKnit · GitHub identity

![TxKnit identity sheet](github/brand-board.png)

**TxKnit** combines the conventional tx abbreviation for a database transaction with the verb knit. Pronounce it “tee-ex knit.” Use TxKnit in prose, txknit for package names, repository names and CLI commands. The crossed ribbons stand for operations joined by a single transactional boundary.

**Tagline** · Named steps. One transaction.

## Assets and usage

| Purpose | File | Use |
|---|---|---|
| Repository social preview | [social-preview.png](github/social-preview.png) | 1280 × 640. Upload in repository Settings → General → Social preview. |
| Organization avatar | [avatar.png](github/avatar.png) | 1024 square with circular crop allowance. Use only for a dedicated project profile. |
| README | [light](github/readme-light.png) and [dark](github/readme-dark.png) | 1600 × 380. Root README includes a theme-aware picture element. |
| Icon | [dark surfaces](logo/mark-dark.svg) and [light surfaces](logo/mark-light.svg) | SVG and 512/128 PNGs. Use the mark alone below 140 px width. |
| Wordmark | [dark](logo/lockup-dark.svg) and [light](logo/lockup-light.svg) | Transparent outlined vectors and PNGs. Ink and white variants available. |
| Browser tab | [favicon.ico](logo/favicon.ico) and [SVG](logo/favicon.svg) | 16, 32 and 64 px. |
| Release art | [editable source](source/release-editable.svg) | Replace vX.Y.Z and subtitle with a verified release. Export to PNG and inspect before use. |
| Campaign art | [knot.png](art/knot.png) | Original generated 3D illustration. The compact vector is the canonical icon. |
| Palette | [tokens.json](tokens.json) | Ink and paper backgrounds. Mint and iris on ink. Teal and purple on paper. |

Keep clear space around the mark equal to one quarter of its width. Maintain proportions and contrast. Avoid recoloring the two ribbons independently, adding shadows or placing text across the knot. Use Space Grotesk for display and DejaVu Sans Mono for metadata. Fonts are not bundled. The light/dark exports use outlined lettering. Sources in source/ reference ../art/knot.png and must remain in that structure. Re-export with Inkscape from branding/ using `inkscape source/social-preview.svg -o github/social-preview.png`.

## Before making a repository public

1. Confirm owner, name, license and private reporting route. An initial name search is not trademark clearance.
2. Use the [repository copy](github/COPY.md), root README and issue forms. Configure the proposed labels if using generated release notes.
3. Verify all README links, small icon legibility, both themes and the social crop. The social card is uploaded manually. A regular repository has no separate organization avatar.
4. For a public code-only project, keep the development board and evidence in a private working copy if desired. Review all internal notes, update links, and never claim a release based on the roadmap alone.
