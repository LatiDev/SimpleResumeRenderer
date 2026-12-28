# SimpleResumeRenderer

Render a PDF resume from a LaTeX template and JSON data.

Requires Python 3.14 or later and `pdflatex` on your `PATH` (TeX Live, MiKTeX or MacTeX).

## Install

```sh
pip install simpleresumerenderer
```

## Use

```sh
simpleresumerenderer -template resume.tex -data resume.json -photo photo-resume.jpg
```

The PDF is written next to the template. Example files are in [assets](https://github.com/LatiDev/SimpleResumeRenderer/tree/main/assets).
