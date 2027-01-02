"""Prevent stuck movement and malformed native-control gestures."""
import sys
from pathlib import Path
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from client_session import _execute


class Input:
    def __init__(self, fail=False):
        self.held = set()
        self.dx = self.dy = 0
        self.fail = fail

    def key(self, name, held=False):
        self.held.add(name)

    def release(self, name):
        self.held.remove(name)

    def motion(self, x, y):
        if self.fail:
            raise RuntimeError('connection lost')
        self.dx += x
        self.dy += y


class Gestures(unittest.TestCase):
    def test_movement_and_turn_end_without_stuck_keys(self):
        ui = Input()
        with patch('client_session.time.sleep'):
            _execute(ui, Path('.'), dict(action='gesture', keys=['w', 'space'],
                                        seconds=.3, dx=29, dy=-13))
        self.assertEqual((ui.dx, ui.dy), (29, -13))
        self.assertFalse(ui.held)

    def test_exception_also_releases_all_keys(self):
        ui = Input(fail=True)
        with self.assertRaisesRegex(RuntimeError, 'connection lost'):
            _execute(ui, Path('.'), dict(action='gesture', keys=['w', 'Shift_L'], seconds=.1))
        self.assertFalse(ui.held)

    def test_invalid_input_is_rejected_before_keypress(self):
        for extras in [dict(keys=['w', 'w']), dict(keys=['Return']), dict(seconds=float('nan')),
                       dict(dx=True), dict(dy=1201), dict(seconds=6)]:
            ui = Input()
            with self.subTest(extras=extras), self.assertRaises(ValueError):
                _execute(ui, Path('.'), dict(action='gesture', **extras))
            self.assertFalse(ui.held)

    def test_chord_releases_first_key_if_second_key_is_unknown(self):
        class BadKey(Input):
            def key(self, name, held=False):
                if name == 'unknown':
                    raise RuntimeError('unknown key')
                super().key(name, held)
        ui = BadKey()
        with patch('client_session.time.sleep'), self.assertRaises(RuntimeError):
            _execute(ui, Path('.'), dict(action='chord', keys=['F3', 'unknown']))
        self.assertFalse(ui.held)


if __name__ == '__main__':
    unittest.main()
