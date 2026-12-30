# Laboratory code, filled in

One folder per laboratory session. Each folder holds the **solved** version of the template that students receive in the laboratory repository, [BAM-Applied-Math-Lab](https://github.com/daniprec/BAM-Applied-Math-Lab) (folder `sessionNN`).

| Here | Students get |
|---|---|
| `labN/sessionNN/lab03.py`, all functions written | the same file with `raise NotImplementedError` in place of the code |
| `checks.py`, `app.py`, `viz.py` | identical copies |

The continuous integration workflow runs `checks.py` and starts the dashboard for every folder here, so a broken lab fails the build before it reaches students.

To try it locally, from this folder's session directory:

```
python checks.py
streamlit run app.py
```

**Keep the two in step.** When you change `checks.py`, `app.py` or `viz.py`, copy them to the laboratory repository. When you change a function signature in `lab03.py`, change the template there too.

This folder is public together with the rest of the repository. If you do not want solutions to be public, keep this repository private or move `labs/` to a private one.
