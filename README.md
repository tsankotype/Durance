# Durance

**An open-source display serif by Ivan Tsanko / TsankoType.**

Durance is a narrow, high-contrast serif developed for titles, editorial design, posters and expressive typography. Its straight and italic designs have Latin and Ukrainian Cyrillic support, with a variable weight axis from 400 to 900. The original Durance family began as a typeface inspired by urban legends and fairy tales; this repository contains the current edition.

Durance is free for personal and commercial use, modification and redistribution under the [SIL Open Font License 1.1](OFL.txt). See the [official project and specimens](https://www.tsankotype.com/durance-font).

![Durance type specimen](documentation/specimen.png)

## Building

Install Python 3.12 and create a virtual environment, then run:

```sh
python -m pip install -r requirements.txt
python scripts/build.py
```

The build uses the original editable Glyphs source and Fontmake, then generates two variable TrueType fonts in `fonts/variable/`. The intermediate weights are interpolated from the original master outlines. The 900 weight is called Black in the Google Fonts build to follow the axis registry; it corresponds to Heavy in the previous download.

## Status

This is the open development repository. Google Fonts onboarding is not yet complete; QA findings are tracked in `qa/`. The fonts have not been accepted for publication by Google Fonts.

## Credits

Type design: Ivan Tsanko. AI assistance was used during refinement of additional glyphs and for engineering, validation and documentation; Ivan is the original type designer and has reviewed and corrected authorial forms.

Learn more: https://www.tsankotype.com/
