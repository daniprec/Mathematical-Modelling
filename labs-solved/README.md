# Laboratories, filled in

This folder is a complete copy of what students receive in the laboratory repository, [BAM-Applied-Math-Lab](https://github.com/daniprec/BAM-Applied-Math-Lab), with **one difference**: the lab files in `labs/` are solved. Use it to test everything.

```
labs-solved/
  app.py            the dashboard (provided, identical in the student repository)
  dashboard/        pages, plots, reference answers (provided)
  tests/            pytest tests (provided)
  labs/labNN.py     MASTER of each lab: runs as the solved lab AND carries the student template
  update.py, pytest.ini, .streamlit/   provided
```

## Try it

```
cd labs-solved
pip install -r ../requirements.txt
streamlit run app.py        # every step shows as passed
pytest                      # all tests pass
```

## One source for solution and template

Each `labs/labNN.py` marks what students must write:

```python
    # @@solution
    return r * x * (1 - x / k) - x**2 / (1 + x**2)
    # @@template
    #| # TODO: return the derivative
    #| raise NotImplementedError("Step 1: write spruce_budworm")
    # @@end
```

The solved lab keeps the `@@solution` lines. The student template keeps the `#|` lines, uncommented. So the two cannot drift apart.

## Publish to the students

```
python scripts/export_student_kit.py ../BAM-Applied-Math-Lab
```

This copies the provided files and writes the templates into the laboratory repository. It does not touch that repository's README, SETUP, requirements, check_setup or workflows. Then commit and push there, and tag a release.

Continuous integration (`.github/workflows/publish.yml`, job `labs`) runs the tests of this folder, builds the template with the export script and checks that the template's tests are all skipped and its dashboard starts.

## Add a laboratory

1. `labs/labNN.py`: write the master with the markers above.
2. `tests/test_labNN.py`: tests marked `@pytest.mark.step(n)`, one number per step.
3. `dashboard/sessionNN.py`: a page with `render()`. Use `panel(...)` so that unwritten steps show "Complete step N to ...".
4. Register it in `dashboard/steps.py` and in the `pages` of `app.py`.
5. Export, commit, tag. Students run `uv run python update.py`.

This folder is public together with the rest of the repository. If you do not want the solutions to be public, keep the repository private or move `labs-solved/` to a private one.
