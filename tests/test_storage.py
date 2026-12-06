"""Offline regression checks: no Gemini, Firestore, or employer submission."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from agent import store, tools

class StorageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        patches = [patch.object(store, '_LOCAL_STORE_PATH', Path(self.temp.name)/'applications.json'),
                   patch.object(store, '_firestore_checked', True),
                   patch.object(store, '_firestore_client', None)]
        for item in patches:
            item.start()
            self.addCleanup(item.stop)

    def test_application_roundtrip(self):
        identifier = tools.save_application(json.dumps({'company':'Example','title':'Analyst'}))
        applications = json.loads(tools.list_past_applications())
        self.assertEqual(applications[0]['id'], identifier)
        self.assertEqual(applications[0]['company'], 'Example')

    def test_followup_persists(self):
        identifier = store.save_application({'company':'Example'})
        followup = store.add_followup(identifier, 5, 'Review status')
        self.assertEqual(store.list_applications()[0]['followup'], followup)

    def test_multiple_records_are_preserved(self):
        store.save_application({'id':'one','company':'First'})
        store.save_application({'id':'two','company':'Second'})
        self.assertEqual({r['id'] for r in store.list_applications()}, {'one','two'})

    def test_invalid_json_is_rejected(self):
        with self.assertRaises(json.JSONDecodeError):
            tools.save_application('{invalid')

if __name__ == '__main__':
    unittest.main()
