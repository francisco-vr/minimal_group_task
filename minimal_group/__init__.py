"""
Minimal group paradigm (Klee vs. Kandinsky).

Participants see 5 pairs of paintings, each pair with one painting by Paul Klee
and one by Wassily Kandinsky, and pick the one they prefer. Their choices are
then used to assign them to "Team Klee" or "Team Kandinsky".

After this app, every participant has `participant.team` set to 'klee' or
'kandinsky', so any later app in the session can use it.

Session config options (all optional):
    language          'es' (default) or 'en'
    assignment        'balanced' (default): teams of equal size, ranked by
                      preference for Kandinsky (ties broken at random).
                      'majority': each participant joins the artist they chose
                      most often (teams may be unequal).
    randomize_order   False (default): pairs are shown in the original order.
                      True: pair order is shuffled for each participant.
    randomize_sides   False (default): each painting appears on the same side as
                      in the original study. True: sides are shuffled.
"""

from otree.api import *
import json
import random

doc = """
Minimal group paradigm based on preferences for paintings by Paul Klee and
Wassily Kandinsky (Tajfel et al., 1971).
"""


class C(BaseConstants):
    NAME_IN_URL = 'minimal_group'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

    KANDINSKY = 'kandinsky'
    KLEE = 'klee'

    # The 5 pairs, in the original order. 'kandinsky_left' is the side on which
    # the Kandinsky painting was shown in the original study.
    PAIRS = [
        dict(kandinsky='paintings/kandinsky1_color_study.jpg',
             klee='paintings/klee1_castle_and_sun.jpg',
             kandinsky_left=True),
        dict(kandinsky='paintings/kandinsky2_several_circles.jpg',
             klee='paintings/klee2.jpg',
             kandinsky_left=False),
        dict(kandinsky='paintings/kandinsky3_composition_x.jpg',
             klee='paintings/klee3_full_moon.jpg',
             kandinsky_left=False),
        dict(kandinsky='paintings/kandinsky4_accent_in_pink.jpg',
             klee='paintings/klee4_with_the_rainbow.jpg',
             kandinsky_left=True),
        dict(kandinsky='paintings/kandinsky5_yellow_red_blue.jpg',
             klee='paintings/klee5_rising_sun.jpg',
             kandinsky_left=True),
    ]
    NUM_PAIRS = 5


TEXTS = dict(
    es=dict(
        instructions_title='Instrucciones',
        instructions=[
            'A continuación se le mostrarán 5 pares de pinturas de dos artistas: '
            'Klee y Kandinsky. En cada par, elija la pintura que prefiera haciendo '
            'click sobre ella.',
            'Usaremos sus elecciones para asignarle a uno de dos equipos, según '
            'el artista que prefiera.',
        ],
        pair_title='Par {n} de {total}',
        pair_question='Por favor elija cuál pintura prefiere haciendo click en la opción "A" o "B".',
        result_title='Su equipo',
        result_kandinsky='Según sus elecciones, usted prefiere las pinturas de Kandinsky.',
        result_klee='Según sus elecciones, usted prefiere las pinturas de Klee.',
        team_kandinsky='Usted es miembro del <strong>equipo Kandinsky</strong>.',
        team_klee='Usted es miembro del <strong>equipo Klee</strong>.',
    ),
    en=dict(
        instructions_title='Instructions',
        instructions=[
            'You will now see 5 pairs of paintings by two artists: Klee and '
            'Kandinsky. For each pair, choose the painting you prefer by '
            'clicking on it.',
            'We will use your choices to assign you to one of two teams, based '
            'on which artist you prefer.',
        ],
        pair_title='Pair {n} of {total}',
        pair_question='Please choose the painting you prefer by clicking on option "A" or "B".',
        result_title='Your team',
        result_kandinsky='Based on your choices, you prefer the paintings by Kandinsky.',
        result_klee='Based on your choices, you prefer the paintings by Klee.',
        team_kandinsky='You are a member of <strong>Team Kandinsky</strong>.',
        team_klee='You are a member of <strong>Team Klee</strong>.',
    ),
)


def texts(player):
    return TEXTS[player.session.config.get('language', 'es')]


