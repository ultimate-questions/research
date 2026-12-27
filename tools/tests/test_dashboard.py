import unittest
from pathlib import Path
from types import SimpleNamespace

from tools import dashboard, uq


class DashboardTests(unittest.TestCase):
    def test_log_excerpts(self):
        self.assertEqual(dashboard.excerpt(uq.LOG_TEMPLATE, 'Found'), '')
        log = '## Found\n\n- **First** [result](test.md)\n  continued.\n- Second\n\n## Next\nOther'
        self.assertEqual(dashboard.excerpt(log, 'Found'), 'First result continued.')
        self.assertEqual(dashboard.excerpt(log, 'Next'), 'Other')

    def test_snapshot(self):
        ledger = SimpleNamespace(
            root=Path(__file__).parent, sources={}, arguments={}, levels={'r-x': (3, '', '')},
            paths={'q-x': 'q.md', 'r-x': 'r.md', 't-x': 't.md'},
            questions={'q-x': {'title': 'Why?'}},
            claims={'r-x': {'question': 'q-x', 'statement': 'Test', 'created': {'session': 'a'}}},
            kind_of=lambda key: 'record',
            tasks={'t-x': {'title': 'Check', 'targets': ['r-x'], 'status': 'claimed'},
                   't-y': {'status': 'done'}},
            logs={s: {'date': '2026-12-20', 'by': 'reader', '_body': '## Found\nResult'}
                  for s in ['a', 'z']})
        data = dashboard.snapshot(ledger, ['log/a.md', 'log/z.md'])
        self.assertEqual(data['sessions'][0]['id'], 'a')
        self.assertEqual(data['sessions'][0]['question'], 'q-x')
        self.assertEqual(data['items'][0]['level'], 3)
        self.assertEqual([task['questions'] for task in data['tasks']], [['q-x']])

    def test_html_in_research_stays_data(self):
        html = dashboard.render({'title': '</script><script>alert(1)</script>'})
        self.assertEqual(html.count('</script>'), 1)
        self.assertNotIn('/* snapshot */', html)
