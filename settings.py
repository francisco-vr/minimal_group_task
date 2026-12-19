from os import environ

SESSION_CONFIGS = [
    dict(
        name='minimal_group',
        display_name='Minimal group paradigm (Klee vs. Kandinsky), Spanish',
        app_sequence=['minimal_group'],
        num_demo_participants=6,
        language='es',
        assignment='balanced',
        randomize_order=False,
        randomize_sides=False,
    ),
    dict(
        name='minimal_group_en',
        display_name='Minimal group paradigm (Klee vs. Kandinsky), English',
        app_sequence=['minimal_group'],
        num_demo_participants=6,
        language='en',
        assignment='balanced',
        randomize_order=False,
        randomize_sides=False,
    ),
]

SESSION_CONFIG_DEFAULTS = dict(
    real_world_currency_per_point=1.00, participation_fee=0.00, doc=""
)

# Set by the minimal_group app: 'klee' or 'kandinsky'. Available to any later app.
PARTICIPANT_FIELDS = ['team']
SESSION_FIELDS = []

# ISO-639 code, e.g. 'en', 'es', 'de'
LANGUAGE_CODE = 'es'

REAL_WORLD_CURRENCY_CODE = 'USD'
USE_POINTS = True

ROOMS = []

ADMIN_USERNAME = 'admin'
# For security, set the admin password in an environment variable
ADMIN_PASSWORD = environ.get('OTREE_ADMIN_PASSWORD')

DEMO_PAGE_INTRO_HTML = """
Minimal group paradigm based on preferences for paintings by Paul Klee and Wassily Kandinsky.
"""

SECRET_KEY = environ.get('OTREE_SECRET_KEY', 'change-me-in-production')

INSTALLED_APPS = ['otree']
