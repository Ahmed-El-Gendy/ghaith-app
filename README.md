# Ghaith: the website

- https://ahmed-el-gendy.github.io/ghaith-app/ (Arabic) and [/en/](https://ahmed-el-gendy.github.io/ghaith-app/en/) (English): what the app Ghaith does, with pictures, and answers to common questions.
- [/whats-new/](https://ahmed-el-gendy.github.io/ghaith-app/whats-new/) and [/en/whats-new/](https://ahmed-el-gendy.github.io/ghaith-app/en/whats-new/): what changed in each version.

No analytics, no cookies, no outside files.

| To change | Edit |
|---|---|
| A feature, its text or pictures | `features.json`; pictures `img/f_<name>_ar.jpg` and `_en.jpg` |
| A question | `questions.json` |
| A version | `versions.json`, newest first; pictures `img/<version>_<name>_ar.jpg` and `_en.jpg` |

Pictures are 480 px wide. Then run `python build.py`, commit and push.

When a version reaches a store: change its `state` in `versions.json` (`soon`, `play`, `apple` or `all`), and when it reaches the App Store remove `"android": true`
and the words "On Android now, on iPhone soon" in `features.json`, and correct `where` and `note` in `build.py`.

Font: IBM Plex Sans Arabic, © IBM Corp., [SIL Open Font License 1.1](https://openfontlicense.org).
