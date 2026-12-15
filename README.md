# CV — Miquel Gómez Corral

LaTeX source for my CV: one base version and a tailored copy per application.

## Repo Structure

```
├── cv-base/
│   ├── cv_en.tex      ← Base CV (English)
│   ├── cv_es.tex      ← Base CV (Spanish)
│   ├── cv_en.pdf      ← Published PDFs (the portfolio site downloads these)
│   ├── cv_es.pdf
│   ├── miquelcv.cls   ← Custom class (colors, layout, commands)
│   └── bank_en.tex    ← Alternative blocks to swap in per application
├── applications/
│   └── <name>/        ← Tailored CV for one application
└── cv-old/            ← Previous two-column version, its PDFs and photos
```

## Requirements

- A TeX distribution with **LuaLaTeX** (TeX Live / MiKTeX)
- Packages: `tikz`, `geometry`, `xcolor`, `parskip`, `hyperref`, `graphicx`, `enumitem`, `microtype`, `lmodern`, `ifthen`, `etoolbox`, `eso-pic`, `tabularx`, `multirow`, `dashrule`, `calc`

> All packages are included in a standard **TeX Live** full install.

## Build

```bash
cd cv-base
lualatex cv_en.tex && lualatex cv_en.tex   # twice: the timeline needs two passes
```

An application builds the same way from inside its own folder, `applications/<name>/`.

## Customisation

- **Colors / layout** → `cv-base/miquelcv.cls`
- **Content** → `cv-base/cv_en.tex`
- **A new application** → follow the three steps at the top of `cv-base/bank_en.tex`
- Each `\cventry` call follows the signature:
  ```latex
  \cventry{date}{location}{dot-color}{title}{company}{description}
  ```
  Use `dotgreen` for current job, `dotgray` for past ones.

---

<!-- portfolio-gallery:start -->
## Gallery

<p align="center">
  <img src="readme-images/Curriculum%20(1)_169.png" alt="Curriculum (1)" width="48%" />
  <img src="readme-images/Curriculum%20(2)_169.png" alt="Curriculum (2)" width="48%" />
  <img src="readme-images/Curriculum%20(3)_169.png" alt="Curriculum (3)" width="48%" />
  <img src="readme-images/Miquel_169.png" alt="Miquel" width="48%" />
</p>
<!-- portfolio-gallery:end -->
