import unittest
import study


class StudyTests(unittest.TestCase):
    def test_report(self):
        import report
        rows = study.analyze()
        report.validate(rows)
        self.assertGreater(len(rows), 0)

    def test_card_and_date_isolation(self):
        items=[(1,'a','x',50),(1,'a','x',100),(1,'a','y',50),(1,'b','x',50),(1,'a','x',200)]
        self.assertEqual(study.screen(items,200),[(1,2,1,4,5)])
