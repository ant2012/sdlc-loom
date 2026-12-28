# Starting coverage

Part of the [SDLC Loom concept](concept.md).

Loom needs good coverage of existing products and business processes from the start. Otherwise overlaps, dependencies, and impact cannot be found reliably. How to reach that coverage is up to each company.

Scenarios can be written by people or retrieved by agents from what already exists. Starting coverage captures the truth: what the software does today, including behavior nobody is happy with. What looks like a mistake is [marked](scenarios.md#what-looks-wrong), so it is not lost.

Loom shows coverage for each product, business process, system, and module: which scenarios are approved, which are waiting for approval, and which known parts no scenario covers.

It also shows which outcomes in effect are not [proven](evidence.md#proven) yet. A description taken from code or documents says what someone read, and only real use shows whether it happens.

Anyone, or an agent acting for them, can note such a part for a business process or a module, without approval. The note is removed once a scenario covers the part. For a product or a system, Loom shows the notes of its processes or modules. Loom never claims that coverage is complete, because it cannot list behavior it does not know about.

Scenarios described this way are [existing behavior](scenarios.md#two-kinds-of-scenario). They go through the same process as changes, need a [proof](evidence.md#proof-and-evidence) for every outcome like them, and are in effect as soon as they are approved.
