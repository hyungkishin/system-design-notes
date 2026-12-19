"""Check the Korean edition, its links and its JSON-LD export. Python 3.9+."""
import copy
import json
import sys
import unittest
from urllib.parse import unquote

sys.dont_write_bytecode = True
import notes


class NotesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = notes.make_catalog()
        cls.edition = notes.Edition(cls.data)
        cls.out = cls.edition.render()
        cls.graph = json.loads(cls.out[notes.ONTO / 'graph.jsonld'])
        cls.nodes = {x['@id']: x for x in cls.graph['@graph']}

    def test_book_order_and_original_figures(self):
        articles = self.edition.articles
        self.assertEqual([articles[k]['label'] for k in notes.CHAPTERS],
                         [f'{v}권 {i}장' for v, n in [(1,16), (2,13)] for i in range(1,n+1)])
        originals = [notes.ROOT / unquote(articles[k]['path']) for k in notes.ORDER]
        self.assertEqual(len(set(originals)), 28)
        self.assertTrue(all(p.is_file() for p in originals))
        self.assertEqual({k for k in notes.CHAPTERS if 'figure' not in articles[k]}, {'03','end'})

    def test_shared_sources(self):
        urls = {s['url'] for x in self.data['supplements'] for s in x['sources']}
        ids = ('F8TuUa2imHLrURerVvv4Ao 1WjdgDWErvCwKniTEK3SwC S7a8YxTnxKkbaozhd1bKak '
               'Ty5w6rZBvMQvq9HshHrioj 4eRSgG8qiGMuETFRabEa6P LFFUJ2rLpchaPGsE3C9WBy '
               'J2sdoLaUUJULfbc253r57V').split()
        for key in ids:
            self.assertIn('https://claude.ai/artifact/' + key, urls)
        for repo in ['datalab-to/chandra', 'tesseract-ocr/tesseract',
                     'opendataloader-project/opendataloader-pdf']:
            self.assertIn('https://github.com/' + repo, urls)
        self.assertTrue(any(unquote(url).startswith('https://velog.io/@choco3193/로드-밸런서') for url in urls))
        self.assertIn('https://github.com/liquidslr/system-design-notes', self.out[notes.ROOT/'Readme.md'])

    def test_query_aliases_and_examples(self):
        for word in ('멱등 성', '멱등 키', 'IDEMPOTENCY_key', 'Idempotency'):
            self.assertEqual(self.edition.find(word), ['idem'])
        answer = self.edition.query('멱등성')
        for k in ['19','26']:
            x = self.edition.articles[k]
            for attr in ('title','failure','expect'):
                self.assertIn(x[attr], answer)
        with self.assertRaises(ValueError):
            self.edition.query(' ')

    def test_directed_path_with_evidence(self):
        edges = self.edition.path('재시도', '원자성')
        self.assertEqual([(e['from'],e['type'],e['to']) for e in edges],
                         [('retry','requires','idem'),('idem','uses','atomic')])
        for edge in edges:
            desc = self.edition.describe(edge)
            self.assertIn(edge['reason'], desc)
            self.assertIn(edge['example']+'.md', desc)
        with self.assertRaisesRegex(ValueError, '방향'):
            self.edition.path('원자성','재시도')

    def test_typed_nodes_and_references(self):
        self.assertEqual(len(self.nodes), len(self.graph['@graph']))
        for node in self.nodes.values():
            for field in node.values():
                for x in field if isinstance(field,list) else [field]:
                    if isinstance(x,dict) and not x['@id'].startswith('https://'):
                        self.assertIn(x['@id'],self.nodes)
        for k in notes.IDS:
            article = self.nodes['urn:sdnotes:'+k]
            check = self.nodes[article['verifiedBy']['@id']]
            self.assertEqual(check['@type'], 'Check')
            self.assertTrue(check['observes'])
            for ref in check['observes']:
                self.assertEqual(self.nodes[ref['@id']]['@type'], 'Metric')
            if k in notes.CHAPTERS:
                failure = self.nodes[article['canFailWith']['@id']]
                self.assertEqual(failure['violates'], article['protects'])
                self.assertEqual(failure['testedBy'], article['verifiedBy'])
                for choice in article['choices']:
                    self.assertEqual(self.nodes[choice['@id']]['@type'], 'Option')

    def test_direct_relations_match_evidence(self):
        iris = self.graph['@context']
        direct = set()
        for node in self.nodes.values():
            if node['@type']=='Concept':
                for p in self.data['predicates']:
                    for target in node.get(p,[]):
                        direct.add((node['@id'],iris[p],target['@id']))
        evidence = set()
        for rel in self.nodes.values():
            if rel['@type']=='Relation':
                s,p,o = [rel[k]['@id'] for k in ('subject','predicate','object')]
                self.assertEqual(self.nodes[p]['@type'],'Predicate')
                article = self.nodes[rel['illustratedBy']['@id']]
                self.assertTrue({s,o} <= {x['@id'] for x in article['covers']})
                self.assertIn(rel['reason'],self.out[notes.KO/'chapters'/(article['@id'].split(':')[-1]+'.md')])
                evidence.add((s,p,o))
        self.assertEqual(len(evidence),len(self.data['relations']))
        self.assertEqual(direct,evidence)

    def test_incorrect_relations_rejected(self):
        for field,value in [('from','no-such-term'),('to','p95'),('type','unknown'),
                            ('reason','  '),('example','missing'),('example','tess')]:
            with self.subTest(field=field,value=value):
                data = copy.deepcopy(self.data)
                data['relations'][0][field]=value
                with self.assertRaises(ValueError):
                    notes.validate(data)
        data = copy.deepcopy(self.data)
        data['relations'].append(data['relations'][0].copy())
        with self.assertRaisesRegex(ValueError,'중복 관계'):
            notes.validate(data)

    def test_duplicate_alias_or_missing_link_rejected(self):
        data = copy.deepcopy(self.data)
        data['concepts'][0]['aliases'].append('IDEM_POTENCY')
        with self.assertRaisesRegex(ValueError,'별칭'):
            notes.validate(data)
        for field in ['concepts','metrics','related','sources']:
            data = copy.deepcopy(self.data)
            data['chapters'][0][field]=[]
            with self.assertRaises(ValueError):
                notes.validate(data)
        with self.assertRaisesRegex(ValueError,'중복된 JSON'):
            notes.unique_keys([('key',1),('key',2)])

    def test_no_orphan_terms(self):
        data = copy.deepcopy(self.data)
        data['relations']=[e for e in data['relations'] if 'quorum' not in (e['from'],e['to'])]
        with self.assertRaisesRegex(ValueError,'고립된 개념'):
            notes.validate(data)

    def test_reader_and_markdown_share_data(self):
        html = self.out[notes.KO/'index.html']
        embedded = html.split('<script id="data" type="application/json">',1)[1].split('</script>',1)[0]
        self.assertEqual(json.loads(embedded), self.data)
        self.assertNotIn('<',embedded)
        toc = self.out[notes.KO/'README.md']
        for k in notes.IDS:
            self.assertEqual(toc.count(notes.anchors(k)), 1)
            self.assertIn('chapters/'+k+'.md', toc)
            self.assertIn(self.edition.articles[k]['expect'], self.out[notes.KO/'chapters'/(k+'.md')])

    def test_relative_links_and_bad_anchor(self):
        self.assertGreater(notes.check_links(self.out),0)
        broken = self.out.copy()
        broken[notes.ROOT/'Readme.md'] += '[잘못된 경로](ontology/concepts.md#s-nothing)'
        with self.assertRaisesRegex(ValueError,'앵커 오류'):
            notes.check_links(broken)

    def test_checked_in_edition_is_current(self):
        for path, content in self.out.items():
            with self.subTest(path=path.name):
                self.assertTrue(path.read_bytes()==content.encode('utf-8'), 'python3 tools/notes.py build')


if __name__ == '__main__':
    unittest.main(verbosity=2)
