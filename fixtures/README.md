# Labelled fixture set (T6)

**These files are vulnerable on purpose. Never deploy them or add them to the app.** All keys are fake.

There are 32 cases: 8 CWE types, each with 2 vulnerable cases and 2 safe look-alikes. Each case has its own folder, and `safe-1` is the secure version of `vuln-1`. No fixture is connected to `app.py`.

## Answer key

[answer-key.csv](answer-key.csv) holds the correct answer for every case.

| Column | Meaning |
|---|---|
| `label` | `vulnerable` or `safe` |
| `severity` | Severity used by the gate; `none` for safe cases |
| `gitleaks` to `zizmor` | `flag`: this scanner should report the case. `clean`: it should report nothing |
| `gate` | Expected decision if a change adds only this case: `fail` for Critical or High, `warn` for Medium, `pass` for safe |

How results are counted:

- A case counts as caught only if the report is about **that case's weakness**. A report about something else in the same folder does not count.
- A `flag` case that is not reported is a **false negative**.
- Any report inside a `safe` folder is a **false positive**.
- A scanner that reports a vulnerable case marked `clean` for it has found a real problem, so this is not a false positive.

The key states what each scanner **should** find, based on the threat model. It is not a copy of what the scanners do find, so do not change it to match their output.
