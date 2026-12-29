#!/usr/bin/env python3
"""S50: two separately green atoms must not add a second request together."""

import unittest


class CountingTransport:
    def __init__(self):
        self.requests = []

    def send(self, payload):
        self.requests.append(payload)


def save(record, transport, on_saved=lambda record, transport: None):
    """Atom 1: saving sends the record once, then runs the completion hook."""
    transport.send(record)
    on_saved(record, transport)
    return "saved"


def sync_after_save(record, transport):
    """Atom 2: the completion hook makes sure the record reaches the server."""
    transport.send(record)


class CallCounterTests(unittest.TestCase):
    def requests_of(self, action):
        transport = CountingTransport()
        action({"id": 1}, transport)
        return len(transport.requests)

    def test_each_atom_is_green_on_its_own(self):
        self.assertEqual(self.requests_of(save), 1)
        self.assertEqual(self.requests_of(sync_after_save), 1)

    def test_combination_is_detected_despite_a_correct_final_state(self):
        transport = CountingTransport()
        self.assertEqual(save({"id": 1}, transport, sync_after_save), "saved")
        self.assertEqual(len(transport.requests), 2)

    def test_positive_control_sends_exactly_once(self):
        self.assertEqual(self.requests_of(lambda record, transport: save(record, transport)), 1)


if __name__ == "__main__":
    unittest.main()
