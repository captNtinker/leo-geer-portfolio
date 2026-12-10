# Leo Geer

**Operations coordination · Workflow automation · Local-first software**

I work in storm coordination at Georgia Power and founded [LensAI Innovations](https://lensai-innovations.com/) in coastal Georgia. I build tools for the part of operations that gets messy fast: collecting the right information, handing work to the right person, and showing what actually got done.

## Selected work

| Project | What I built | What you can see |
| --- | --- | --- |
| **LensAI Innovations website** | A self-hosted company website with a separate intake path. The public website and private operations workspace are kept separate. | [Visit the live website](https://lensai-innovations.com/) |
| **Client discovery and case intake** | An owner-only questionnaire that captures a business workflow and sends it to a case queue. A retry after an interrupted connection returns the original ticket rather than opening a second case. | [Read the case study](case-studies/discovery-intake.md) · [Run the standalone example](demo/intake.py) |
| **Workflow checks and recovery** | A nightly check for department handoffs, a separate service watchdog, and bounded recovery for known service failures. The checks distinguish a running service from completed work. | [See how I verify delivery](case-studies/discovery-intake.md#what-i-verified) |

I use Python, SQLite, PowerShell, and web technologies to turn operational handoffs into repeatable workflows. I keep approvals in the workflow where they matter, and I test failure cases before calling something ready.

**For reviewers:** The example in this repo uses fictional data. The intake workflow was tested in an isolated database and the live form was checked at phone and desktop widths. This portfolio does not include customer records, private systems, or company credentials.

```sh
python -m unittest discover -s demo -v
python demo/intake.py
```
