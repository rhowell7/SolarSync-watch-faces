"""Evaluates the expressions actually written into watchface.xml. Run build.py first."""
import datetime as dt, math, os, re, sys, unicodedata, unittest, zoneinfo
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cities import CITIES, DAY_FIRST, NEXT_ID
from suncalc import days, noaa
ROOT = ET.parse(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out/res/raw/watchface.xml')).getroot()


def ev(expr, **v):
    expr = re.sub(r'\[([A-Z_0-9.]+)\]', lambda m: 'v["%s"]' % m[1], expr)
    return eval(expr, {'v': v, 'sin': math.sin, 'floor': math.floor})


class Faces(unittest.TestCase):
    def test_ids_order_and_options(self):
        ids = [c[0] for c in CITIES]
        self.assertEqual(len(ids), len(set(ids)), 'duplicate city id')
        self.assertTrue(0 < min(ids) and max(ids) < NEXT_ID, 'raise NEXT_ID after adding a city')
        key = lambda c: unicodedata.normalize('NFKD', c[1]).encode('ascii', 'ignore').lower()
        self.assertEqual(CITIES, sorted(CITIES, key=key), 'cities must be alphabetical')
        for path in ('.//UserConfigurations/ListConfiguration/ListOption', './/Scene//ListConfiguration/ListOption'):
            self.assertEqual([int(o.get('id')) for o in ROOT.findall(path)], ids)

    def test_sun_every_city_every_day(self):
        opts = {int(o.get('id')): o for o in ROOT.findall('.//Scene//ListConfiguration/ListOption')}
        for cid, name, region, lat, lon, std, zone in CITIES:
            o = opts[cid]
            self.assertIn(name, [e.text for e in o.iter('Font')])
            ex = {e.get('target'): compile(re.sub(r'\[([A-Z_0-9.]+)\]', r'v["\1"]', e.get('value')), name, 'eval')
                  for e in o.iter('Transform')}
            tz, worst = zoneinfo.ZoneInfo(zone), 0
            offs = {d: dt.datetime(d.year, d.month, d.day, 12, tzinfo=tz).utcoffset().total_seconds() / 60 for d in days()}
            self.assertEqual(min(offs.values()) / 60, std, name + ': UTC offset does not match time zone')
            for d, off in offs.items():
                v = {'DAY_OF_YEAR': d.timetuple().tm_yday, 'IS_DAYLIGHT_SAVING_TIME': int(off > std * 60)}
                got = [(eval(ex[k], {'v': v, 'sin': math.sin}) - 180) * 4 - .5 for k in ('startAngle', 'endAngle')]
                want = [m + off for m in noaa(d, lat, lon)]
                worst = max(worst, *(abs(a - b) for a, b in zip(got, want)))
                self.assertTrue(0 < got[0] < got[1] < 1439, (name, d, got))
            print('%-15s worst error %.2f min' % (name, worst))
            self.assertLess(worst, 2, name)

    def test_date_order(self):
        for o, c in zip(ROOT.findall('.//Scene//ListConfiguration/ListOption'), CITIES):
            p = [[x.get('expression') for x in t.iter('Parameter')] for t in o.iter('Template') if t.text == '%d-%d']
            self.assertEqual(p, [['[DAY]', '[MONTH]'] if c[2] in DAY_FIRST else ['[MONTH]', '[DAY]']], c[1])

    def test_moon_against_published_phases(self):
        cond = [c for c in ROOT.iter('Condition') if 'moon_' in ET.tostring(c).decode()][0]
        ex = [(e.get('name'), e.text) for e in cond.find('Expressions')]
        for (y, m, d, h), want in (((2026, 12, 1, 1), 24), ((2027, 8, 2, 5), 0), ((2028, 1, 11, 23), 16)):
            v = dict(YEAR=y, DAY_OF_YEAR=dt.date(y, m, d).timetuple().tm_yday, HOUR_0_23=h)
            got = next((int(n[1:]) + 1 for n, e in ex if ev(e, **v)), 0)
            self.assertLessEqual(min((got - want) % 32, (want - got) % 32), 1, (y, m, d, got, want))

    def test_no_fake_values_and_resources_exist(self):
        s = ET.tostring(ROOT).decode()
        for need in ('[MONTH]', '[DAY]', '[BATTERY_PERCENT]', '[COMPLICATION.TEXT]', '[WEATHER.CONDITION]', '[YEAR]'):
            self.assertIn(need, s)
        have = {f[:-4] for f in os.listdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out/res/drawable-nodpi'))}
        self.assertLessEqual({i.get('resource') for i in ROOT.iter('Image')}, have)


    def test_always_on_screen_is_minimal(self):
        """Rings, arcs, moon, sun dot and sun icons are hidden when dimmed, to save battery."""
        hidden = lambda e: any(v.get('mode') == 'AMBIENT' and v.get('value') == '0' for v in e.findall('Variant'))
        for d in ROOT.iter('PartDraw'):
            if d.find('Ellipse') is not None and d.find('Ellipse').find('Stroke') is not None or d.find('Arc') is not None:
                self.assertTrue(hidden(d), ET.tostring(d)[:120])
        for i in ROOT.iter('PartImage'):
            if i.find('Image').get('resource', '').startswith(('moon_', 'ic_sun')):
                self.assertTrue(hidden(i), i.find('Image').get('resource'))
        self.assertTrue(hidden(next(g for g in ROOT.iter('Group') if g.get('name') == 'sundot')))

if __name__ == '__main__':
    unittest.main()