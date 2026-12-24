# superset-uz

Uzbek (Latin script) language pack for [Apache Superset](https://superset.apache.org/).

![A Superset dashboard with the interface in Uzbek](docs/screenshot.jpg)

Superset comes with 29 languages besides English, but Uzbek is not one of them. This pack adds it.

## Status

Version 0.1, first draft.

| Superset version | Strings translated |
| --- | --- |
| 6.1.0 | 1,267 of 4,597 (28%) |
| master, 24 December 2026 | 1,419 of 6,958 (20%) |

The translated strings are the ones people see most: menus, lists, dashboards, filters, exports and the chart builder. The rest of the interface stays in English.

The draft was written with Claude. The maintainer, a native Uzbek speaker, is reviewing it. If a word looks wrong, please open an issue or a pull request.

## Install

1. Copy the `uz` folder into Superset's `superset/translations` folder. For a pip install:

   ```bash
   cp -r uz "$(python -c 'import importlib.util as u; print(u.find_spec("superset").submodule_search_locations[0])')/translations/"
   ```

2. Add the language to `superset_config.py`:

   ```python
   LANGUAGES = {
       "uz": {"flag": "uz", "name": "Oʻzbekcha"},
       "en": {"flag": "us", "name": "English"},
   }
   BABEL_DEFAULT_LOCALE = "uz"  # optional: Uzbek by default for everyone
   ```

3. Restart Superset and pick Oʻzbekcha in the language menu.

Tested with Superset 6.1.0 from PyPI. With Docker you can mount the folder instead (`-v ./uz:/app/superset/translations/uz:ro`); this way is not tested yet.

## Change a translation

Edit `uz/LC_MESSAGES/messages.po`, then rebuild the two files that Superset loads:

```bash
pip install babel polib
python build.py
```

`build.py` also checks that placeholders such as `%s` and `%(name)s` are intact. Agreed terms are in [GLOSSARY.md](GLOSSARY.md).

## Plan

1. Finish the review of the first 1,476 strings.
2. Translate the remaining strings.
3. Propose the language to Apache Superset itself.

## Oʻzbekcha

Bu loyiha Apache Superset interfeysini oʻzbek tiliga (lotin yozuvi) oʻgiradi. Hozircha eng koʻp koʻrinadigan 1 476 ta matn tarjima qilingan: menyular, roʻyxatlar, dashbordlar, filtrlar, eksport va diagramma yaratish oynasi.

Oʻrnatish: `uz` papkasini Superset ichidagi `superset/translations` papkasiga nusxalang, `superset_config.py` faylidagi `LANGUAGES` ga oʻzbek tilini qoʻshing (yuqoridagi namunaga qarang) va Superset ni qayta ishga tushiring.

Xato yoki noqulay tarjima topsangiz, Issues boʻlimida yozib qoldiring.

## License

[Apache License 2.0](LICENSE). The English source strings come from Apache Superset. Apache Superset and Superset are trademarks of The Apache Software Foundation; this project is not affiliated with or endorsed by the Foundation.
