#!/usr/bin/env python3
"""Checks the templates against the rules at https://ca.unraid.net/submit/help."""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = 'https://raw.githubusercontent.com/ChuckBuilds/unraid-templates/main/'
CONFIG = {'Name', 'Target', 'Default', 'Mode', 'Description', 'Type', 'Display', 'Required', 'Mask'}
problems = []


def check(ok, file, text):
    if not ok:
        problems.append(f'{file.relative_to(ROOT)}: {text}')


def check_pictures(file, root):
    for tag in ('Icon', 'Screenshot', 'Photo'):
        for picture in root.iter(tag):
            url = (picture.text or '').strip()
            check(url.startswith(RAW) and (ROOT / url.removeprefix(RAW)).is_file(), file, f'no such picture: {url}')


profile = ROOT / 'ca_profile.xml'
root = ET.parse(profile).getroot()
check((root.findtext('Profile') or '').strip(), profile, 'Profile is empty')
check_pictures(profile, root)

templates = sorted((ROOT / 'templates').glob('*.xml'))
check(templates, ROOT / 'templates', 'no templates')
for file in templates:
    root = ET.parse(file).getroot()
    check(root.tag == 'Container' and root.get('version') == '2', file, 'must start with <Container version="2">')
    for tag in ('Name', 'Repository', 'Overview', 'Category', 'Icon', 'Support'):
        check((root.findtext(tag) or '').strip(), file, f'{tag} is empty')
    check(re.fullmatch(r'[A-Za-z0-9][\w.-]*', root.findtext('Name') or '', re.A), file, 'Name has other characters')
    check_pictures(file, root)
    configs = list(root.iter('Config'))
    for config in configs:
        check(set(config.attrib) == CONFIG, file, f'{config.get("Name")}: not exactly the nine attributes')
        # A copy from your own server has your own values and passwords here.
        check(not (config.text or '').strip(), file, f'{config.get("Name")}: has a value; use Default')
    ports = {c.get('Target') for c in configs if c.get('Type') == 'Port'}
    for port in re.findall(r'\[PORT:(\d+)\]', root.findtext('WebUI') or ''):
        check(port in ports, file, f'WebUI uses container port {port}, which has no Port entry')

print('\n'.join(problems) or f'{len(templates)} template(s), all good')
sys.exit(bool(problems))