def artist_field():
    return models.StringField(choices=[C.KANDINSKY, C.KLEE])


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    # Chosen artist for each pair. pair1 always refers to the first pair in
    # C.PAIRS, whatever order it was shown in.
    pair1 = artist_field()
    pair2 = artist_field()
    pair3 = artist_field()
    pair4 = artist_field()
    pair5 = artist_field()

    # Presentation details (useful when randomize_order / randomize_sides is on)
    pair_order = models.StringField(doc='JSON list: pair numbers in the order shown')
    kandinsky_left = models.StringField(doc='JSON list: True if Kandinsky was on the left, per pair')

    count_kandinsky = models.IntegerField()
    count_klee = models.IntegerField()
    team = models.StringField(choices=[C.KANDINSKY, C.KLEE])


# FUNCTIONS
def creating_session(subsession: Subsession):
    config = subsession.session.config
    for p in subsession.get_players():
        order = list(range(1, C.NUM_PAIRS + 1))
        if config.get('randomize_order', False):
            random.shuffle(order)
        if config.get('randomize_sides', False):
            sides = [random.choice([True, False]) for _ in C.PAIRS]
        else:
            sides = [pair['kandinsky_left'] for pair in C.PAIRS]
        p.pair_order = json.dumps(order)
        p.kandinsky_left = json.dumps(sides)


def pair_for_page(player: Player, position: int):
    """Return (pair number, field name, left/right images) for the page at `position` (1-5)."""
    pair_num = json.loads(player.pair_order)[position - 1]
    pair = C.PAIRS[pair_num - 1]
    kandinsky_left = json.loads(player.kandinsky_left)[pair_num - 1]
    kandinsky = dict(image=pair['kandinsky'], value=C.KANDINSKY)
    klee = dict(image=pair['klee'], value=C.KLEE)
    left, right = (kandinsky, klee) if kandinsky_left else (klee, kandinsky)
    return pair_num, f'pair{pair_num}', left, right


def assign_teams(subsession: Subsession):
    players = subsession.get_players()
    for p in players:
        choices = [getattr(p, f'pair{i}') for i in range(1, C.NUM_PAIRS + 1)]
        p.count_kandinsky = choices.count(C.KANDINSKY)
        p.count_klee = choices.count(C.KLEE)

    method = subsession.session.config.get('assignment', 'balanced')

    if method == 'majority':
        for p in players:
            p.team = C.KANDINSKY if p.count_kandinsky > p.count_klee else C.KLEE
    else:
        # Balanced: rank by preference for Kandinsky (random tie-break) and
        # put the top half on Team Kandinsky. With an odd number of
        # participants, the extra member goes to a random team.
        ranked = players[:]
        random.shuffle(ranked)
        ranked.sort(key=lambda p: p.count_kandinsky, reverse=True)
        n_kandinsky = len(ranked) // 2
        if len(ranked) % 2 == 1 and random.random() < 0.5:
            n_kandinsky += 1
        for i, p in enumerate(ranked):
            p.team = C.KANDINSKY if i < n_kandinsky else C.KLEE

    for p in players:
        p.participant.team = p.team


# PAGES
class Instructions(Page):
    @staticmethod
    def vars_for_template(player: Player):
        return dict(t=texts(player))


class PaintingPair(Page):
    template_name = 'minimal_group/PaintingPair.html'
    form_model = 'player'
    position = 0  # set in subclasses

    @classmethod
    def get_form_fields(cls, player: Player):
        return [pair_for_page(player, cls.position)[1]]

    @classmethod
    def vars_for_template(cls, player: Player):
        pair_num, field, left, right = pair_for_page(player, cls.position)
        t = texts(player)
        return dict(
            t=t,
            field=field,
            left=left,
            right=right,
            title=t['pair_title'].format(n=cls.position, total=C.NUM_PAIRS),
        )


class Pair1(PaintingPair):
    position = 1


class Pair2(PaintingPair):
    position = 2


class Pair3(PaintingPair):
    position = 3


class Pair4(PaintingPair):
    position = 4


class Pair5(PaintingPair):
    position = 5


class AssignTeams(WaitPage):
    wait_for_all_groups = True
    after_all_players_arrive = 'assign_teams'


class TeamResult(Page):
    @staticmethod
    def vars_for_template(player: Player):
        return dict(t=texts(player))


page_sequence = [Instructions, Pair1, Pair2, Pair3, Pair4, Pair5, AssignTeams, TeamResult]
