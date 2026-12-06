"""The official Python library for the Orkosi API.

Create a client with ``Orkosi()`` (it reads the ORKOSI_API_KEY environment
variable) and call a method of one of its areas, for example
``orkosi.account.me()``. The README shows a first call and API.md lists every
method with its route.
"""

from ._version import API_VERSION, VERSION
from .client import Orkosi
from .errors import OrkosiConnectionError, OrkosiError

__version__ = VERSION

__all__ = [
    "API_VERSION",
    "VERSION",
    "Orkosi",
    "OrkosiConnectionError",
    "OrkosiError",
    "__version__",
]
