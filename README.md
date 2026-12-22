# Ghaith: what's new

The website https://ahmed-el-gendy.github.io/ghaith-app/ (Arabic) and https://ahmed-el-gendy.github.io/ghaith-app/en/ (English).
It lists what changed in each version of the app Ghaith. No analytics, no cookies, no outside files.

To add a version: put it at the top of `versions.json`, add its pictures to `img/` as `<version>_<name>_ar.jpg` and
`<version>_<name>_en.jpg` (480 px wide), run `python build.py`, commit and push. When a version reaches a store, change its
`state` (`soon`, `play`, `apple` or `all`) and the `where` sentence in `build.py`.

Font: IBM Plex Sans Arabic, © IBM Corp., [SIL Open Font License 1.1](https://openfontlicense.org).
