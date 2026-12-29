"""Pairs with shapes, cards and sounds, and the computer's memory."""
import random
from collections import Counter

import pygame
import pytest
from helpers import make_app, run_for

from game import PICK, SHOW, Pairs, deal, grid
from main import App
from players import OVER


def make(**how):
    game = Pairs(grid(2, 2), "ABAB", **how)
    game.begin(0)
    return game


def test_the_deal():
    for count, kinds in ((16, 8), (24, 8), (36, 18)):
        found = Counter(deal(random.Random(3), count, list(range(kinds))))
        assert sum(found.values()) == count
        assert all(n % 2 == 0 for n in found.values())
    assert deal(random.Random(3), 16, list(range(8))) == deal(
        random.Random(3), 16, list(range(8)))


def test_alone():
    game = make()
    game.pick((0, 0))
    assert not game.pick((0, 0))                 # the same one
    game.pick((0, 1))
    assert game.state == SHOW
    assert not game.pick((1, 0))                 # no third one
    game.go_on()
    assert game.state == PICK and not game.open
    game.pick((0, 0))
    game.pick((1, 0))
    assert not game.pick((0, 0))                 # gone
    game.pick((0, 1))
    game.pick((1, 1))
    assert game.state == OVER and (game.turns, game.misses) == (3, 1)


def test_two_players():
    game = make(names=("A", "B"))
    game.pick((0, 0))
    game.pick((1, 0))
    assert game.actor == 0 and game.points(0) == 2   # goes again
    game.pick((0, 1))
    game.pick((1, 1))
    assert game.events[-1] == ("game over", "all", 0)
    game = make(names=("A", "B"))
    game.owner = {(0, 0): 1, (1, 0): 1}
    game.pick((0, 1))
    game.pick((1, 1))
    assert game.events[-1] == ("game over", "all", None)


def test_limits():
    game = make(misses=1)
    game.pick((0, 0))
    game.pick((0, 1))
    assert game.events[-1] == ("game over", "misses", None)
    game = make(seconds=5)
    game.update(9)                               # not before the first
    assert game.state == PICK
    game.pick((0, 0))
    for _ in range(60):
        game.update(0.1)
    assert game.events[-1] == ("game over", "time", None)


def test_the_computer_remembers_by_level():
    turns = []
    for level in range(3):
        total = 0
        for seed in range(12):
            dice = random.Random(seed)
            game = Pairs(grid(4, 4), deal(dice, 16, list(range(8))),
                         computer=0, seed=seed, level=level, pace=0.01,
                         close=0.01)
            game.begin(0)
            while game.state != OVER:
                game.update(0.02)
            total += game.turns
        turns.append(total)
    assert turns[0] > turns[1] > turns[2]


def test_the_computer_does_not_look():
    found = set()
    for swap in range(4):
        game = Pairs(grid(4, 4), "ABCDEFGHABCDEFGH", ("A", "B"), 1, 2)
        game.memory = {(0, 0): "A", (0, 1): "B"}
        game.actor, game.open = 1, [(0, 2)]
        hidden = [p for p in game.places if p not in ((0, 0), (0, 1),
                                                      (0, 2))]
        what = [game.hides[p] for p in hidden]
        random.Random(swap).shuffle(what)
        game.hides.update(zip(hidden, what))
        game.dice.seed(3)
        found.add(game.choose())
    assert len(found) == 1


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.set_option("Game type", "extended")
    return app


@pytest.mark.parametrize("line", [*App.PLAYS])
def test_every_game_starts_asks_and_draws(app, line):
    app.actions()[line]()
    run_for(app, 3, 0.05)
    for key in app.now.questions():
        app.key(key)
        assert len(app.spoken[-1]) > 2
    app.draw()
    app.key(pygame.K_ESCAPE)
    app.key(pygame.K_ESCAPE)
    assert app.page == "game" and app.count_in <= 0


@pytest.mark.parametrize("size, count", (("4 by 4", 16), ("4 by 6", 24),
                                         ("6 by 6", 36)))
@pytest.mark.parametrize("behind", ("shapes", "cards", "sounds"))
def test_a_whole_game_and_no_secrets(app, size, count, behind):
    app.set_option("Size of the board", size)
    app.set_option("Behind the panels", behind)
    app.start_play("Memory", 4)
    g, p = app.game, app.now
    assert len(g.places) == count
    seen = set()
    for place in g.places:                       # look at all the panels
        if place in seen:
            continue
        if g.state == SHOW:
            app.key(pygame.K_RETURN)
        p.cursors[0] = place
        app.spoken.clear()
        app.key(pygame.K_w)
        app.key(pygame.K_b)
        told = " ".join(app.spoken)
        assert behind == "sounds" or p.face(place) not in told
        app.key(pygame.K_RETURN)
        run_for(app, 1, 0.05)
        assert behind == "sounds" or p.face(
            place).lower() in " ".join(app.spoken).lower()
        seen.add(place)
        app.draw()
    while g.state != OVER:                       # then find the pairs
        if g.state == SHOW:
            app.key(pygame.K_RETURN)
        free = [x for x in g.places if x not in g.owner and x not in g.open]
        p.cursors[0] = next(x for x in free if not g.open
                            or g.hides[x] == g.hides[g.open[0]])
        app.key(pygame.K_RETURN)
    run_for(app, 2, 0.05)
    assert "All pairs" in app.spoken[-1] and "best" in app.spoken[-1]


@pytest.mark.parametrize("who", ("against the computer", "two people"))
def test_two_at_the_board(app, who):
    app.set_option("Who plays", who)
    app.set_option("Wrong panels stay open", "1 second")
    app.start_play("Memory", 4)
    g, turn = app.game, 0
    while g.state != OVER and turn < 5000:
        turn += 1
        app.update(0.1)
        if g.human_turn and not g.moving and not app.pending:
            free = [p for p in g.places if p not in g.owner
                    and p not in g.open]
            app.now.cursors[app.now.hand] = free[turn % len(free)]
            app.key(pygame.K_RETURN)
    run_for(app, 2, 0.05)
    assert g.state == OVER and "in" in app.spoken[-1]


def test_the_time_is_told(app):
    app.start_play("Time challenge", 4)
    app.key(pygame.K_RETURN)
    run_for(app, 100, 0.05)
    assert any("30 seconds" in text for text in app.spoken)
    run_for(app, 40, 0.05)
    assert "Time is over" in app.spoken[-1]


def test_the_daily_puzzle_is_the_same(app):
    app.start_play("Daily puzzle", 1)
    first = app.game.hides
    app.start_play("Daily puzzle", 2)
    assert app.game.hides == first
