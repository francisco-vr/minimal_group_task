# Minimal Group Paradigm: Klee vs. Kandinsky (oTree)

![oTree](https://img.shields.io/badge/oTree-5.10.4-blue)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![License: GPL v3](https://img.shields.io/badge/License-GPLv3-green.svg)
![Languages](https://img.shields.io/badge/interface-ES%20%7C%20EN-orange)

This is a ready-to-use [oTree](https://www.otree.org/) implementation of the **minimal group paradigm**, based on preferences for paintings by **Paul Klee** and **Wassily Kandinsky** (Tajfel et al., 1971).

The Klee/Kandinsky procedure is widely used in the literature, but **published studies rarely report which paintings were shown**. Here you'll find the **full set of 5 painting pairs**, documented and matched so the two paintings in each pair look similar to each other. That way, anyone can replicate the procedure or reuse it as the first stage of their own experiment.

---

## Contents

- [How it works](#how-it-works)
- [The paintings](#the-paintings)
- [Requirements](#requirements)
- [Installation and local use](#installation-and-local-use)
- [Configuration](#configuration)
- [Using it as the first stage of another experiment](#using-it-as-the-first-stage-of-another-experiment)
- [Data](#data)
- [Origin](#origin)
- [License](#license)
- [Suggested citation](#suggested-citation)
- [References](#references)

---

## How it works

1. **Instructions.** Participants are told they will see 5 pairs of paintings by Klee and Kandinsky and will be assigned to a team based on their preferences.
2. **5 painting pairs.** Each pair has one Kandinsky and one Klee. Participants click the painting they prefer (option "A" or "B"). Artist names are **not** shown next to the paintings.
3. **Team assignment.** Once everyone has finished, each participant is assigned to **Team Kandinsky** or **Team Klee** (see [Assignment rule](#assignment-rule)).
4. **Result.** Each participant sees which artist they prefer and which team they belong to.

The whole task takes about 2–3 minutes.

---

## The paintings

![The five painting pairs](docs/painting_pairs.jpg)

Pairs are shown in this order, and the A/B position of each painting matches the original study. Both can be randomized (see [Configuration](#configuration)).

| Pair | Kandinsky | Klee | Original position (A / B) |
|:---:|---|---|:---:|
| 1 | *Color Study: Squares with Concentric Circles* (*Farbstudie – Quadrate mit konzentrischen Ringen*), 1913. Lenbachhaus, Munich | *Castle and Sun* (*Burg und Sonne*), 1928. Private collection | Kandinsky / Klee |
| 2 | *Several Circles* (*Einige Kreise*), 1926. Solomon R. Guggenheim Museum, New York | ✏️ *Title, year and collection to confirm* (`klee2.jpg`) | Klee / Kandinsky |
| 3 | *Composition X*, 1939. Kunstsammlung Nordrhein-Westfalen, Düsseldorf | *Full Moon* (*Vollmond*), 1919. Pinakothek der Moderne, Munich | Klee / Kandinsky |
| 4 | *Accent in Pink* (*Akzent in Rosa*), 1926. Centre Pompidou, Paris | *With the Rainbow* (*Mit dem Regenbogen*). Oil on canvas. ✏️ *Year and collection to confirm* | Kandinsky / Klee |
| 5 | *Yellow-Red-Blue* (*Gelb-Rot-Blau*), 1925. Centre Pompidou, Paris | *Rising Sun*, 1907. Gouache. ✏️ *Collection to confirm* | Kandinsky / Klee |

The image files are in [`_static/paintings/`](_static/paintings/).

**How the pairs were built.** The paintings were chosen and matched by hand so that the two in each pair are as similar as possible in palette, composition and level of abstraction. That way, a participant's choice reflects a preference between the artists and not just a reaction to a more striking image.

> ✏️ *Optional: add the criteria you used to pick and match the paintings.*

### Copyright

Paul Klee died in 1940 and Wassily Kandinsky in 1944, so their works are in the **public domain** in countries where copyright lasts 70 years or less after the author's death (including Chile and the European Union). In the United States the rule depends on the publication date: works published before 1931 are in the public domain, but later works, such as *Composition X* (1939), may still be protected there. The images are photographic reproductions of the paintings. If you're going to republish them, check the rules in your country.

---

## Requirements

- Python 3.11 (tested). oTree 5.10.4 failed to install on Python 3.13; if you have a newer Python, create the environment with 3.11.
- oTree 5.10.4 (installed from `requirements.txt`)

---

## Installation and local use

```bash
# 1. Clone the repository
git clone https://github.com/francisco-vr/minimal-group-klee-kandinsky.git
cd minimal-group-klee-kandinsky

# 2. Create a virtual environment and install dependencies
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Start the development server
otree devserver
```

Open <http://localhost:8000> and pick a session under **Demo**. Two are included:

- `minimal_group`: interface in Spanish
- `minimal_group_en`: interface in English

To run the automated tests with simulated participants:

```bash
otree test minimal_group 6
```

---

## Configuration

Each session can be configured in `settings.py`, inside `SESSION_CONFIGS`:

| Option | Values | Default | What it does |
|---|---|---|---|
| `language` | `'es'`, `'en'` | `'es'` | Interface language |
| `assignment` | `'balanced'`, `'majority'` | `'balanced'` | Assignment rule (see below) |
| `randomize_order` | `True`, `False` | `False` | Shuffles the order of the 5 pairs for each participant |
| `randomize_sides` | `True`, `False` | `False` | Shuffles which painting appears as A and which as B |

The interface texts are in the `TEXTS` dictionary in `minimal_group/__init__.py`. To add a language, copy one of the blocks and translate it.

### Assignment rule

- **`balanced`** (default): participants are ranked by how many Kandinsky paintings they chose. The top half goes to Team Kandinsky and the rest to Team Klee. **Teams are always the same size** (with an odd number of participants, the extra person goes to a random team). Ties are broken at random. With this rule, a participant may end up on the team of the artist they chose less often; the result screen tells them which artist they "prefer" based on the team they were assigned to.
- **`majority`**: each participant joins the team of the artist they chose most often (at least 3 out of 5). This reflects each person's preference exactly, but **teams can have different sizes**.

---

## Using it as the first stage of another experiment

When this app finishes, each participant has the variable `participant.team` set to `'klee'` or `'kandinsky'`. To use it in your own experiment:

1. Copy the `minimal_group/` folder and the `_static/paintings/` and `_static/minimal_group.css` files into your oTree project.
2. In your `settings.py`, add `'team'` to `PARTICIPANT_FIELDS` and put `minimal_group` first in `app_sequence`:

   ```python
   PARTICIPANT_FIELDS = ['team']

   SESSION_CONFIGS = [
       dict(
           name='my_experiment',
           app_sequence=['minimal_group', 'my_game'],
           num_demo_participants=6,
           language='es',
           assignment='balanced',
       ),
   ]
   ```

3. In your app, read each participant's team:

   ```python
   if player.participant.team == 'kandinsky':
       ...
   ```

---

## Data

For each participant, the data export includes:

| Variable | Description |
|---|---|
| `pair1` … `pair5` | Artist chosen in each pair (`kandinsky` / `klee`), numbered by the original pair order |
| `pair_order` | Order in which the pairs were shown, e.g. `[1, 2, 3, 4, 5]` |
| `kandinsky_left` | For each pair, `true` if the Kandinsky painting was shown as option A |
| `count_kandinsky`, `count_klee` | Number of times each artist was chosen |
| `team` | Assigned team (`kandinsky` / `klee`) |

---

## Origin

This task was developed as the first stage of the experiment [Sequential Repeated Leader Joy-of-Destruction Game](https://github.com/francisco-vr/Secuential_Repeated_Leader_JoD_Game). It is published here as a standalone module so it can be used without the rest of that experiment.

---

## License

The code is distributed under the **GNU General Public License v3.0**. You may use, study, modify and redistribute it, provided that derivative works are distributed under the same license. The full text is in [`LICENSE`](LICENSE). For the images, see [Copyright](#copyright).

---

## Suggested citation

If you use this task or these paintings in your research, please cite this repository:

**APA**

> Villarroel-Riquelme, F. (2026). *Minimal Group Paradigm: Klee vs. Kandinsky (oTree)* [Computer software]. GitHub. https://github.com/francisco-vr/minimal-group-klee-kandinsky

**BibTeX**

```bibtex
@software{villarroel_riquelme_minimal_group_klee_kandinsky,
  author    = {Villarroel-Riquelme, Francisco},
  title     = {Minimal Group Paradigm: Klee vs. Kandinsky (oTree)},
  year      = {2026},
  publisher = {GitHub},
  url       = {https://github.com/francisco-vr/minimal-group-klee-kandinsky},
  license   = {GPL-3.0}
}
```

GitHub also generates a citation from the [`CITATION.cff`](CITATION.cff) file (the **"Cite this repository"** button). Please also cite the original paradigm and oTree (see [References](#references)).

---

## References

- Chen, D. L., Schonger, M., & Wickens, C. (2016). oTree—An open-source platform for laboratory, online, and field experiments. *Journal of Behavioral and Experimental Finance, 9*, 88–97. https://doi.org/10.1016/j.jbef.2015.12.001
- Tajfel, H., Billig, M. G., Bundy, R. P., & Flament, C. (1971). Social categorization and intergroup behaviour. *European Journal of Social Psychology, 1*(2), 149–178. https://doi.org/10.1002/ejsp.2420010202

---

## Contact

For questions or suggestions, please open an [issue](https://github.com/francisco-vr/minimal-group-klee-kandinsky/issues) in this repository.
