import io
import json
import unittest
from unittest.mock import patch
import main

class Tests(unittest.TestCase):
    @patch.object(main, "urlopen")
    def test_original_models(self, call):
        call.return_value.__enter__.return_value = io.BytesIO(json.dumps({"message":{"content":"review"}}).encode())
        messages = [{"role":"system","content":"review"},{"role":"user","content":"idea"}]
        self.assertEqual(main.generate("technical",messages),"review")
        req=call.call_args.args[0]
        self.assertEqual(json.loads(req.data)["model"],"phi4-mini")
        self.assertEqual(req.full_url,"http://127.0.0.1:11434/api/chat")
    @patch.object(main, "urlopen")
    def test_invalid_inputs(self,call):
        with self.assertRaises(ValueError): main.generate("unknown",[])
        with self.assertRaises(ValueError): main.generate("research",[])
        call.assert_not_called()
