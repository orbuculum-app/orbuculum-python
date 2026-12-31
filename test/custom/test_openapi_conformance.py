# coding: utf-8

"""
The generated client against the OpenAPI document it was generated from

The fixture is the document GET /swagger/json served, recorded at the point the
updater consumes it (its own `curl -f -s`), with only the server URL and the
example addresses `scripts/prepare_document.py` rewrites substituted. Every other byte, description
text included, is the producer's. The generator copies each description into
the client: a model's class docstring, a field's `description`, an API
method's signature and docstring (its operation's parameters, in the
document's order, and their descriptions), the query a call sends, and the
parameter and response tables of docs/<Tag>Api.md. A client
generated from any other document, or a generator that mangles the text on
the way, fails these rules. The fixture is re-recorded with every regeneration.
"""

import copy
import datetime
import importlib.util
import inspect
import json
import keyword
import os
import re
import tempfile
import typing
import unittest
from types import SimpleNamespace
from unittest import mock
from urllib.parse import parse_qsl, urlsplit

import orbuculum_client
import orbuculum_client.api as apis
import orbuculum_client.models as models
from orbuculum_client import rest
from pydantic import BaseModel, ValidationError


ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FIXTURE = os.path.join(os.path.dirname(__file__), "fixtures", "openapi_document.json")
# The document preparation the generator reads the document through (scripts/update_api.sh).
_spec = importlib.util.spec_from_file_location("prepare_document", os.path.join(ROOT, "scripts", "prepare_document.py"))
prepare = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(prepare)

HEADER = re.compile(r"^    The version of the OpenAPI document: (.*)$", re.MULTILINE)

# The generator writes no description for a property it turns into a model
# of its own (a reference, a composition or an inline object).
COMPOSED = ("$ref", "allOf", "oneOf", "anyOf", "properties")

# The python generator's reserved words: it prefixes a parameter of such a name with `var_`.
RESERVED = frozenset(keyword.kwlist) | {
    "print", "exec", "self", "property", "schema", "base64", "json", "date", "float",
}

# A date the default date format and a day-first one write differently.
DATE = datetime.date(2026, 1, 2)
DATE_FORMAT = "%d.%m.%Y"

# A regeneration appends the operations whose bodies it added or changed and takes out those the
# document no longer declares (one that does neither leaves this tuple as it is): each body the
# document declares must reach the caller, and the server, whole.
# API 0.179.0: `rate_fixed` and `recalculated` (BE-300), the TestApi operations (BE-297),
# and the snake_case twins of camelCase read properties (BE-307). Left out, as in the API
# 0.173.1 regeneration, because the round-trip helpers cannot carry them: createTransaction (its
# 201 and 200 `data` is an `allOf`, which `_example` lacks) and updateTransaction (its
# intermediary answer's `dt` example is space-separated, which `_utc_as_offset` does not map);
# neither request comes back as sent (the `dt` example goes out with `T`, the nullable `dry_run`
# default as `False`).
# API 0.207.0: the e-mail-link sign-in operations and the test seam (BE-429, BE-434, BE-437).
# API 0.209.0: the rule store operations (BE-452).
# API 0.212.0: the rule list (BE-460); the check-only change-set verify, and the change-set and
# ledger-verify bodies that carry `open_question_id` and the I6/I7 `verification` (BE-454). The
# rule bodies that gain `conflict` (BE-456) are listed above.
# API 0.215.0: the account read that carries `reconciled_up_to` (BE-455); the transaction and
# change-set bodies that gain `assertion_note_id` and the I3 `verification` (BE-455) are listed above.
# Left out: previewImport (BE-453, BE-465), whose generated method takes the multipart form fields
# one by one, with no request model for `_arguments` to build its body from.
# API 0.217.0: the refund candidates read (BE-468); the transaction bodies that gain `is_refund` and
# `refund_of_transaction_id` (BE-468) are listed above. Left out: createImport, whose skipped-row
# `reason` gains `refund_pair_not_allowed` (BE-468) and `balance_chain_break` (BE-471), because its
# nullable `allow_duplicate` goes out as its default `False` where the "null" case sends null;
# createTransactionBatch, whose `rows` are `CreateTransactionRequest`, whose `dt` example goes out
# with `T`; and getWorkspaceContext, whose `write_floor` gains `refund` (BE-468): as since API
# 0.166.1, test_workspace_context_parsing reads its body from recorded answers.
# API 0.217.1 to 0.222.0: none new. The refund candidates read gains `cost_account_id`, `limit`, `total_count` and
# `raw_score` (BE-478); the TestApi operations named above left the public document (BE-483); mutateTransactions gains
# `possible_duplicates` (BE-492). Left out: createTransaction, createTransactionBatch and createImport, which gain it
# too, for the reasons above; and updateScheduledTransaction, which gains the interval and end fields (BE-490): its
# `dt` example is a date where the property is a `date-time`, so it goes out with a time.
# API 0.223.2: the Etherscan key operations (BE-494). Left out, their changes being description-only: previewImport
# (BE-494), createTransactionBatch (BE-495, BE-496), createTransaction and createImport (BE-495).
# API 0.224.1: none new. Left out: createImport, whose answer alone gains `rounded_count` (BE-493); previewImport and
# updateImportTable, whose changes are description-only (BE-493). BE-497 changes the document's version only.
# API 0.225.0: none new. mutateTransactions, listed above, gains `warnings` (BE-499), and getAccount, listed above,
# changes only the `reconciled_up_to` description (BE-500). Left out: createTransaction and createTransactionBatch,
# which gain `warnings` too (BE-499), for the reasons above.
# API 0.226.0: none new. Left out: previewImport, whose JSON body's `import_type` enum gains `csv` and `excel` (BE-502),
# for the API 0.215.0 reason: its generated method takes the multipart form fields one by one, with no request model
# for `_arguments`; its other changes are description-only.
# API 0.227.0: updateAccount, whose body gains `import_dust_threshold` (BE-506); getAccount, listed above, gains it in
# its answer's `Account` (BE-506). Left out: previewImport and updateImportTable, whose changes are description-only
# (BE-506).
# API 0.229.0: none new. Left out: previewImport (BE-507) and updateImportTable (BE-514), whose changes are
# description-only.
# API 0.230.0: updateImportTable, whose answer's `transactions` items become `ImportStagedRow` (BE-511).
# API 0.231.0: none new. updateImportTable, listed above, gains `twin_of` in its `ImportStagedRow` (BE-516). Left out:
# previewImport, whose change is description-only (BE-516).
# API 0.232.0: none new. Left out: createImport, whose answer gains the required, nullable `reconciliation_adjustment`
# and the optional `warnings` (BE-518), for the API 0.217.0 reason. BE-517 changes the document's version only.
# API 0.232.1: none new. updateImportTable, listed above, changes only descriptions of its `ImportStagedRow`. Left out:
# previewImport, whose change is description-only (both BE-516, hand-shipped follow-up).
# API 0.233.0: none new. Left out: createImport, whose body gains the optional, nullable `assert_closing_balance` and
# whose answer gains the optional, nullable `closing_balance_comparison` (BE-519), for the API 0.217.0 reason; and
# previewImport, whose change is description-only (BE-519).
# API 0.234.0: none new. Left out: previewImport, whose change is description-only (BE-522).
# API 0.235.0: none new. Left out: exportTransactionsPdf, new (BE-524), which has no JSON request body and whose 2xx
# answer is application/pdf, not a JSON body to round-trip; and exportAccountTransactionsPdf, whose change is
# description-only (BE-524).
# API 0.236.0: none new. updateImportTable, listed above, gains `possible_duplicate_of` in its `ImportStagedRow` (BE-523).
# Left out: previewImport, whose change is description-only (BE-523).
# API 0.237.0: none new. Left out: createOpenQuestion, closeOpenQuestion and setTransactionNeedsReview, which gain the
# optional `X-Orbuculum-Change-Set` header and 409/422 answers, their bodies unchanged (BE-526).
# API 0.238.0: the bot conversation operations (BE-525).
# API 0.239.0: none new. getAccount, listed above, gains the read-only `is_system` in its answer's `Account` (BE-527).
# API 0.240.0: the rule repeat and offer-count reads (BE-528). Left out: ruleOfferOutcome, new (BE-528): its body's
# `value` is a oneOf of integer and boolean, a wrapper model that `_arguments` cannot build from a bare value in the
# `required` case. Its answer's `RuleOffer` carries the same `value` as `RuleRepeat`. BE-529 changes no part of the document.
# API 0.240.1: none new. ruleRepeats, listed above: its `RuleRepeat` loses the field `done`, and its `value` is a nullable
# integer, no longer a oneOf wrapper; `RuleOffer` and the ruleOfferOutcome body keep the oneOf (BE-528).
# API 0.241.0: none new. activityJournalList, listed above, changes only the `type_author` and `channel` descriptions of
# its answers (BE-530).
# API 0.242.0: getAppContext, whose answer's `user` gains `locale` and `available_locales`; getUserProfile and setLocale,
# whose answers gain `available_locales`; updateUsername, whose answer gains `locale` and `available_locales`, all of
# the new model `UserLocaleOption` (BE-531). setLocale's other changes are description-only.
# API 0.243.0: register, whose body gains `locale`. registerByEmailLink and emailLinkRequest, listed above, gain `locale`
# too, and registerByEmailLink's body, no longer equal to register's, gets its own `RegisterByEmailLinkRequest`;
# emailLinkRequest's description changes (BE-531, hand-shipped follow-up).
# API 0.244.0: none new. emailLinkRequest and registerByEmailLink, listed above, change only the `locale` description
# of their bodies (BE-534).
# API 0.246.0 and 0.247.0: none new. Left out, their document changes being descriptions only (hand-shipped, no
# backend card): getBalancesReport, its `date_to` parameter (0.246.0), and getCashflowReport, its answer's `periods`
# (0.247.0). The document never declared 0.245.0.
# API 0.248.0: none new. getAppContext, listed above, gains the optional `has_full_access` in its answer's `data`
# (BE-535).
# API 0.249.0: getScheduledTransactionOccurrences, new and listed (BE-536). getTransaction, listTransactions,
# deleteTransaction and mutateTransactions, listed above, gain the optional, nullable `scheduled_transaction_id` in
# their answers' `TransactionCanonicalRow` (BE-536). createTransaction and updateTransaction gain it too, also in
# `EnrichedTransactionItem`, and stay left out for the reasons above.
# API 0.250.0: getAccountFlowsReport, new (BE-537), left out: its required `date_from` and `date_to` are
# `format: date` with no example, which `_example` builds as text.
# API 0.251.0: confirmAccountBalances, new and listed (BE-539). getAccount, listed above, gains the optional, nullable
# `balance_confirmed_at`, `balance_confirmed_amount` and `balance_confirmed_by` in its answer's `Account` (BE-539).
# searchAccounts gains the same three on its answer's items and is listed (BE-539). getMenuConfig changes only the
# description of its answer's `data` (BE-539).
# API 0.251.1: none new. Left out: getScheduledTransactionEditedOccurrences, whose description only changes (BE-540).
# API 0.252.0: createAccount, whose body gains the optional `kind` (BE-538), is listed. Listed above: getAccount gains
# the optional, nullable `kind` in its answer's `Account`, updateAccount in its body, searchAccounts on its answer's
# items, and getAccountContext gains it required and nullable on its answer's `data.account` (BE-538). Left out:
# getWorkspaceContext and getBalancesReport, whose answers gain the required, nullable `kind` (BE-538):
# test_workspace_context_parsing and test_report_parsing read their bodies from recorded answers. getMenuConfig
# changes only the description of its answer's `data` again (BE-538).
# API 0.252.1: none new. Left out: updateScheduledTransaction, deleteScheduledTransaction and
# getScheduledTransactionEditedOccurrences, whose server-side behaviour only changes (BE-542).
# API 0.252.2: none new. Left out: deleteScheduledTransaction, whose server-side behaviour only changes (BE-543).
# API 0.253.0: none new. getAppContext, listed above, gains the optional `has_report_access` in its answer's `data`,
# and its `can_read_reports` gains a description (BE-544).
CHANGED_OPERATIONS = (
    "activityJournalList",
    "deleteTransaction",
    "getAccountContext",
    "getLimitationModalContext",
    "getTransaction",
    "listTransactions",
    "mutateTransactions",
    "emailLinkRequest",
    "emailLinkVerify",
    "registerByEmailLink",
    "rememberRule",
    "updateRule",
    "confirmRule",
    "retireRule",
    "getRule",
    "selectRules",
    "listRules",
    "verifyChangeSet",
    "openChangeSet",
    "commitChangeSet",
    "undoChangeSet",
    "getChangeSet",
    "verifyTransactionLedger",
    "getAccount",
    "getRefundCandidates",
    "getEtherscanKeyStatus",
    "setEtherscanKey",
    "deleteEtherscanKey",
    "updateAccount",
    "updateImportTable",
    "appendBotTurn",
    "getBotConversation",
    "deleteBotConversation",
    "getBotUsage",
    "ruleRepeats",
    "ruleOfferCounts",
    "getAppContext",
    "getUserProfile",
    "setLocale",
    "updateUsername",
    "register",
    "getScheduledTransactionOccurrences",
    "confirmAccountBalances",
    "searchAccounts",
    "createAccount",
)

