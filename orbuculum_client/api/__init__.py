# flake8: noqa

if __import__("typing").TYPE_CHECKING:
    # import apis into api package
    from orbuculum_client.api.account_api import AccountApi
    from orbuculum_client.api.activity_journal_api import ActivityJournalApi
    from orbuculum_client.api.app_context_api import AppContextApi
    from orbuculum_client.api.authentication_api import AuthenticationApi
    from orbuculum_client.api.change_set_api import ChangeSetApi
    from orbuculum_client.api.client_connection_api import ClientConnectionApi
    from orbuculum_client.api.connection_api import ConnectionApi
    from orbuculum_client.api.currency_api import CurrencyApi
    from orbuculum_client.api.custom_api import CustomApi
    from orbuculum_client.api.entity_api import EntityApi
    from orbuculum_client.api.import_api import ImportApi
    from orbuculum_client.api.limitation_api import LimitationApi
    from orbuculum_client.api.matching_api import MatchingApi
    from orbuculum_client.api.membership_api import MembershipApi
    from orbuculum_client.api.o_auth_client_api import OAuthClientApi
    from orbuculum_client.api.open_question_api import OpenQuestionApi
    from orbuculum_client.api.permissions_api import PermissionsApi
    from orbuculum_client.api.project_api import ProjectApi
    from orbuculum_client.api.rate_api import RateApi
    from orbuculum_client.api.reports_api import ReportsApi
    from orbuculum_client.api.rule_api import RuleApi
    from orbuculum_client.api.scheduled_transaction_api import ScheduledTransactionApi
    from orbuculum_client.api.selection_api import SelectionApi
    from orbuculum_client.api.system_api import SystemApi
    from orbuculum_client.api.tag_api import TagApi
    from orbuculum_client.api.test_api import TestApi
    from orbuculum_client.api.transaction_api import TransactionApi
    from orbuculum_client.api.transaction_draft_api import TransactionDraftApi
    from orbuculum_client.api.user_api import UserApi
    from orbuculum_client.api.workspace_api import WorkspaceApi
    
else:
    from lazy_imports import LazyModule, as_package, load

    load(
        LazyModule(
            *as_package(__file__),
            """# import apis into api package
from orbuculum_client.api.account_api import AccountApi
from orbuculum_client.api.activity_journal_api import ActivityJournalApi
from orbuculum_client.api.app_context_api import AppContextApi
from orbuculum_client.api.authentication_api import AuthenticationApi
from orbuculum_client.api.change_set_api import ChangeSetApi
from orbuculum_client.api.client_connection_api import ClientConnectionApi
from orbuculum_client.api.connection_api import ConnectionApi
from orbuculum_client.api.currency_api import CurrencyApi
from orbuculum_client.api.custom_api import CustomApi
from orbuculum_client.api.entity_api import EntityApi
from orbuculum_client.api.import_api import ImportApi
from orbuculum_client.api.limitation_api import LimitationApi
from orbuculum_client.api.matching_api import MatchingApi
from orbuculum_client.api.membership_api import MembershipApi
from orbuculum_client.api.o_auth_client_api import OAuthClientApi
from orbuculum_client.api.open_question_api import OpenQuestionApi
from orbuculum_client.api.permissions_api import PermissionsApi
from orbuculum_client.api.project_api import ProjectApi
from orbuculum_client.api.rate_api import RateApi
from orbuculum_client.api.reports_api import ReportsApi
from orbuculum_client.api.rule_api import RuleApi
from orbuculum_client.api.scheduled_transaction_api import ScheduledTransactionApi
from orbuculum_client.api.selection_api import SelectionApi
from orbuculum_client.api.system_api import SystemApi
from orbuculum_client.api.tag_api import TagApi
from orbuculum_client.api.test_api import TestApi
from orbuculum_client.api.transaction_api import TransactionApi
from orbuculum_client.api.transaction_draft_api import TransactionDraftApi
from orbuculum_client.api.user_api import UserApi
from orbuculum_client.api.workspace_api import WorkspaceApi

""",
            name=__name__,
            doc=__doc__,
        )
    )
