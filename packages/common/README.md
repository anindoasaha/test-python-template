# myproj-common

Shared utilities for the workspace. Import via the `myproj.common` namespace.

- `configure_logging(level)` / `get_logger(name)` — consistent logging setup.
- `BaseAppSettings` — pydantic-settings base class; subclass it per service.

```python
from myproj.common import BaseAppSettings, configure_logging, get_logger
```