# The generator HTML-escapes descriptions in the Markdown docs.
MD_ESCAPE = {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;", "`": "&#x60;", "=": "&#x3D;"}


def _one_line(text):
    """Return text as the generator writes it into Python source: newlines as spaces."""
    return text.replace("\n", " ")


def _md_escaped(text):
    return "".join(MD_ESCAPE.get(char, char) for char in text)


def _snake(name):
    return re.sub(r"(?<!^)(?=[A-Z])", "_", name).lower()


def _parameter(name):
    """Return a request parameter's name as the generator writes it: `X-Timezone` as `x_timezone`, `ids[]` as `ids`, `date` as `var_date`."""
    name = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
    return "var_" + name if name in RESERVED else name


def _base_type(annotation):
    """Return a parameter's annotation without the generator's `Annotated[..., Field(...)]` wrapper."""
    if typing.get_origin(annotation) is typing.Annotated:
        return typing.get_args(annotation)[0]
    return annotation


def _section(markdown, method):
    """Return the part of docs/<Tag>Api.md under `# **<method>**`, up to the next method heading."""
    # String search, not a lazy DOTALL regex whose lookahead is tried at every character of the file.
    heading = "# **%s**" % method
    end = 0
    while True:
        at = markdown.find(heading, end)
        if at < 0:
            return None
        end = at + len(heading)
        if (at == 0 or markdown[at - 1] == "\n") and (end == len(markdown) or markdown[end] == "\n"):
            break
    following = markdown.find("\n# **", end)
    return markdown[end:following + 1 if following >= 0 else len(markdown)]


def _resolved(document, schema):
    """Return the component a local `$ref` names (`#/components/<section>/<name>`), or the object itself."""
    if "$ref" in schema:
        _, section, name = schema["$ref"].rsplit("/", 2)
        return document["components"][section][name]
    return schema


def _request_model(operation_id):
    """Return the model an inline request body is generated as: <OperationId>Request."""
    return operation_id[0].upper() + operation_id[1:] + "Request"


def _example(document, schema, branch, case):
    """Return a body built from the schema's examples, its oneOf as member `branch`.

    A leaf that declares no example takes its first enum value, else a value of
    its format or type: the round trips assert that a body survives, not what
    its values say. `case` varies what the examples alone leave unsaid: `negated`
    flips every boolean, `null` sends every nullable property as null, and
    `required` sends only the required properties (the shape of a server that
    does not know the optional ones yet) and those with a default, which the
    generated model always fills in.
    """
    schema = _resolved(document, schema)
    if "oneOf" in schema:
        return _example(document, schema["oneOf"][branch], branch, case)
    if "properties" in schema:
        return {
            name: _example(document, prop, branch, case)
            for name, prop in schema["properties"].items()
            if case != "required" or name in schema.get("required", ()) or "default" in prop
        }
    if isinstance(schema.get("additionalProperties"), dict) and "example" not in schema:
        # A map that declares no example of its own takes one entry from its value's schema.
        return {"1": _example(document, schema["additionalProperties"], branch, case)}
    if schema.get("type") == "array":
        # An array may declare its example whole, with none on its items.
        if "example" in schema:
            return schema["example"]
        return [_example(document, schema["items"], branch, case)]
    if case == "null" and schema.get("nullable"):
        return None
    if "example" in schema:
        value = schema["example"]
    elif "enum" in schema:
        value = schema["enum"][0]
    elif schema.get("format") == "date-time":
        value = "2026-01-02T03:04:05Z"
    else:
        value = {"integer": 1, "number": 1.5, "boolean": True, "object": {}}.get(schema.get("type"), "text")
    return not value if case == "negated" and isinstance(value, bool) else value


def _model_of(annotation):
    """Return the generated model a field's annotation holds, through its Optional and List."""
    if isinstance(annotation, type) and issubclass(annotation, BaseModel):
        return annotation
    for argument in typing.get_args(annotation):
        model = _model_of(argument)
        if model is not None:
            return model
    return None


def _enums(model, schema):
    """Yield (model, field, values) for each enum property of `schema` and of the inline objects under it.

    A property of an enum's items takes each value as a one-item list, and a
    property the model lacks is yielded with values None. A `$ref` is not
    followed (its component is visited on its own), nor a composition.
    """
    fields = {field.alias or key: (key, field) for key, field in model.model_fields.items()}
    for prop, prop_schema in schema.get("properties", {}).items():
        if prop not in fields:
            yield model, prop, None
            continue
        key, field = fields[prop]
        inner = prop_schema.get("items", {}) if prop_schema.get("type") == "array" else prop_schema
        if "enum" in prop_schema:
            yield model, key, prop_schema["enum"]
        elif inner is not prop_schema and "enum" in inner:
            yield model, key, [[value] for value in inner["enum"]]
        if "properties" in inner:
            yield from _enums(_model_of(field.annotation), inner)


def _without_nulls(value):
    if isinstance(value, dict):
        return {key: _without_nulls(item) for key, item in value.items() if item is not None}
    if isinstance(value, list):
        return [_without_nulls(item) for item in value]
    return value


def _without_twins(value):
    """Return `value` without each key whose snake_case twin is also a key of its object (BE-307)."""
    if isinstance(value, dict):
        return {key: _without_twins(item) for key, item in value.items() if prepare.snake_case(key) == key or prepare.snake_case(key) not in value}
    if isinstance(value, list):
        return [_without_twins(item) for item in value]
    return value


def _utc_as_offset(value):
    """Return `value` with each UTC date-time written `+00:00`, the form the client serialises the same instant in."""
    if isinstance(value, dict):
        return {key: _utc_as_offset(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_utc_as_offset(item) for item in value]
    if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", value):
        return value[:-1] + "+00:00"
    return value


def _recorded_list(name):
    """Return the text and the body of a GET /api/transaction/list answer recorded from the monolith.

    Each row also carries `assertionNoteId` and its twin `assertion_note_id` as null, in the place the
    API 0.215.0 producer writes them on a row that is no reconciliation adjustment (BE-455), and
    `is_refund` as false and `refund_of_transaction_id` as null after `needs_review`, as the API 0.216.0
    producer writes them, snake_case only, on a row that is no refund (BE-468), and `scheduled_transaction_id` as
    null after `refund_of_transaction_id`, as the API 0.249.0 producer writes it, snake_case only, on a row that
    no scheduled transaction wrote (BE-536).
    """
    path = os.path.join(os.path.dirname(FIXTURE), "transaction_list_200_%s.json" % name)
    with open(path, encoding="utf-8") as fixture_file:
        text = fixture_file.read()
    return text, json.loads(text)


def _recorded_auth(name):
    """Return the text and the body of an auth answer recorded from the monolith, its values substituted."""
    path = os.path.join(os.path.dirname(FIXTURE), "auth_%s.json" % name)
    with open(path, encoding="utf-8") as fixture_file:
        text = fixture_file.read()
    return text, json.loads(text)


def _parsed_list(text):
    return orbuculum_client.ApiClient().deserialize(text, "AccountTransactionsResponse", "application/json")


class TestOpenApiConformance(unittest.TestCase):
    """The generated client carries the recorded document's version and descriptions"""

    @classmethod
    def setUpClass(cls):
        with open(FIXTURE, encoding="utf-8") as fixture_file:
            text = fixture_file.read()
        cls.recorded = json.loads(text)
        cls.document = json.loads(text)
        prepare.drop_deprecated_twins(cls.document)  # the document as the generator reads it
        cls.operations = [
            (path, method, operation)
            for path, item in cls.document["paths"].items()
            for method, operation in item.items()
            if isinstance(operation, dict) and "operationId" in operation
        ]
        # Since API 0.174.0 an operation may name a shared parameter in components.parameters;
        # every test reads its parameters resolved.
        for _, _, operation in cls.operations:
            if "parameters" in operation:
                operation["parameters"] = [_resolved(cls.document, parameter) for parameter in operation["parameters"]]
        # An inline request body is generated as the model <OperationId>Request;
        # a component schema of that name is shadowed by it and never generated.
        cls.shadowed = {
            _request_model(operation["operationId"])
            for _, _, operation in cls.operations
            for content in operation.get("requestBody", {}).get("content", {}).values()
            if "$ref" not in content.get("schema", {})
        }

    def _api(self, operation):
        name = operation["tags"][0].replace(" ", "") + "Api"
        api = getattr(apis, name, None)
        self.assertIsNotNone(api, "no generated %s for %s" % (name, operation["operationId"]))
        return api, name

    def test_api_version_equals_document_version(self):
        version = self.document["info"]["version"]
        self.assertEqual(orbuculum_client.__api_version__, version)
        self.assertEqual(orbuculum_client.__api_supported__, version)
        headers = {}
        for top in ("orbuculum_client", os.path.join("test", "generated")):
            for directory, _, files in os.walk(os.path.join(ROOT, top)):
                for name in files:
                    if name.endswith(".py"):
                        path = os.path.join(directory, name)
                        with open(path, encoding="utf-8") as source:
                            for found in HEADER.findall(source.read()):
                                headers[os.path.relpath(path, ROOT)] = found
        self.assertTrue(headers, "no generated file carries a document version header")
        self.assertEqual({path: found for path, found in headers.items() if found != version}, {})

    def test_changelog_release_supports_document_version(self):
        with open(os.path.join(ROOT, "pyproject.toml"), encoding="utf-8") as pyproject_file:
            package_version = re.search(r'^version = "(.*)"$', pyproject_file.read(), re.MULTILINE)
        self.assertIsNotNone(package_version, "no version in pyproject.toml")
        self.assertEqual(orbuculum_client.__version__, package_version.group(1))
        with open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8") as changelog_file:
            changelog = changelog_file.read()
        version = self.document["info"]["version"]
        # The release's own section, found by its client version: `## <version> — <date> — Supports API <API version>`.
        supported = re.findall(
            r"^## %s — \d{4}-\d{2}-\d{2} — Supports API (.*)$" % re.escape(orbuculum_client.__version__),
            changelog,
            re.MULTILINE,
        )
        self.assertEqual(supported, [version])
        self.assertIn("\n- Regenerated from the API %s OpenAPI specification.\n" % version, changelog)

    def test_model_class_docstrings_equal_schema_descriptions(self):
        for name, schema in self.document["components"]["schemas"].items():
            if "description" not in schema or name in self.shadowed:
                continue
            with self.subTest(schema=name):
                model = getattr(models, name, None)
                self.assertIsNotNone(model, "no generated model %s" % name)
                self.assertEqual((model.__doc__ or "").strip(), _one_line(schema["description"]).strip())

    def test_model_field_descriptions_equal_property_descriptions(self):
        for name, schema in self.document["components"]["schemas"].items():
            if name in self.shadowed:
                continue
            model = getattr(models, name, None)
            self.assertIsNotNone(model, "no generated model %s" % name)
            fields = {field.alias or key: field for key, field in model.model_fields.items()}
            for prop, prop_schema in schema.get("properties", {}).items():
                if "description" not in prop_schema or any(key in prop_schema for key in COMPOSED):
                    continue
                with self.subTest(schema=name, property=prop):
                    self.assertIn(prop, fields)
                    self.assertEqual(fields[prop].description, _one_line(prop_schema["description"]))

    def test_inline_model_field_descriptions_equal_property_descriptions(self):
        # An inline JSON request body (<OperationId>Request, or <OperationId>Request1 beside a multipart body) and
        # an inline JSON answer (<OperationId><code>Response, and the models of the inline objects under it) are
        # generated as models the document does not name: their fields carry its descriptions like a component's.
        def visit(model, schema):
            fields = {field.alias or key: field for key, field in model.model_fields.items()}
            for prop, prop_schema in schema.get("properties", {}).items():
                with self.subTest(model=model.__name__, property=prop):
                    self.assertIn(prop, fields)
                    if "description" in prop_schema and not any(key in prop_schema for key in COMPOSED):
                        self.assertEqual(fields[prop].description, _one_line(prop_schema["description"]))
                    # A `$ref`, or an array of them, is that component's model (API 0.230.0: `transactions`, BE-511).
                    ref = prop_schema.get("items", prop_schema).get("$ref")
                    if ref:
                        self.assertEqual(getattr(_model_of(fields[prop].annotation), "__name__", None), ref.rsplit("/", 1)[1])
                inner = prop_schema.get("items", prop_schema)
                if prop in fields and "properties" in inner and _model_of(fields[prop].annotation):
                    visit(_model_of(fields[prop].annotation), inner)
        visited = set()
        for _, _, operation in self.operations:
            name = _request_model(operation["operationId"])[:-len("Request")]
            body = operation.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema", {})
            found = [(getattr(models, name + "Request" + suffix, None), body) for suffix in ("", "1") if "properties" in body]
            for code, answer in operation["responses"].items():
                schema = answer.get("content", {}).get("application/json", {}).get("schema", {})
                if code.startswith("2") and "properties" in schema:
                    found.append((getattr(models, "%s%sResponse" % (name, code), None), schema))
            for model, schema in found:
                if model is not None and {f.alias or k for k, f in model.model_fields.items()} == set(schema["properties"]):
                    visited.add(model.__name__)
                    visit(model, schema)
        for name in ("PreviewImportRequest1", "PreviewImport200Response", "UpdateImportTable200Response"):  # BE-507, BE-514
            self.assertIn(name, visited)

    def test_api_method_docstrings_carry_operation_descriptions(self):
        for _, _, operation in self.operations:
            if "description" not in operation:
                continue
            api, _ = self._api(operation)
            for variant in ("", "_with_http_info", "_without_preload_content"):
                method = _snake(operation["operationId"]) + variant
                with self.subTest(method=method):
                    self.assertTrue(hasattr(api, method), "no %s.%s" % (api.__name__, method))
                    lines = [line.strip() for line in (getattr(api, method).__doc__ or "").splitlines()]
                    self.assertIn(_one_line(operation["description"]).strip(), lines)

    def test_api_method_parameters_carry_operation_parameters(self):
        for _, _, operation in self.operations:
            api, _ = self._api(operation)
            for parameter in operation.get("parameters", []):
                name = _parameter(parameter["name"])
                for variant in ("", "_with_http_info", "_without_preload_content"):
                    method = _snake(operation["operationId"]) + variant
                    with self.subTest(method=method, parameter=parameter["name"]):
                        self.assertTrue(hasattr(api, method), "no %s.%s" % (api.__name__, method))
                        self.assertIn(name, inspect.signature(getattr(api, method)).parameters)
                        if "description" not in parameter:
                            continue
                        lines = [line.strip() for line in (getattr(api, method).__doc__ or "").splitlines()]
                        # The generator marks a required parameter's description.
                        required = " (required)" if parameter.get("required") else ""
                        self.assertIn((":param %s: %s%s" % (name, _one_line(parameter["description"]), required)).strip(), lines)

    def test_api_method_parameters_follow_operation_order(self):
        for _, _, operation in self.operations:
            api, _ = self._api(operation)
            # The generator puts the required parameters first, each group in the document's order.
            parameters = sorted(operation.get("parameters", []), key=lambda parameter: not parameter.get("required"))
            expected = [_parameter(parameter["name"]) for parameter in parameters]
            for variant in ("", "_with_http_info", "_without_preload_content"):
                method = _snake(operation["operationId"]) + variant
                with self.subTest(method=method):
                    self.assertTrue(hasattr(api, method), "no %s.%s" % (api.__name__, method))
                    found = [name for name in inspect.signature(getattr(api, method)).parameters if name in expected]
                    self.assertEqual(found, expected)

    def test_shared_parameters_are_read_in_their_place(self):
        # The parameter tests read what setUpClass resolved: a shared parameter
        # it dropped or moved would pass all of them unread.
        with open(FIXTURE, encoding="utf-8") as fixture_file:
            recorded = json.load(fixture_file)
        resolved = {(path, method): operation for path, method, operation in self.operations}
        shared = [
            (resolved[path, method], position, _resolved(recorded, parameter))
            for path, item in recorded["paths"].items()
            for method, operation in item.items() if (path, method) in resolved
            for position, parameter in enumerate(operation.get("parameters", [])) if "$ref" in parameter
        ]
        self.assertTrue(shared, "the recorded document names no shared parameter")
        for operation, position, parameter in shared:
            with self.subTest(operation=operation["operationId"], parameter=parameter["name"]):
                self.assertEqual(operation["parameters"][position], parameter)
                api, _ = self._api(operation)
                signature = inspect.signature(getattr(api, _snake(operation["operationId"]))).parameters
                self.assertIn(_parameter(parameter["name"]), signature)

    def test_api_method_date_parameters_are_dates(self):
        for _, _, operation in self.operations:
            api, _ = self._api(operation)
            for parameter in operation.get("parameters", []):
                if parameter.get("schema", {}).get("format") != "date":
                    continue
                name = _parameter(parameter["name"])
                for variant in ("", "_with_http_info", "_without_preload_content"):
                    method = _snake(operation["operationId"]) + variant
                    with self.subTest(method=method, parameter=parameter["name"]):
                        self.assertTrue(hasattr(api, method), "no %s.%s" % (api.__name__, method))
                        signature = inspect.signature(getattr(api, method)).parameters
                        self.assertIn(name, signature)
                        if parameter.get("required"):
                            self.assertEqual(_base_type(signature[name].annotation), datetime.date)
                        else:
                            self.assertEqual(_base_type(signature[name].annotation), typing.Optional[datetime.date])
                            self.assertIsNone(signature[name].default)

    def test_api_calls_send_date_query_parameters_in_date_format(self):
        configuration = orbuculum_client.Configuration(host="https://api.example.com")
        configuration.date_format = DATE_FORMAT
        client = orbuculum_client.ApiClient(configuration)
        for _, _, operation in self.operations:
            query = [parameter for parameter in operation.get("parameters", []) if parameter["in"] == "query"]
            dates = [parameter for parameter in query if parameter.get("schema", {}).get("format") == "date"]
            if not dates:
                continue
            api, _ = self._api(operation)
            method = _snake(operation["operationId"]) + "_without_preload_content"
            # A required date is sent as a date; every other required parameter takes its documented example.
            required_dates = [parameter for parameter in dates if parameter.get("required")]
            required = {
                parameter["name"]: _example(self.document, parameter["schema"], 0, "examples")
                for parameter in operation.get("parameters", [])
                if parameter.get("required") and parameter not in required_dates
            }
            with self.subTest(method=method):
                with mock.patch.object(client, "call_api") as call_api:
                    getattr(api(client), method)(
                        **{_parameter(name): value for name, value in required.items()},
                        **{_parameter(parameter["name"]): DATE for parameter in required_dates}
                    )
                    sent = parse_qsl(urlsplit(call_api.call_args.args[1]).query)
                    # Without the optional dates the call sends exactly the parameters it is given.
                    self.assertEqual(sorted(sent), sorted(
                        [(name, str(value)) for name, value in required.items()]
                        + [(parameter["name"], DATE.strftime(DATE_FORMAT)) for parameter in required_dates]
                    ))
                    getattr(api(client), method)(
                        **{_parameter(name): value for name, value in required.items()},
                        **{_parameter(parameter["name"]): DATE for parameter in dates}
                    )
                    sent = parse_qsl(urlsplit(call_api.call_args.args[1]).query)
                    for parameter in dates:
                        self.assertIn((parameter["name"], DATE.strftime(DATE_FORMAT)), sent)

    def test_api_docs_parameter_rows_carry_operation_parameters(self):
        for _, _, operation in self.operations:
            _, name = self._api(operation)
            with open(os.path.join(ROOT, "docs", name + ".md"), encoding="utf-8") as doc_file:
                markdown = doc_file.read()
            method = _snake(operation["operationId"])
            section = _section(markdown, method)
            for parameter in operation.get("parameters", []):
                with self.subTest(method=method, parameter=parameter["name"]):
                    self.assertIsNotNone(section, "no section # **%s** in docs/%s.md" % (method, name))
                    parameter_name = _parameter(parameter["name"])
                    rows = [line for line in section.splitlines() if line.startswith(" **%s** | " % parameter_name)]
                    self.assertEqual(len(rows), 1, "no parameter row for %s" % parameter_name)
                    self.assertIn("| %s | " % _md_escaped(_one_line(parameter.get("description", ""))), rows[0])
                    self.assertRegex(section, r"(?m)^    %s = " % re.escape(parameter_name))

    def test_api_docs_response_rows_equal_response_descriptions(self):
        for _, _, operation in self.operations:
            _, name = self._api(operation)
            with open(os.path.join(ROOT, "docs", name + ".md"), encoding="utf-8") as doc_file:
                markdown = doc_file.read()
            for code, response in operation.get("responses", {}).items():
                with self.subTest(operation=operation["operationId"], response=code):
                    # The generator writes a response description's `"` as `\"` before HTML-escaping it.
                    row = "**%s** | %s | " % (code, _md_escaped(response.get("description", "").replace('"', '\\"')))
                    self.assertIn(row, markdown)

    def _call(self, operation, status, answer, **arguments):
        """Return the body an API method sent, and what it returned, when the server answered `status` with `answer`."""
        api, _ = self._api(operation)
        client = orbuculum_client.ApiClient(orbuculum_client.Configuration(host="https://api.example.com"))
        response = rest.RESTResponse(SimpleNamespace(
            status=status, reason="", data=json.dumps(answer).encode("utf-8"), headers={"content-type": "application/json"},
        ))
        with mock.patch.object(client, "call_api", return_value=response) as call_api:
            returned = getattr(api(client), _snake(operation["operationId"]))(**arguments)
        return call_api.call_args.args[3], client.sanitize_for_serialization(returned)

    def _arguments(self, operation, case):
        """Return a call's arguments, each required parameter and the request body built from the examples, and that body."""
        arguments = {
            _parameter(parameter["name"]): _example(self.document, parameter["schema"], 0, "examples")
            for parameter in operation.get("parameters", []) if parameter.get("required")
        }
        body = None
        api, _ = self._api(operation)
        signature = inspect.signature(getattr(api, _snake(operation["operationId"]))).parameters
        for content in operation.get("requestBody", {}).get("content", {}).values():
            # The method names the body's model: the generator reuses another operation's inline
            # body for an equal one, so an operation's model may carry another operation's name.
            name, model = next((name, _model_of(p.annotation)) for name, p in signature.items() if _model_of(p.annotation))
            body = _example(self.document, content["schema"], 0, case)
            # A caller that leaves a property out builds the model without it.
            arguments[name] = model(**body) if case == "required" else model.from_dict(body)
        return arguments, body

    def test_flag_query_parameters_are_sent_as_booleans(self):
        # BE-317 (API 0.207.0): each flag goes out as true/false; 0 or 1 is refused before any request.
        client = orbuculum_client.ApiClient(orbuculum_client.Configuration(host="https://api.example.com"))
        report = ("full_period", "include_future_periods", "current_only", "remember")
        exports = ("full_period", "show_totals", "include_future_periods")
        for api, method, required, flags in (
            (apis.ReportsApi, "get_pnl_report", {}, report + ("show_totals",)),
            (apis.ReportsApi, "get_balances_report", {}, report),
            (apis.ReportsApi, "get_cashflow_report", {}, report + ("show_totals", "summary_only", "extended")),
            (apis.ReportsApi, "export_pnl_pdf", {}, exports),
            (apis.ReportsApi, "export_xlsx", {"type": 1}, exports),
            (apis.SelectionApi, "get_selection_tree", {}, ("manageable", "show_hidden")),
            (apis.AccountApi, "get_menu_config", {}, ("hidden",)),
        ):
            call = getattr(api(client), method + "_without_preload_content")
            for flag in flags:
                for value, text in ((True, "true"), (False, "false")):
                    with self.subTest(method=method, flag=flag, value=value):
                        with mock.patch.object(client, "call_api") as call_api:
                            call(workspace_id=1, **required, **{flag: value})
                        sent = parse_qsl(urlsplit(call_api.call_args.args[1]).query)
                        expected = [("workspace_id", "1"), (flag, text)] + [(k, str(v)) for k, v in required.items()]
                        self.assertEqual(sorted(sent), sorted(expected))
        cashflow = apis.ReportsApi(client).get_cashflow_report_without_preload_content
        with mock.patch.object(client, "call_api") as call_api:
            cashflow(workspace_id=1, extended=True, show_totals=False, remember=True)
        sent = parse_qsl(urlsplit(call_api.call_args.args[1]).query)
        self.assertEqual(sorted(sent), [("extended", "true"), ("remember", "true"), ("show_totals", "false"), ("workspace_id", "1")])
        for value in (0, 1):
            with self.subTest(extended=value), mock.patch.object(client, "call_api") as call_api:
                self.assertRaises(ValidationError, cashflow, workspace_id=1, extended=value)
                call_api.assert_not_called()

    def test_account_body_flags_are_sent_as_json_booleans(self):
        # BE-317 (API 0.207.0): sent as JSON true/false, never 1/0 or "1"/"0".
        for build, flags in (
            (models.CreateAccountRequest, dict(workspace_id=1, entity_id=1, hidden=True, hide_balances=False, commission_enabled=True)),
            (models.UpdateAccountRequest, dict(workspace_id=1, id=1, hidden=True, hide_balances=False, limited=True, commission_enabled=False)),
        ):
            with self.subTest(model=build.__name__):
                body = orbuculum_client.ApiClient().sanitize_for_serialization(build(**flags))
                self.assertEqual(json.dumps(body, sort_keys=True), json.dumps(flags, sort_keys=True))

    def test_api_method_form_fields_follow_body_order(self):
        for _, _, operation in self.operations:
            contents = list(operation.get("requestBody", {}).get("content", {}).items())
            if not contents or contents[0][0] != "multipart/form-data":
                continue
            api, _ = self._api(operation)
            schema = _resolved(self.document, contents[0][1]["schema"])
            properties = schema.get("properties", {})
            # The generator puts the required fields first, each group in the document's order.
            expected = [_parameter(name) for name in sorted(properties, key=lambda name: name not in schema.get("required", ()))]
            for variant in ("", "_with_http_info", "_without_preload_content"):
                method = _snake(operation["operationId"]) + variant
                with self.subTest(method=method):
                    self.assertTrue(hasattr(api, method), "no %s.%s" % (api.__name__, method))
                    signature = inspect.signature(getattr(api, method)).parameters
                    self.assertEqual([name for name in signature if name in expected], expected)
                    for name in expected:
                        if name not in schema.get("required", ()):
                            self.assertIsNone(signature[name].default)

    def test_required_nullable_properties_are_required_and_accept_none(self):
        def walk(model, schema):
            fields = {field.alias or key: (key, field) for key, field in model.model_fields.items()}
            for prop, prop_schema in schema.get("properties", {}).items():
                required = prop in schema.get("required", ())
                if required and prop_schema.get("nullable") and "$ref" not in prop_schema:
                    yield model, prop, fields.get(prop)
                if prop in fields and "properties" in prop_schema:
                    yield from walk(_model_of(fields[prop][1].annotation), prop_schema)
        for name, schema in self.document["components"]["schemas"].items():
            if name in self.shadowed:
                continue
            for model, prop, found in walk(getattr(models, name), schema):
                with self.subTest(model=model.__name__, property=prop):
                    self.assertIsNotNone(found, "no field %s on %s" % (prop, model.__name__))
                    key, field = found
                    self.assertTrue(field.is_required(), "%s.%s has a default" % (model.__name__, key))
                    model.__pydantic_validator__.validate_assignment(model.model_construct(), key, None)

    def test_required_properties_are_fields_without_default(self):
        # A property the document requires is a field with no default, in a component model and in
        # the inline objects under it: an answer without it, as an older API sends, fails to parse
        # (API 0.212.0: LedgerVerification `rules` and its invariants `I6` and `I7`, BE-454; API 0.215.0:
        # its invariant `I3`, BE-455; API 0.216.0: TransactionRules `write_floor.refund`, BE-468).
        def loose(model, schema):
            fields = {field.alias or key: field for key, field in model.model_fields.items()}
            for prop, prop_schema in schema.get("properties", {}).items():
                if prop in schema.get("required", ()) and not (prop in fields and fields[prop].is_required()):
                    yield model.__name__, prop
                inline = prop_schema.get("items", prop_schema)
                if prop in fields and "properties" in inline and _model_of(fields[prop].annotation):
                    yield from loose(_model_of(fields[prop].annotation), inline)
        found = []
        for name, schema in self.document["components"]["schemas"].items():
            if name not in self.shadowed and getattr(models, name, None) is not None:
                found += loose(getattr(models, name), schema)
        self.assertEqual(found, [])

    def test_body_without_new_required_nullable_field_reads_as_none(self):
        # A body from an API before the field's release lacks it: it parses, the field None.
        # A body built by hand without it is refused for that field alone: the document requires it.
        schemas = self.document["components"]["schemas"]
        for model, schema, field in (
            (models.ImportStagedRow, schemas["ImportStagedRow"], "twin_of"),  # API 0.231.0, update-table row (BE-516)
            (models.ImportStagedRow, schemas["ImportStagedRow"], "possible_duplicate_of"),  # API 0.236.0, update-table row (BE-523)
            (models.ImportCreateResponseData, schemas["ImportCreateResponse"]["properties"]["data"], "reconciliation_adjustment"),  # API 0.232.0, import/create (BE-518)
        ):
            with self.subTest(model=model.__name__, field=field):
                self.assertIn(field, schema["required"])
                row = _example(self.document, schema, 0, "examples")
                del row[field]
                self.assertIsNone(getattr(model.from_dict(row), field))
                with self.assertRaises(ValidationError) as refused:
                    model(**row)
                self.assertEqual([error["loc"] for error in refused.exception.errors()], [(field,)])

    def test_import_answer_reads_adjustment_and_warnings_as_models(self):
        # API 0.232.0 (BE-518), 0.233.0 (BE-519): createImport is left out of CHANGED_OPERATIONS, so its answer is read here.
        data = _example(self.document, self.document["components"]["schemas"]["ImportCreateResponse"]["properties"]["data"], 0, "examples")
        parsed = models.ImportCreateResponse.from_dict({"status": 200, "data": data}).data
        self.assertIsInstance(parsed.reconciliation_adjustment, models.ImportCreateResponseDataReconciliationAdjustment)
        self.assertIsInstance(parsed.closing_balance_comparison, models.ImportCreateResponseDataClosingBalanceComparison)
        self.assertEqual([type(item) for item in parsed.warnings], [models.ImportCreateResponseDataWarningsInner])
        sent, read = parsed.to_dict(), ("reconciliation_adjustment", "warnings", "closing_balance_comparison")
        self.assertEqual([sent[key] for key in read], [data[key] for key in read])
        none = models.ImportCreateResponse.from_dict({"status": 200, "data": dict(data, reconciliation_adjustment=None)}).data
        self.assertEqual(none.to_dict().get("reconciliation_adjustment", "dropped"), None)  # the null goes back out as null

    def test_deprecated_properties_are_read_through_snake_case_twins(self):
        # BE-307: a camelCase read property is `deprecated` beside its snake_case twin of the same
        # value. Both take one Python name, so the generator reads the document without the
        # deprecated spelling; the twin rule lives in scripts/prepare_document.py.
        def walk(model, schema):
            fields = {field.alias or key: field for key, field in model.model_fields.items()}
            for prop, prop_schema in schema.get("properties", {}).items():
                if prop_schema.get("deprecated"):
                    yield model, prop, fields
                elif prop in fields and "properties" in prop_schema:
                    yield from walk(_model_of(fields[prop].annotation), prop_schema)
        found = [
            item for name, schema in self.recorded["components"]["schemas"].items()
            if name not in self.shadowed for item in walk(getattr(models, name), schema)
        ]
        for model, prop, fields in found:
            with self.subTest(model=model.__name__, property=prop):
                self.assertNotIn(prop, fields)
                self.assertNotIn(prop, getattr(model, "_%s__properties" % model.__name__))
                self.assertIn(prepare.snake_case(prop), fields)

    def test_twin_filter_on_the_recorded_document(self):
        # scripts/prepare_document.py on the recorded document and on variants of it.
        row = "#/components/schemas/TransactionCanonicalRow"
        with self.subTest(case="recorded"):
            document = copy.deepcopy(self.recorded)
            document["paths"]["/api/transaction/list"]["get"]["deprecated"] = True  # an operation's flag stays
            dropped = prepare.drop_deprecated_twins(document)
            self.assertIs(document["paths"]["/api/transaction/list"]["get"].pop("deprecated"), True)
            self.assertNotIn('"deprecated": true', json.dumps(document))
            self.assertIn(row + "/properties/senderAccountId", dropped)
            # A deprecated subtree goes whole: nothing under a dropped pointer is reported on its own.
            self.assertEqual([inner for pointer in dropped for inner in dropped if inner.startswith(pointer + "/")], [])
            names = {pointer.rsplit("/", 1)[1] for pointer in dropped if pointer.startswith(row + "/properties/")}
            required = self.recorded["components"]["schemas"]["TransactionCanonicalRow"]["required"]
            self.assertEqual(document["components"]["schemas"]["TransactionCanonicalRow"]["required"], [name for name in required if name not in names])
        with self.subTest(case="filtered again"):
            document = copy.deepcopy(self.document)
            self.assertEqual((prepare.drop_deprecated_twins(document), document), ([], self.document))
        for case, change, orphans in (
            ("twin missing", lambda properties: properties.pop("sender_account_id"), ["senderAccountId"]),
            ("twin deprecated", lambda properties: properties["sender_account_id"].update(deprecated=True), ["senderAccountId", "sender_account_id"]),
            ("two orphans", lambda properties: [properties.pop(name) for name in ("sender_account_id", "is_out")], ["senderAccountId", "isOut"]),
        ):
            document = copy.deepcopy(self.recorded)
            change(document["components"]["schemas"]["TransactionCanonicalRow"]["properties"])
            with self.subTest(case=case), tempfile.TemporaryDirectory() as directory:
                path = os.path.join(directory, "spec.json")
                with open(path, "w", encoding="utf-8") as spec_file:
                    json.dump(document, spec_file)
                with mock.patch("builtins.print") as printed:
                    self.assertEqual(prepare.main(path), 1)
                for name in orphans:
                    self.assertIn("%s/properties/%s" % (row, name), printed.call_args.args[0])
                with open(path, encoding="utf-8") as spec_file:
                    self.assertEqual(json.load(spec_file), document)  # the spec file is not rewritten

    def test_example_addresses_are_substituted(self):
        # scripts/prepare_document.py's example pass. No line under test/ may carry an address the
        # address gate refuses, so each input address is composed at run time from parts (synthetic).
        ip, mail, at_x = "%d.168.1.1" % 192, "jane@" + ".".join(("x", "io")), "@" + ".".join(("x", "io"))
        kept = ["0.0.113.5", "127.0.0.1", "%d.1.1.1" % 300, "%d.2.3.4.5" % 1, "a@example.com", "b@mail.example.org", "C@Example.NET", "d@host.test", "e@localhost"]
        operation = {"parameters": [{"name": "ip", "example": ip}], "responses": {"200": {"examples": {"one": {"value": {"user_email": mail, "seen": [ip]}}}}}}
        for case, document, expected, pointers in (
            ("example and examples", {"paths": {"/api/x": {"get": operation}}},
             {"paths": {"/api/x": {"get": {"parameters": [{"name": "ip", "example": "0.168.1.1"}], "responses": {"200": {"examples": {"one": {"value": {"user_email": "jane@example.net", "seen": ["0.168.1.1"]}}}}}}}}},
             ["#/paths//api/x/get/parameters/0/example", "#/paths//api/x/get/responses/200/examples"]),
            ("in-rule and look-alike", {"example": kept + ["x@not" + "example.com", "y@example.com." + ".".join(("x", "io")), "%s or %s" % (mail, ip)]},
             {"example": kept + ["x@example.net", "y@example.net", "jane@example.net or 0.168.1.1"]}, ["#/example"]),
            ("not an example", {"info": {"description": mail}, "servers": [{"url": "http://%s:8080" % ip}], "properties": {"example": {"description": ip, "example": ip}}},
             {"info": {"description": mail}, "servers": [{"url": "http://%s:8080" % ip}], "properties": {"example": {"description": ip, "example": "0.168.1.1"}}},
             ["#/properties/example/example"]),
            ("non-string", {"example": 192, "examples": [None, True, 1.5]}, {"example": 192, "examples": [None, True, 1.5]}, []),
            ("no examples", {"openapi": "3.0.0", "paths": {}}, {"openapi": "3.0.0", "paths": {}}, []),
        ):
            with self.subTest(case=case):
                self.assertEqual(prepare.substitute_examples(document), pointers)
                self.assertEqual(document, expected)
                self.assertEqual(prepare.substitute_examples(document), [])  # a second call rewrites nothing
                self.assertEqual(document, expected)
        with self.subTest(case="recorded"):
            document = copy.deepcopy(self.recorded)
            self.assertEqual(prepare.substitute_examples(document), [])
            self.assertEqual((document["info"]["version"], document["servers"][0]["url"]), ("0.253.0", "https://api.example.com"))
        with self.subTest(case="recorded, as the producer sends it"):
            text = json.dumps(self.recorded)
            for rewritten, live in (("0.168.1.1", ip), ("0.0.113.5", "%d.0.113.5" % 203), ("jane@example.net", mail), ("sam@example.net", "sam" + at_x)):
                text = text.replace('"%s"' % rewritten, '"%s"' % live)
            document = json.loads(text)
            self.assertEqual(len(prepare.substitute_examples(document)), 5)
            self.assertEqual(document, self.recorded)

    def test_no_test_file_carries_an_address_the_gate_refuses(self):
        # The generator copies example values into test/generated: none may be an IPv4 outside 0.0.0.0/8
        # and 127.0.0.0/8 or an e-mail on a non-reserved domain (scripts/prepare_document.py).
        def reserved(domain):
            labels = domain.lower().split(".")
            return labels[-1] in ("example", "test", "invalid") or ".".join(labels[-2:]) in ("example.com", "example.org", "example.net")
        found = []
        for directory, _, files in os.walk(os.path.join(ROOT, "test")):
            for name in (name for name in files if name.endswith((".py", ".json", ".md"))):
                with open(os.path.join(directory, name), encoding="utf-8") as test_file:
                    text = test_file.read()
                found += [(name, m.group(0)) for m in re.finditer(r"(?<![\d.])\d{1,3}(?:\.\d{1,3}){3}(?![\d.])", text)
                          if m.group(0).split(".")[0] not in ("0", "127") and all(int(part) <= 255 for part in m.group(0).split("."))]
                found += [(name, m.group(1)) for m in re.finditer(r"(?<=[\w.%+-])@([\w-]+(?:\.[\w-]+)+)", text) if not reserved(m.group(1))]
        self.assertEqual(found, [])

    def test_component_models_are_exported_from_package(self):
        for name in self.document["components"]["schemas"]:
            if name in self.shadowed:
                continue
            with self.subTest(schema=name):
                self.assertIs(getattr(orbuculum_client, name, None), getattr(models, name, None))
                self.assertIsNotNone(getattr(models, name, None), "no generated model %s" % name)

    def test_documented_response_bodies_survive_parsing(self):
        for _, _, operation in self.operations:
            if operation["operationId"] not in CHANGED_OPERATIONS:
                continue
            arguments, _ = self._arguments(operation, "examples")
            for code, response in operation["responses"].items():
                if not code.startswith("2"):
                    continue
                schema = _resolved(self.document, response["content"]["application/json"]["schema"])
                # A body is a oneOf whole (as the activity journal's paged or cursor answer), or its `data` is.
                members = schema["oneOf"] if "oneOf" in schema else schema["properties"]["data"].get("oneOf", [None])
                for branch in range(len(members)):
                    for case in ("examples", "negated", "null", "required"):
                        answer = _example(self.document, schema, branch, case)
                        with self.subTest(operation=operation["operationId"], response=code, branch=branch, case=case):
                            _, returned = self._call(operation, int(code), answer, **arguments)
                            expected = _utc_as_offset(answer)
                            if case == "required":
                                # A property the server did not send reads as unset, never as an error.
                                returned, expected = _without_nulls(returned), _without_nulls(expected)
                            self.assertEqual(returned, expected)

    def test_recorded_first_page_keeps_filter_projects(self):
        # BE-266: a first page without a cursor, in either direction, offers the account's projects.
        for name in ("first_page", "first_page_up"):
            text, body = _recorded_list(name)
            raw = body["data"]["filter_projects"]
            with self.subTest(fixture=name):
                self.assertEqual({item["is_default"] for item in raw}, {True, False}, "the recording must offer the default project and another")
                parsed = _parsed_list(text).data.filter_projects
                self.assertEqual(
                    [{field: getattr(item, field) for field in ("id", "name", "icon", "color", "is_default")} for item in parsed],
                    raw,
                )

    def test_recorded_first_page_comes_back_whole(self):
        operation = next(item for _, _, item in self.operations if item["operationId"] == "listTransactions")
        arguments, _ = self._arguments(operation, "examples")
        for name in ("first_page", "first_page_up", "cursor_page", "workspace_wide", "first_page_no_projects", "first_page_empty_account"):
            _, body = _recorded_list(name)
            expected = _without_twins(_recorded_list(name)[1])
            # Only the two date-time fields the client parses change form; every other date is a string it keeps.
            for item in expected["data"]["chunk"]:
                item["dt"] = _utc_as_offset(item["dt"])
                item["data"]["created_at"] = _utc_as_offset(item["data"]["created_at"])
            with self.subTest(fixture=name):
                _, returned = self._call(operation, 200, body, **arguments)
                self.assertEqual(returned, expected)

    def test_recorded_empty_filter_projects_stays_empty(self):
        # BE-266: [] is a first page with nothing to offer, with rows or on an account that has none.
        for name in ("first_page_no_projects", "first_page_empty_account"):
            text, body = _recorded_list(name)
            with self.subTest(fixture=name):
                self.assertEqual(body["data"]["filter_projects"], [])
                parsed = _parsed_list(text)
                self.assertEqual(parsed.data.filter_projects, [])
                self.assertEqual(parsed.to_dict()["data"]["filter_projects"], [])
                self.assertEqual(parsed.to_dict()["data"]["context"], body["data"]["context"])

    def test_recorded_body_without_filter_projects_reads_as_none(self):
        # A cursor page and workspace-wide mode send no key, and neither does a server before BE-266.
        before = _recorded_list("first_page")[1]
        del before["data"]["filter_projects"]
        for name, text in (
            ("cursor_page", _recorded_list("cursor_page")[0]),
            ("workspace_wide", _recorded_list("workspace_wide")[0]),
            ("first_page_before_BE-266", json.dumps(before)),
        ):
            with self.subTest(body=name):
                self.assertNotIn("filter_projects", json.loads(text)["data"])
                parsed = _parsed_list(text)
                self.assertIsNone(parsed.data.filter_projects)
                self.assertNotIn("filter_projects", parsed.to_dict()["data"])

    def test_filter_projects_item_outside_project_is_rejected(self):
        for case, change in (
            ("without is_default", lambda item: item.pop("is_default")),
            ("icon outside the enum", lambda item: item.update(icon=item["icon"] + "s")),
            ("color outside the enum", lambda item: item.update(color=item["color"] + "s")),
        ):
            for position in (0, -1):
                body = _recorded_list("first_page")[1]
                change(body["data"]["filter_projects"][position])
                with self.subTest(case=case, position=position):
                    with self.assertRaises(ValidationError):
                        _parsed_list(json.dumps(body))

    def test_documented_enum_values_are_accepted(self):
        # A body carrying any value the document declares parses: a model that
        # rejects one fails every response that carries it.
        found = [_enums(getattr(models, name), schema) for name, schema in self.document["components"]["schemas"].items() if name not in self.shadowed]
        # An inline JSON request body is generated under a name the document does not give (the multipart body of
        # previewImport took PreviewImportRequest, so its JSON body is PreviewImportRequest1): its models are found by field set.
        directory = os.path.join(ROOT, "orbuculum_client", "models")
        modules = [importlib.import_module("orbuculum_client.models." + name[:-3]) for name in sorted(os.listdir(directory)) if name.endswith(".py") and name != "__init__.py"]
        generated = [item for module in modules for item in vars(module).values() if isinstance(item, type) and issubclass(item, BaseModel) and item.__module__ == module.__name__]
        for _, _, operation in self.operations:
            schema = operation.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema", {})
            if "$ref" in schema or "properties" not in schema or '"enum"' not in json.dumps(schema):
                continue
            matched = [model for model in generated if {field.alias or key for key, field in model.model_fields.items()} == set(schema["properties"])]
            with self.subTest(operation=operation["operationId"]):
                self.assertTrue(matched, "no generated model has the fields of the JSON body of %s" % operation["operationId"])
            found += [_enums(model, schema) for model in matched]
        for enums in found:
            for model, field, values in enums:
                with self.subTest(model=model.__name__, field=field):
                    self.assertIsNotNone(values, "no field %s on %s" % (field, model.__name__))
                for value in values or ():
                    with self.subTest(model=model.__name__, field=field, value=value):
                        model.__pydantic_validator__.validate_assignment(model.model_construct(), field, value)

    def test_documented_request_bodies_are_sent_whole(self):
        for _, _, operation in self.operations:
            if operation["operationId"] not in CHANGED_OPERATIONS or "requestBody" not in operation:
                continue
            code = next(code for code in operation["responses"] if code.startswith("2"))
            # The server answers with its documented body: a response model may require properties.
            answer = _example(self.document, operation["responses"][code]["content"]["application/json"]["schema"], 0, "examples")
            for case in ("examples", "null", "required"):
                arguments, body = self._arguments(operation, case)
                with self.subTest(operation=operation["operationId"], case=case):
                    sent, _ = self._call(operation, int(code), answer, **arguments)
                    # A property the caller did not set is not sent, not even as null.
                    self.assertEqual(sent, body)

    def test_changed_operations_are_documented_and_generated(self):
        # The round trips above visit only what the constant names: a name the
        # document lacks would pass them by visiting nothing.
        documented = {operation["operationId"]: operation for _, _, operation in self.operations}
        for name in CHANGED_OPERATIONS:
            with self.subTest(operation=name):
                self.assertIn(name, documented)
                api, _ = self._api(documented[name])
                self.assertTrue(hasattr(api, _snake(name)), "no %s.%s" % (api.__name__, _snake(name)))
                self.assertTrue(any(code.startswith("2") for code in documented[name]["responses"]))
                # An inline JSON body reaches the method as its own <OperationId>Request, or as the model of the
                # operation whose equal inline body the generator reused (undoChangeSet takes CommitChangeSetRequest).
                body = documented[name].get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema", {})
                if "properties" in body:
                    model = next(_model_of(p.annotation) for p in inspect.signature(getattr(api, _snake(name))).parameters.values() if _model_of(p.annotation)).__name__
                    owner = next((o for o in documented.values() if _request_model(o["operationId"]) == model), {})
                    self.assertEqual(owner.get("requestBody", {}).get("content", {}).get("application/json", {}).get("schema"), body, "%s takes %s" % (_snake(name), model))

    def test_changed_operations_go_to_their_documented_path_and_verb(self):
        # The round trips read the body sent and the answer parsed; this reads where the call went.
        client = orbuculum_client.ApiClient(orbuculum_client.Configuration(host="https://api.example.com"))
        for path, method, operation in self.operations:
            if operation["operationId"] not in CHANGED_OPERATIONS:
                continue
            api, _ = self._api(operation)
            arguments, _ = self._arguments(operation, "examples")
            with self.subTest(operation=operation["operationId"]), mock.patch.object(client, "call_api") as call_api:
                getattr(api(client), _snake(operation["operationId"]) + "_without_preload_content")(**arguments)
                self.assertEqual((call_api.call_args.args[0], urlsplit(call_api.call_args.args[1]).path), (method.upper(), path))

    def test_rule_values_travel_in_each_documented_form(self):
        # BE-528: an offer's `value` is an integer, a boolean (field done) or null (label_id); a repeat's, since API
        # 0.240.1, an integer or null. `_example` takes only the first member of a oneOf, so the round trips above carry
        # the integer alone; JSON text tells true from 1.
        documented = {op["operationId"]: op for _, _, op in self.operations}
        for name, code, where, values in (("ruleRepeats", "200", ("repeats", 0), (45, None)),
                                          ("ruleOfferOutcome", "201", ("offer",), (45, True, False, None))):
            operation = documented[name]
            schema = operation["responses"][code]["content"]["application/json"]["schema"]
            for value in values:
                arguments, body = self._arguments(operation, "examples")
                answer = _example(self.document, schema, 0, "examples")
                item = answer["data"]
                for step in where:
                    item = item[step]
                item["value"] = value
                for key in [key for key, given in arguments.items() if isinstance(given, BaseModel)]:
                    body["value"] = value
                    arguments[key] = type(arguments[key]).from_dict(body)
                with self.subTest(operation=name, value=value):
                    sent, returned = self._call(operation, int(code), answer, **arguments)
                    self.assertEqual(json.dumps(returned, sort_keys=True), json.dumps(_utc_as_offset(answer), sort_keys=True))
                    self.assertEqual(json.dumps(sent, sort_keys=True), json.dumps(body, sort_keys=True))

    def test_change_set_header_is_sent_only_when_given(self):
        # BE-526 (API 0.237.0): the three review-mark operations take the documented header as an optional
        # argument after their body, so existing calls keep working, and send it only when given.
        client = orbuculum_client.ApiClient(orbuculum_client.Configuration(host="https://api.example.com"))
        header = "X-Orbuculum-Change-Set"
        documented = {op["operationId"]: op for _, _, op in self.operations}
        for name in ("createOpenQuestion", "closeOpenQuestion", "setTransactionNeedsReview"):
            operation = documented[name]
            self.assertIn(header, [p["name"] for p in operation.get("parameters", [])])
            api, _ = self._api(operation)
            arguments, _ = self._arguments(operation, "examples")
            call = getattr(api(client), _snake(operation["operationId"]) + "_without_preload_content")
            signature = list(inspect.signature(call).parameters)
            bodies = [name for name, value in arguments.items() if isinstance(value, BaseModel)]
            for given in (7, None):
                with self.subTest(operation=operation["operationId"], given=given), mock.patch.object(client, "call_api") as call_api:
                    self.assertIsNone(inspect.signature(call).parameters["x_orbuculum_change_set"].default)
                    self.assertTrue(all(signature.index(body) < signature.index("x_orbuculum_change_set") for body in bodies))
                    call(**arguments, **({} if given is None else {"x_orbuculum_change_set": given}))
                    sent = call_api.call_args.args[2]
                    if given is None:
                        self.assertNotIn(header, sent)
                    else:
                        self.assertEqual(str(sent.get(header)), "7")

    def test_bot_server_key_is_sent_where_the_document_asks_for_it(self):
        # BE-525 (API 0.238.0): botServerKey goes out under its documented header beside the bearer
        # token, and only on the operations whose security names it.
        scheme = self.document["components"]["securitySchemes"]["botServerKey"]
        configuration = orbuculum_client.Configuration(
            host="https://api.example.com", access_token="synthetic-access-token", api_key={"botServerKey": "synthetic-bot-key"},
        )
        expected = {"type": "api_key", "in": scheme["in"], "key": scheme["name"], "value": "synthetic-bot-key"}
        self.assertEqual(configuration.auth_settings().get("botServerKey"), expected)
        client = orbuculum_client.ApiClient(configuration)
        bot = [op for _, _, op in self.operations if op["tags"][0] == "BotConversation"]
        wants = {op["operationId"]: any("botServerKey" in r for r in op.get("security", [])) for op in bot}
        self.assertTrue(wants.get("appendBotTurn"), "appendBotTurn's security does not name botServerKey")
        for operation in bot:
            api, _ = self._api(operation)
            arguments, _ = self._arguments(operation, "examples")
            with self.subTest(operation=operation["operationId"]), mock.patch.object(client, "call_api") as call_api:
                getattr(api(client), _snake(operation["operationId"]) + "_without_preload_content")(**arguments)
                sent = call_api.call_args.args[2]
                self.assertEqual(sent.get("Authorization"), "Bearer synthetic-access-token")
                self.assertEqual(sent.get(scheme["name"]), "synthetic-bot-key" if wants[operation["operationId"]] else None)

    def test_recorded_auth_bodies_come_back_whole(self):
        operations = {operation["operationId"]: operation for _, _, operation in self.operations}
        plain = {"login_request": models.LoginRequest(email="alice@example.com", password="synthetic-secret")}
        long_session = {"login_request": models.LoginRequest(email="alice@example.com", password="synthetic-secret", session="long")}
        token = {"session_token_request": models.SessionTokenRequest(refresh_token="synthetic-refresh-token")}
        for operation_id, arguments, name, model in (
            ("login", plain, "login_200", models.LoginResponse),
            ("login", long_session, "login_200_long_session", models.LoginResponse),
            ("sessionRefresh", token, "session_refresh_200", models.SessionRefreshResponse),
            ("sessionRevoke", token, "session_revoke_200", models.SuccessResponse),
        ):
            text, body = _recorded_auth(name)
            with self.subTest(fixture=name):
                self.assertIsInstance(orbuculum_client.ApiClient().deserialize(text, model.__name__, "application/json"), model)
                _, returned = self._call(operations[operation_id], 200, body, **arguments)
                self.assertEqual(returned, _utc_as_offset(body))

    def test_recorded_login_without_session_has_no_refresh_credential(self):
        text, body = _recorded_auth("login_200")
        self.assertEqual(sorted(body["data"]), ["token", "user"], "the recording must be a login without session=long")
        parsed = orbuculum_client.ApiClient().deserialize(text, "LoginResponse", "application/json")
        self.assertIsNone(parsed.data.refresh_token)
        self.assertIsNone(parsed.data.refresh_expires_at)
        self.assertEqual(parsed.to_dict(), body)

    def test_recorded_refresh_credentials_are_typed(self):
        for name, model in (("login_200_long_session", "LoginResponse"), ("session_refresh_200", "SessionRefreshResponse")):
            text, body = _recorded_auth(name)
            with self.subTest(fixture=name):
                data = orbuculum_client.ApiClient().deserialize(text, model, "application/json").data
                self.assertIs(type(data.refresh_token), str)
                self.assertEqual(data.refresh_token, body["data"]["refreshToken"])
                self.assertIsInstance(data.refresh_expires_at, datetime.datetime)
                self.assertEqual(data.refresh_expires_at.isoformat(), _utc_as_offset(body["data"]["refreshExpiresAt"]))

    def test_recorded_session_refresh_without_a_credential_is_rejected(self):
        for key in ("token", "refreshToken", "refreshExpiresAt"):
            _, body = _recorded_auth("session_refresh_200")
            del body["data"][key]
            with self.subTest(missing=key):
                with self.assertRaises(ValidationError):
                    orbuculum_client.ApiClient().deserialize(json.dumps(body), "SessionRefreshResponse", "application/json")

    def test_session_route_missing_on_the_server_is_not_a_success(self):
        # A backend without BE-284 answers HTTP 200 with this body, recorded from
        # POST /api/auth/session/no-such-route: the HTTP status alone means nothing.
        operations = {operation["operationId"]: operation for _, _, operation in self.operations}
        answer = {"status": 404, "error": "Internal server error"}
        for operation_id in ("sessionRefresh", "sessionRevoke"):
            with self.subTest(operation=operation_id):
                with self.assertRaises(ValidationError):
                    self._call(
                        operations[operation_id], 200, answer,
                        session_token_request=models.SessionTokenRequest(refresh_token="synthetic-refresh-token"),
                    )

    def test_auth_requests_go_out_under_their_wire_names(self):
        operations = {operation["operationId"]: operation for _, _, operation in self.operations}
        login = {"email": "alice@example.com", "password": "synthetic-secret"}
        for operation_id, argument, request, name, sent_body in (
            ("login", "login_request", models.LoginRequest(**login), "login_200", dict(login, remember=False)),
            ("login", "login_request", models.LoginRequest(**login, session=None), "login_200", dict(login, remember=False)),
            (
                "login", "login_request",
                models.LoginRequest(**login, session="long", client_label="Synthetic client"),
                "login_200_long_session",
                dict(login, remember=False, session="long", clientLabel="Synthetic client"),
            ),
            (
                "sessionRefresh", "session_token_request",
                models.SessionTokenRequest(refresh_token="synthetic-refresh-token"),
                "session_refresh_200", {"refreshToken": "synthetic-refresh-token"},
            ),
            (
                "sessionRevoke", "session_token_request",
                models.SessionTokenRequest(refresh_token="synthetic-refresh-token"),
                "session_revoke_200", {"refreshToken": "synthetic-refresh-token"},
            ),
        ):
            with self.subTest(operation=operation_id, sent=sorted(sent_body)):
                sent, _ = self._call(operations[operation_id], 200, _recorded_auth(name)[1], **{argument: request})
                self.assertEqual(sent, sent_body)

    def test_auth_requests_outside_the_document_are_rejected(self):
        login = {"email": "alice@example.com", "password": "synthetic-secret"}
        for case, build in (
            ("session short", lambda: models.LoginRequest(**login, session="short")),
            ("session in capitals", lambda: models.LoginRequest(**login, session="LONG")),
            ("session short from a dict", lambda: models.LoginRequest.from_dict(dict(login, session="short"))),
            ("no refresh token", lambda: models.SessionTokenRequest()),
        ):
            with self.subTest(case=case):
                with self.assertRaises(ValidationError):
                    build()

    def test_session_calls_send_exact_content_type_and_no_authorization(self):
        # The monolith reads a JSON body only under exactly `application/json`:
        # with a charset it answers 400 (recorded). A session call runs on an
        # expired JWT, so a configured access token must stay out of it.
        operations = {operation["operationId"]: operation for _, _, operation in self.operations}
        client = orbuculum_client.ApiClient(
            orbuculum_client.Configuration(host="https://api.example.com", access_token="synthetic-access-token")
        )
        token = models.SessionTokenRequest(refresh_token="synthetic-refresh-token")

        def headers(operation_id, **arguments):
            api, _ = self._api(operations[operation_id])
            with mock.patch.object(client, "call_api") as call_api:
                getattr(api(client), _snake(operation_id) + "_without_preload_content")(**arguments)
            return call_api.call_args.args[2]

        # The same client does send the token on a route the document protects.
        self.assertEqual(headers("getUserProfile")["Authorization"], "Bearer synthetic-access-token")
        for operation_id in ("sessionRefresh", "sessionRevoke"):
            with self.subTest(operation=operation_id):
                sent = headers(operation_id, session_token_request=token)
                self.assertNotIn("Authorization", sent)
                self.assertEqual(sent["Content-Type"], "application/json")


if __name__ == '__main__':
    unittest.main()
