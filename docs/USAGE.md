# Using a referendum snapshot

Run any example from the repository root with `data/ee.json`. Each prints `369657`, the number of yes votes on the 2003 question.

### PHP 7.3+

```php
<?php
$data = json_decode(file_get_contents('data/ee.json'), true, 512, JSON_THROW_ON_ERROR);
echo $data['referendums']['ee:referendum:2003-09-14']['questions']['main']['yes_votes'], PHP_EOL;
```

### JavaScript (Node.js, CommonJS)

```js
const data = require('./data/ee.json');
console.log(data.referendums['ee:referendum:2003-09-14'].questions.main.yes_votes);
```

### Python 3

```python
import json
from pathlib import Path

data = json.loads(Path('data/ee.json').read_text(encoding='utf-8'))
print(data['referendums']['ee:referendum:2003-09-14']['questions']['main']['yes_votes'])
```

## Pin a release at build time

**No tagged release yet.** The planned first release is `v0.1.0`. The digest below is for the current snapshot. Before using the Linux build example, review the actual release, matching `referendums.schema.json` and `SHA256SUMS`, then pin the version and verified digest in the application.

```sh
set -eu
version=v0.1.0
sha256=065d88a67c2143119f0108a32a95d57d4a07905c88b71b505905f1f0fabfb8d7
url="https://github.com/poliitika/referendums/releases/download/$version/ee.json"
mkdir -p data
tmp=$(mktemp data/ee.json.XXXXXX)
trap 'rm -f "$tmp"' EXIT
curl -fsSL --max-time 60 "$url" -o "$tmp"
printf '%s  %s\n' "$sha256" "$tmp" | sha256sum -c -
chmod 644 "$tmp"
mv "$tmp" data/ee.json
```

Check the terms of the pinned version before redistribution. Ship the verified file and its required license and attribution notices with the application for offline use. Avoid `main` and `latest`. Follow the [repository-wide version policy](https://github.com/poliitika/.github/blob/main/docs/RELEASES.md). Release notes identify affected countries. Review changes and flags before upgrading both pins; restore both to roll back.
