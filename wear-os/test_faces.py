"""Evaluates the expressions actually written into watchface.xml. Run build.py first."""
import datetime as dt, math, os, re, sys, unittest, zoneinfo
import xml.etree.ElementTree as ET
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cities import CITIES
from suncalc import days, noaa
ROOT = ET.parse(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out/res/raw/watchface.xml')).getroot()


def ev(expr, **v):
    expr = re.sub(r'\[([A-Z_0-9.]+)\]', lambda m: 'v["%s"]' % m[1], expr)
    return eval(expr, {'v': v, 'sin': math.sin, 'floor': math.floor})


class Faces(unittest.TestCase):
    def test_sun_every_city_every_day(self):
        opts = ROOT.findall('.//Scene//ListConfiguration/ListOption')
        self.assertEqual(len(opts), len(CITIES))
        for o, (name, lat, lon, std, zone) in zip(opts, CITIES):
            ex = {t.get('target'): compile(re.sub(r'\[([A-Z_0-9.]+)\]', r'v["\1"]', t.get('value')), name, 'eval')
                  for t in o.iter('Transform')}
            tz, worst = zoneinfo.ZoneInfo(zone), 0
            for d in days():
                noon = dt.datetime(d.year, d.month, d.day, 12, tzinfo=tz)
                self.assertEqual((noon.utcoffset() - noon.dst()).total_seconds() / 3600, std, name)
                v = {'DAY_OF_YEAR': d.timetuple().tm_yday, 'IS_DAYLIGHT_SAVING_TIME': int(bool(noon.dst()))}
                got = [(eval(ex[k], {'v': v, 'sin': math.sin}) - 180) * 4 - .5 for k in ('startAngle', 'endAngle')]
                want = [m + noon.utcoffset().total_seconds() / 60 for m in noaa(d, lat, lon)]
                worst = max(worst, *(abs(a - b) for a, b in zip(got, want)))
                self.assertTrue(0 < got[0] < got[1] < 1440, (name, d, got))
            print('%-15s worst error %.2f min' % (name, worst))
            self.assertLess(worst, 4 if lat > 55 else 1.5, name)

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


if __name__ == '__main__':
    unittest.main()
