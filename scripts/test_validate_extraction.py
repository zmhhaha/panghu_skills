"""Regression checks for the evaluation catalog and its evidence bindings."""
import unittest

import validate_extraction as audit


class CatalogChecks(unittest.TestCase):
    def setUp(self):
        self.catalog = audit.document(audit.ROOT, 'catalog.json')
        self.rows = {row['id']: row for row in self.catalog['skills']}

    def test_review_inventory_and_sources(self):
        results = audit.verify_catalog(self.catalog)
        self.assertEqual(len(results), 11)
        self.assertEqual(sum(r.get('original_excerpts', 0) for r in results), 35)
        self.assertEqual({r['id'] for r in results}, {
            'script-editorial-review', 'storyboard-editorial-review', 'visual-aesthetics-review',
            'art-design-review', 'character-performance-review',
            'production-review', 'effect-review', 'capability-review', 'narration-blind-review',
            'picture-learning-review', 'video-learning-review'})

    def test_old_combined_review_cannot_replace_the_script_review(self):
        self.rows['script-editorial-review']['id'] = 'joint-plan-editorial-review'
        with self.assertRaisesRegex(ValueError, 'unexpected evaluation Skill set'):
            audit.verify_catalog(self.catalog)

    def test_duplicate_skill_rejected(self):
        self.catalog['skills'].append(self.rows['visual-aesthetics-review'])
        with self.assertRaisesRegex(ValueError, 'duplicate catalog Skill'):
            audit.verify_catalog(self.catalog)

    def test_authored_criteria_cannot_replace_a_source_extraction(self):
        self.rows['production-review']['content_origin'] = 'authored'
        with self.assertRaisesRegex(ValueError, 'unexpected extraction origin'):
            audit.verify_catalog(self.catalog)

    def test_required_files_and_case_references_are_checked(self):
        for skill, suffix in (('visual-aesthetics-review', 'positive-cases.md'),
                              ('art-design-review', 'guidance.md'),
                              ('character-performance-review', 'calibration.md'),
                              ('script-editorial-review', 'negative-cases.md'),
                              ('effect-review', 'calibration.md'),
                              ('narration-blind-review', 'protocol.md')):
            with self.subTest(skill=skill):
                index = self.rows[skill]
                root = audit.ROOT / index['path']
                row = next(r for r in index['files'] if r['path'].endswith(suffix))
                row['sha256'] = '0' * 64
                with self.assertRaisesRegex(ValueError, 'content changed'):
                    audit.verify(root, index)
                index['files'].remove(row)
                with self.assertRaisesRegex(ValueError, 'missing, duplicate'):
                    audit.verify(root, index)

    def test_provenance_cannot_drop_case_even_if_catalog_hashes_are_correct(self):
        for skill in ['production-review', 'storyboard-editorial-review', 'picture-learning-review']:
            with self.subTest(skill=skill):
                index = self.rows[skill]
                package = audit.ROOT / index['path']
                meta = audit.document(package, 'provenance.json')
                files = meta.get('outputs', meta.get('authored_references'))
                files.remove(next(row for row in files if row['path'] == 'references/calibration.md'))
                with self.assertRaisesRegex(ValueError, 'missing, duplicate'):
                    if 'source_commit' in index:
                        audit.verify_extraction(package, index, meta, None)
                    else:
                        audit.verify_authored(package, index, meta)

    def test_authored_versions_must_match(self):
        row = self.rows['storyboard-editorial-review']
        row['version'] = 'stale'
        with self.assertRaisesRegex(ValueError, 'version mismatch'):
            audit.verify(audit.ROOT / row['path'], row)

    def test_studio_decision_markers_in_runtime_guidance_and_cases(self):
        # The host appends guidance and examples to the prompt. SKILL.md is archived.
        for skill in ('art-design-review', 'character-performance-review'):
            with self.subTest(skill=skill):
                root = audit.ROOT / self.rows[skill]['path']
                guidance = audit.file(root, 'references/guidance.md').decode('utf8')
                self.assertIn('【风格评分 A/B/C】', guidance)
                for label, cases in (('保留', 'positive-cases'), ('修订', 'negative-cases'),
                                     ('补看', 'calibration'), ('技术阻断', 'calibration')):
                    marker = f'【{label}】'
                    self.assertIn(marker, guidance)
                    document = audit.file(root, f'references/{cases}.md').decode('utf8')
                    self.assertIn(marker, document)


    def test_structural_review_contract_reaches_runtime_material(self):
        for skill, runtime in (('character-performance-review', 'guidance.md'),
                               ('production-review', 'calibration.md')):
            with self.subTest(skill=skill):
                root = audit.ROOT / self.rows[skill]['path']
                text = audit.file(root, 'references/' + runtime).decode('utf8')
                for requirement in ('【人物结构】', '`problem`', 'schema and fields unchanged',
                                    'authorized review scope', 'camera motion',
                                    'missing frames', 'pen-only check', 'book turning',
                                    'without prescribing an implementation'):
                    self.assertIn(requirement, text)
                for case in ('calibration', 'positive-cases', 'negative-cases'):
                    evidence = audit.file(root, 'references/' + case + '.md').decode('utf8')
                    self.assertIn('Synthetic', evidence)
                    self.assertIn('pen', evidence)
                # Original formal review extraction remains byte-verified by the auditor.
                audit.verify(root, self.rows[skill])

if __name__ == '__main__':
    unittest.main()
