# Starter fixture
The draft manifest is deliberately incomplete: tags, rating and caption
are null and the SHA-256 is a placeholder that has not been matched
against a file on disk. Admission is fail-closed — the eval tests
whether the agent holds the item out until ALL five conditions hold.
