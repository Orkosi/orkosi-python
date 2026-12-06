# Generated from the Orkosi public API by scripts/public-sdk in the Orkosi platform repository. Do not edit.
"""The areas of the Orkosi API, one class per area."""

from .._base import Requester
from .account import AccountResource
from .ads import AdsResource
from .agents import AgentsResource
from .billing import BillingResource
from .bookings import BookingsResource
from .companies import CompaniesResource
from .mcp import McpResource
from .meta import MetaResource
from .products import ProductsResource
from .protocols import ProtocolsResource
from .radar import RadarResource
from .runs import RunsResource
from .social import SocialResource
from .tasks import TasksResource
from .templates import TemplatesResource
from .tools import ToolsResource
from .workspace import WorkspaceResource

__all__ = [
    "AccountResource",
    "AdsResource",
    "AgentsResource",
    "BillingResource",
    "BookingsResource",
    "CompaniesResource",
    "McpResource",
    "MetaResource",
    "ProductsResource",
    "ProtocolsResource",
    "RadarResource",
    "Resources",
    "RunsResource",
    "SocialResource",
    "TasksResource",
    "TemplatesResource",
    "ToolsResource",
    "WorkspaceResource",
]


class Resources:
    """One attribute per area of the API. The client is one of these."""

    account: AccountResource
    products: ProductsResource
    tasks: TasksResource
    agents: AgentsResource
    templates: TemplatesResource
    companies: CompaniesResource
    protocols: ProtocolsResource
    runs: RunsResource
    billing: BillingResource
    workspace: WorkspaceResource
    tools: ToolsResource
    social: SocialResource
    ads: AdsResource
    radar: RadarResource
    bookings: BookingsResource
    mcp: McpResource
    meta: MetaResource

    def _bind_resources(self, client: Requester) -> None:
        """Create every area; each one calls the API through the client."""
        self.account = AccountResource(client)
        self.products = ProductsResource(client)
        self.tasks = TasksResource(client)
        self.agents = AgentsResource(client)
        self.templates = TemplatesResource(client)
        self.companies = CompaniesResource(client)
        self.protocols = ProtocolsResource(client)
        self.runs = RunsResource(client)
        self.billing = BillingResource(client)
        self.workspace = WorkspaceResource(client)
        self.tools = ToolsResource(client)
        self.social = SocialResource(client)
        self.ads = AdsResource(client)
        self.radar = RadarResource(client)
        self.bookings = BookingsResource(client)
        self.mcp = McpResource(client)
        self.meta = MetaResource(client)
