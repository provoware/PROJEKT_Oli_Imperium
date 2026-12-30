"""Strict causal gate: the positive control needs actual ordered protocol evidence."""
import unittest
from diagnose_native_picker_strategies_v194 import assert_acknowledged_protocol


class PickerProtocolTests(unittest.TestCase):
    def row(self):
        return {"result": "PASS", "enterBeforeAck": False,
                "events": ["interceptionSend", "interceptionAck", "keySend",
                           "rawFileChooser", "keyAck"]}

    def report(self, row):
        return {"failed": 0, "cases": [row]}

    def test_real_order_passes(self):
        assert_acknowledged_protocol(self.report(self.row()))

    def test_missing_raw_event_blocks(self):
        row = self.row()
        row["events"].remove("rawFileChooser")
        with self.assertRaises(ValueError):
            assert_acknowledged_protocol(self.report(row))

    def test_key_before_ack_blocks_even_if_result_passed(self):
        row = self.row()
        row["events"] = ["interceptionSend", "keySend", "interceptionAck",
                         "rawFileChooser", "keyAck"]
        with self.assertRaises(ValueError):
            assert_acknowledged_protocol(self.report(row))

    def test_empty_or_failed_report_blocks(self):
        for report in ({"failed": 0, "cases": []},
                       {"failed": 1, "cases": [self.row()]}):
            with self.assertRaises(ValueError):
                assert_acknowledged_protocol(report)
