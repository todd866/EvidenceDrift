# Who decides when the relationship ends?

> **Working note · open for review.** AI-assisted analysis. [Check the sources or suggest a correction](https://github.com/todd866/LeanScience/issues/new?title=Review%20fields%2Facute-response%2FPEER_CHOICE.md). Please use public evidence only.

The [ENRICH programme report](https://njl-admin.nihr.ac.uk/document/download/2044421) describes 39 trial participants interviewed at the end of the intervention. On printed page 31, themes 7.1 and 7.2 distinguish control over conversation from control over termination. People valued being free to stay quiet. Some accounts describe sadness or dependence as scheduled support ended, even with advance warning. Theme 8.3 adds an institutional condition. Some people attributed confidentiality to the worker being outside the clinical team. Moving the same worker into the team could change what someone is willing to disclose. That prediction remains untested here.

The report preserves both perspectives. Its theme summaries do not link them by individual. We cannot say that the same people gained and then lost control, how often that occurred, or whether sadness meant net harm. Silence about a theme in an interview cannot be coded as its absence.

## What more could we recover?

Suppose n people each answered both questions explicitly. If a valued control during sessions and b felt they lacked control over ending, the number reporting both lies anywhere from max(0,a+b−n) to min(a,b). [Lean](PeerChoice.lean) constructs every possible table in this interval. For example, in a fictional group of 40 with margins 25 and 15, all 15 or none could have experienced both. These are illustrative counts. The published themes supply neither margin.

Even holding the schedule fixed, one binary choice per meeting and another at termination allow 2^(n+1) histories for n meetings if all combinations are possible. Lean checks that no function of meeting count always recovers control at termination in this model. This is a statement about information loss under stated assumptions. It gives no estimate of how frequent the histories are or how accurately counts predict experience in practice.

The [trial](https://pmc.ncbi.nlm.nih.gov/articles/PMC8776565/) estimates the effect of offering a specified programme on readmission. A service deciding who may extend support needs a different comparison. Collect linked accounts before the planned end and after it, including wanted versus actual continuation, who decided, alternative relationships available, and whether someone could get help again. Preserve refusals and missing accounts separately. To estimate the effect of discretion, compare an offer of a participant-controlled extension against a fixed ending prospectively. Comparing people who chose to continue with those who stopped confounds need with choice.

Report SHA-256 85df31b4dfa9b0ff241e7d200e0349f925e80f981e46eb71086e479e6eb3a595.
