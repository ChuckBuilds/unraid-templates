# Unraid templates by ChuckBuilds

Templates for Community Applications, the Apps tab in [Unraid](https://unraid.net).

| App | What it does | Status |
| --- | --- | --- |
| [LEDMatrix](https://github.com/ChuckBuilds/LEDMatrix) | Sports scores, weather, stocks, music and more on LED panels | Waiting for the first LEDMatrix release with a Docker image |

Problems with an app belong in that app's own repository; the template links to it.

## Adding an app

Put one XML file in `templates/` and its pictures in `images/`. Community Applications
finds it by itself; this repository is submitted only once. The format is explained in
the [XML field reference](https://ca.unraid.net/submit/help/xml-field-reference).
`scripts/check.py` runs on every change and catches the usual mistakes.

`ca_profile.xml` is about the author, not the apps.

The templates have the [MIT license](LICENSE). The apps have their own.
