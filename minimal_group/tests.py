from otree.api import Bot, Submission, expect
import random
from . import *


class PlayerBot(Bot):
    def play_round(self):
        yield Instructions
        for page in [Pair1, Pair2, Pair3, Pair4, Pair5]:
            field = page.get_form_fields(self.player)[0]
            yield Submission(page, {field: random.choice([C.KANDINSKY, C.KLEE])}, check_html=False)
        expect(self.player.team, 'in', [C.KANDINSKY, C.KLEE])
        expect(self.player.count_kandinsky + self.player.count_klee, C.NUM_PAIRS)
        yield TeamResult
