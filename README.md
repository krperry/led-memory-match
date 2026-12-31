# LED Memory Match

Finding pairs for blind and sighted players. The original game is Bandai's
Pair Match of 1984: a black pyramid with 32 panels that hide sounds. It was a
game for the ears from the beginning, so everybody plays it in the same way.

The extended games have shapes, cards or sounds, bigger boards, two people, a
time challenge, a game together with the computer, and a new puzzle each day.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-memory-match/releases/latest) and run
it. You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it. If there is no release yet, run it from
the source code.

To run from the source code, install [uv](https://docs.astral.sh/uv/) and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the game by ear.

## How to play

This plays like Bandai's Pair Match of 1984. 32 dark panels hide eight sounds,
and each sound is there four times. The panels are in six rows, 1 to 6, and
six columns, A to F. The four corners have no panel.

Go to a panel with the arrow keys and press Enter for START/SET. You hear its
sound. Then open another one. If both have the same sound, they stay lit in
your colour, and you go on. If not, they go dark and the other player has the
turn.

You are red. Alone you play against the machine, which is green and goes
first. With two people, press Enter to let red begin, or G for green.

Pair Matching: most panels win. Pair Sandwich: panels of the other colour
between two of yours, in any straight line, become yours.

Pair Bridge: the first unbroken bridge of panels side by side, from left to
right or from top to bottom, wins at once. Pair Square: the first square of
two by two panels wins, but no other panel of your colour may be beside it.
Without a winner, most panels win.

On your turn, W tells where you are, O the open panel with its sound, B the
lit panels, and S the score.

Would you like words better? The option Sounds or words lets each panel say a
word, such as bird, in place of its sound or after it. The word is in the
picture too.

| Key | What it does |
|---|---|
| Arrow keys | Go to another panel |
| Home, End | The start or the end of the row |
| Enter or Space | Open this panel, or go on |
| W | Where you are |
| O | The open panels |
| B | The whole board |
| S | Score |
| T | Whose turn |
| G | Green begins, with two people |

These keys work in every game:

| Key | What it does |
|---|---|
| R | What happened last |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game. The mouse can press the keys and
cards in the picture, but is never needed.

## Choose a game

The main menu has Play, Game type, the game, Options, High scores, Settings
and Help. The game remembers what you chose, also the next time you start it.

Game type is original or extended.

### The original games

- **Pair Matching:** game 1: most panels win
- **Pair Sandwich:** game 2: panels between two of yours become yours
- **Pair Bridge:** game 3: the first bridge from side to side wins
- **Pair Square:** game 4: the first free square of four panels wins

Options:

- **People:** 1; 2. At first 1. In the original: 1 plays against the machine.
- **Skill level:** 1; 2; 3. At first 1. In the original: how well the machine
  remembers, from 1 to 3.
- **Sounds or words:** sounds; words; sounds and words. At first sounds. With
  words, a panel says bird in place of the sound of a bird.

### The extended games

- **Memory:** with the options below
- **Time challenge:** all pairs in two minutes
- **Together:** you and the computer help each other, and misses are counted
- **Daily puzzle:** 24 panels with shapes, the same for everybody all day

Options:

- **Size of the board:** 4 by 4; 4 by 6; 6 by 6. At first 4 by 4. For Memory,
  Time challenge and Together.
- **Behind the panels:** shapes; cards; sounds. At first shapes. Shapes, cards
  or sounds.
- **Who plays:** alone; against the computer; two people. At first alone. For
  Memory.
- **Wrong panels stay open:** until Enter; 3 seconds; 1 second. At first until
  Enter. How long you can look at them.
- **Computer players:** easy; regular; hard. At first regular. How well the
  computer remembers.
- **Computer speed:** slow; regular; fast. At first regular. How long the
  computer waits.
- **Sounds or words:** sounds; words; sounds and words. At first sounds. With
  words, a panel says bird in place of the sound of a bird.
- **Practice:** Hear them first.

## How to play the extended games

Each panel hides something, and everything is there twice. Open two panels. If
they are the same, they are gone and you go on. If not, they stay open until
you press Enter, and then close again.

Go to a panel with the arrow keys and press Enter. You hear its place: a
letter for the column and a number for the row. What is behind it is told only
when it is open.

Behind the panels can be shapes, cards or sounds. Two cards of the same rank
and colour are a pair. In the bigger boards a sound can be there four times.
The option Sounds or words turns the sounds into words, such as bird.

Alone you try to need few moves. With two players, a pair brings a point and
another turn. Most pairs win.

Time challenge: find all pairs in two minutes. The time starts with your first
panel. Together: you and the computer take turns and help each other. Too many
misses end the game.

The daily puzzle is the same all day for everybody, with 24 panels and shapes.

| Key | What it does |
|---|---|
| Arrow keys | Go to another panel |
| Home, End | The start or the end of the row |
| Enter or Space | Open this panel, or go on |
| W | Where you are |
| O | The open panels |
| B | The whole board |
| S | Score |
| T | Whose turn |

## Practice

Practice is in Options, when Game type is extended.

- **Hear them first:** eight panels, and all of them are told once before you
  begin

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go to another panel. |
| A | Open this panel, or go on. |
| B | The whole board. |
| X | Where you are. |
| Y | The open panels. |
| Left bumper | Whose turn. |
| Right bumper | Score. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The start of the row; The end of the row; Green begins, with two people. |

### Memory

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Go to another panel. |
| A | Open this panel, or go on. |
| B | The whole board. |
| X | Where you are. |
| Y | The open panels. |
| Left bumper | Whose turn. |
| Right bumper | Score. |
| Right stick, up and down | Choose one of these, and press the stick to do it: The start of the row; The end of the row. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Memory
Match`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech. Then it plays like the handheld.
- Game sounds: on or off. These are all the other sounds in a game.
- Announcements: full, short or off
- Speakers: stereo or mono
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works. Leaving the window stops the game.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them with
Windows speech:

    uv run make_announcement.py

To use a better voice, record the words and the last line as two 16-bit WAV
files:

    uv run make_announcement.py --voice words.wav --call shout.wav

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDMemoryMatchSetup-<version>.exe` with Inno Setup 6. If Inno
Setup is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

## Files

- `game.py`: finding pairs, and the computer's memory
- `classic.py`: the four games of the original, after its manual
- `handheld.py`: keys and words for all panels, and the original
- `tables.py`: the games with shapes, cards and sounds
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: the menus, options and high scores
- `cards.py`: cards: their names and how they look
- `tablesounds.py`: sounds that several games share
- `players.py`: one running game, and the app around it
- `engine.py`: the steady clock under the rules
- `gamemenu.py` and `shell.py`: menus, speech, settings and the window
- `picture.py`, `device.py` and `panel.py`: the drawing
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Memory Match is open source under the [MIT License](LICENSE). It is by Ken
Perry and builds on [LED Baseball](https://github.com/krperry/led-baseball)
and [LED Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Bandai, and contains no part
of its programs, manuals, recordings or artwork.
