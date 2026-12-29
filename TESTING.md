# Testing

## Automatic tests

    uv run pytest

- `tests/test_classic.py`: the four games of the original, with the pictures
  of the manual
- `tests/test_game.py`: pairs, limits, the computer's memory and the boards
- `tests/test_shell.py`, `tests/test_menu.py` and
  `tests/test_sound_switches.py`: menus, settings, speech, stopping, high
  scores and missing sound devices

They use dummy sound and video devices, and also run on GitHub for every push.
The build script starts the compiled game with `--self-test`, which checks its
files, its sound device and its speech libraries.

## What the tests of this game cover

- Each kind of hidden thing in pairs, and the same deal from the same number
- The same panel twice, a third panel, and panels that are gone
- Another turn after a pair, ties, and limits of time and misses
- Sandwiches, bridges and squares as in the manual's pictures
- Whole games on all boards
- That closed panels are never told and never used by the computer

## Tests that need a person

None of these had been done when version 1.0.0 was made.

- [ ] JAWS: every menu, a whole game, every question key
- [ ] NVDA: the same
- [ ] Windows speech with no screen reader running: the same
- [ ] A Monarch or another braille display
- [ ] Learn the sounds from scratch with ACCESSIBILITY.md
- [ ] A whole game in mono with one ear
- [ ] A whole game by keyboard with the screen off
- [ ] A blind and a sighted player taking turns
- [ ] Whether any sound is unpleasant, too loud or hides another
- [ ] Install, play and uninstall on a clean computer
- [ ] High contrast and full screen, by a player with low vision

## Known limits

- The delay from a key press to the sound was not measured.
- The installer is not signed.
- Linux and macOS have not been tried.
