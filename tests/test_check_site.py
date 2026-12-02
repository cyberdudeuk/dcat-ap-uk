"""D-038: the Adopt page's Words for contracts box showed {E(pc)} instead of the clauses, because the line was not an
f-string and check C-16 skipped everything inside <pre>. C-16 now flags the build's own signatures inside <pre>."""
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
import check_site  # noqa: E402


def doc(html):
    return [(Path('adopt.html'), SimpleNamespace(text=html))]


class Unrendered(unittest.TestCase):
    def test_placeholder_inside_pre_is_caught(self):
        self.assertTrue(check_site.c_unrendered(None, doc('<pre id="proc" tabindex="0">{E(pc)}</pre>')))
        self.assertTrue(check_site.c_unrendered(None, doc('<pre>{self.counts()}</pre>')))

    def test_code_examples_in_pre_still_pass(self):
        self.assertEqual([], check_site.c_unrendered(None, doc('<pre>{"@context": {"dcat": "http://www.w3.org/ns/dcat#"}}</pre>')))
        self.assertEqual([], check_site.c_unrendered(None, doc('<pre>{ "title": "x" }</pre>')))

    def test_page_text_still_checked(self):
        self.assertTrue(check_site.c_unrendered(None, doc('<p>{layers}</p>')))


class RegisterIds(unittest.TestCase):
    # D-039: two defects were numbered D-037 by pull requests prepared in parallel.
    def test_register_ids_are_unique(self):
        import collections
        import yaml
        d = yaml.safe_load((ROOT / 'content' / 'portal.yaml').read_text(encoding='utf-8'))
        ids = []

        def walk(o):
            if isinstance(o, dict):
                if isinstance(o.get('id'), str) and o['id'][:2] in ('D-', 'O-', 'C-'):
                    ids.append(o['id'])
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(d)
        dupes = [k for k, n in collections.Counter(ids).items() if n > 1]
        self.assertEqual([], dupes, 'register ids used more than once')
        self.assertIn('D-039', ids)


if __name__ == '__main__':
    unittest.main()


class ChangeFlagBreak(unittest.TestCase):
    """D-056: the C-24 break follows downloads/changes-since.json, so it still works after the flags are reset."""

    PAGE = '<html><body><h1>Reuse</h1>{flag}<main id="main"></main></body></html>'

    def _site(self, tmp, flagged):
        import json
        site = Path(tmp)
        (site / 'downloads').mkdir()
        pages = {'reuse': {'page': flagged, 'sections': {}}}
        (site / 'downloads' / 'changes-since.json').write_text(json.dumps({'pages': pages}), encoding='utf-8')
        flag = f'<p class="pageflag"><span class="flag {flagged}">x</span></p>' if flagged else ''
        (site / 'reuse.html').write_text(self.PAGE.format(flag=flag), encoding='utf-8')
        (site / 'index.html').write_text('<nav class="gbar"></nav>', encoding='utf-8')
        return site

    def _caught(self, site):
        check = next(c for c in check_site.CHECKS if c.__doc__.startswith('C-24'))
        return bool(check(site, []))

    def test_break_works_for_an_updated_page(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            site = self._site(tmp, 'updated')
            self.assertFalse(self._caught(site))
            check_site.BREAKS['C-24'](site)
            self.assertTrue(self._caught(site))

    def test_negative_break_works_when_nothing_is_flagged(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            site = self._site(tmp, None)
            self.assertFalse(self._caught(site))
            check_site.BREAKS['C-24'](site)
            self.assertTrue(self._caught(site))
