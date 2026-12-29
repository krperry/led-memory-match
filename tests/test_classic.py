"""The four games of the original."""
from collections import Counter

import pygame
import pytest
from helpers import make_app, run_for

from classic import (BRIDGE, CORNERS, GREEN, MATCHING, PLACES, READY, RED,
                     SANDWICH, SQUARE, PairMatch)
from game import PICK, SHOW
from handheld import KINDS
from players import OVER
from sounds import NAMES


def ready(kind=MATCHING, red=(), green=(), two=True):
    game = PairMatch(kind, two, 5)
    game.start(RED)
    game.owner = {**dict.fromkeys(red, RED), **dict.fromkeys(green, GREEN)}
    game.take_events()
    return game


def give(game, first, second):
    """Let these two panels be a pair, and open them."""
    game.hides[first] = game.hides[second] = 0
    game.pick(first)
    game.pick(second)


def test_the_panels():
    assert len(PLACES) == 32 and not set(CORNERS) & set(PLACES)
    for seed in range(20):
        game = PairMatch(seed=seed)
        assert Counter(game.hides.values()) == dict.fromkeys(range(8), 4)


def test_who_begins():
    assert PairMatch().actor == GREEN            # the machine
    game = PairMatch(two=True)
    assert game.state == READY and not game.pick((1, 1))
    game.start(GREEN)
    assert game.actor == GREEN and game.human_turn


def test_sandwich_in_all_lines():
    """The picture in the manual: a column of three and a row of two."""
    game = ready(SANDWICH, [(0, 2), (3, 0), (4, 5)],
                 [(1, 2), (2, 2), (3, 2), (4, 3), (4, 4), (2, 5)])
    give(game, (4, 2), (1, 4))
    assert game.points(RED) == 10 and game.owner[2, 5] == GREEN
    game = ready(SANDWICH, [(1, 1)], [(2, 2)])
    give(game, (3, 3), (5, 1))
    assert game.owner[2, 2] == RED


def test_a_gap_is_no_sandwich():
    game = ready(SANDWICH, [(1, 1)], [(1, 2)])
    give(game, (1, 4), (5, 1))
    assert game.owner[1, 2] == GREEN


def test_bridge():
    """The picture in the manual: from the top to the bottom."""
    game = ready(BRIDGE, [(0, 3), (1, 2), (1, 3), (2, 2), (3, 3), (3, 4),
                          (4, 0), (4, 4)])
    give(game, (3, 2), (5, 4))
    assert game.state == OVER
    assert game.events[-1] == ("game over", "bridge", RED)
    game = ready(BRIDGE, [(2, c) for c in range(5)])
    give(game, (2, 5), (0, 1))
    assert game.state == OVER
    game = ready(BRIDGE, [(0, 1), (1, 2), (2, 3), (3, 4)])   # only corners
    give(game, (4, 5), (5, 4))
    assert game.state == PICK


def test_square():
    """The two pictures in the manual."""
    game = ready(SQUARE, [(1, 3), (1, 4), (2, 3), (3, 5)])
    give(game, (2, 4), (4, 0))
    assert game.events[-1] == ("game over", "square", RED)
    game = ready(SQUARE, [(1, 3), (1, 4), (2, 3), (2, 2)])
    give(game, (2, 4), (4, 0))
    assert game.state == PICK


def test_a_wrong_pair_goes_dark():
    game = ready()
    game.hides[1, 1], game.hides[1, 2] = 0, 1
    game.pick((1, 1))
    assert not game.pick((1, 1))
    game.pick((1, 2))
    assert game.state == SHOW and not game.pick((3, 3))
    game.update(1.3)
    assert game.open == [] and game.actor == GREEN


@pytest.mark.parametrize("kind", (MATCHING, SANDWICH, BRIDGE, SQUARE))
def test_whole_games(kind):
    for seed in range(15):
        game = PairMatch(kind, False, seed, seed % 3, 0.02)
        game.close = 0.02
        for _ in range(9000):
            if game.state == OVER:
                break
            if game.human_turn:
                game.pick(game.dice.choice([
                    p for p in PLACES if p not in game.owner
                    and p not in game.open]))
            game.update(0.03)
        assert game.state == OVER
        why = game.events[-1][1]
        assert why != "all" or len(game.owner) == 32


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "original")
    return app


def wait(app):
    for _ in range(4000):
        app.update(0.05)
        g = app.game
        if not app.pending and not g.moving and (
                g.human_turn or g.state in (OVER, READY)):
            return
    pytest.fail("still moving")


@pytest.mark.parametrize("line", KINDS)
def test_a_game_by_ear(app, line):
    app.start_play(line, 3)
    g, sides = app.game, set()
    wait(app)
    for turn in range(400):
        if g.state == OVER:
            break
        if g.owner:
            sides |= set(g.owner.values())
        for key in app.now.questions():
            app.key(key)
        free = [p for p in PLACES if p not in g.owner and p not in g.open]
        if g.open:                               # a person who remembers
            free = [p for p in free if g.hides[p] == g.hides[g.open[0]]
                    and turn % 3] or free
        app.now.cursors[RED] = free[turn % len(free)]
        app.key(pygame.K_RETURN)
        app.draw()
        wait(app)
    assert g.state == OVER and "ed " in app.spoken[-1]
    assert sides == {RED, GREEN}


def test_the_cursor_and_the_corners(app):
    app.start_play("Pair Matching", 3)
    wait(app)
    app.now.cursors[RED] = (0, 1)
    app.key(pygame.K_LEFT)                       # a corner has no panel
    assert app.now.at == (0, 1) and app.spoken[-1].startswith("B 1")
    app.key(pygame.K_DOWN)
    app.key(pygame.K_HOME)
    assert app.spoken[-1].startswith("A 2")


@pytest.mark.parametrize("tell", ("sounds", "words", "sounds and words"))
@pytest.mark.parametrize("line", ("Pair Matching", "Memory"))
def test_sounds_or_words(app, line, tell):
    app.set_option("Behind the panels", "sounds")
    app.set_option("Sounds or words", tell)
    app.start_play(line, 3)
    wait(app)
    app.spoken.clear()
    app.played.clear()
    place = next(p for p in app.game.places if p not in app.game.owner)
    app.now.cursors[app.now.hand] = place
    app.key(pygame.K_RETURN)
    wait(app)
    app.key(pygame.K_o)
    app.draw()
    word = NAMES[app.game.hides[place]]
    assert (word in " ".join(app.spoken).lower()) == (tell != "sounds")
    assert any(e[1] == "panel" for e in app.played) == (tell != "words")


def test_the_words_of_the_machine_are_not_cut_off(app):
    """Each word goes to the screen reader, and has time to be spoken."""
    app.set_option("Sounds or words", "words")
    app.start_play("Pair Matching", 3)
    said = []                            # when, and what
    app.speaker = lambda text, interrupt=True: said.append(
        (app.game.ticks / 100, text))
    while app.game.state != PICK or not app.game.human_turn:
        run_for(app, 0.05, 0.05)
    run_for(app, 1, 0.05)
    opened = [(when, text) for when, text in said
              if any(word in text for word in NAMES)]
    assert len(opened) >= 2
    for (when, text), (later, _) in zip(said, said[1:]):
        if any(word in text for word in NAMES):
            assert later - when > 1.5, text


def test_two_people(app):
    app.set_option("People", "2")
    app.start_play("Pair Matching", 3)
    wait(app)
    assert "G for green" in app.spoken[-1]
    app.key(pygame.K_g)
    run_for(app, 1, 0.05)
    assert app.game.actor == GREEN and "Green's turn" in app.spoken[-1]
