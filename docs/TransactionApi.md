# orbuculum_client.TransactionApi

All URIs are relative to *https://orbuculum.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**add_transaction_commission**](TransactionApi.md#add_transaction_commission) | **POST** /api/transaction/add-commission | Add commission to a transaction
[**check_chained_transactions**](TransactionApi.md#check_chained_transactions) | **POST** /api/transaction/check-chained-transactions | Check chained transactions affected by mass action
[**create_transaction**](TransactionApi.md#create_transaction) | **POST** /api/transaction/create | Create a new transaction
[**create_transaction_batch**](TransactionApi.md#create_transaction_batch) | **POST** /api/transaction/create-batch | Create many transactions in one all-or-nothing call
[**delete_transaction**](TransactionApi.md#delete_transaction) | **POST** /api/transaction/delete | Delete an existing transaction
[**delete_transaction_file**](TransactionApi.md#delete_transaction_file) | **POST** /api/transaction/delete-file | Delete a transaction file
[**download_transaction_file**](TransactionApi.md#download_transaction_file) | **GET** /api/transaction/download-file | Download a transaction file
[**export_account_transactions_pdf**](TransactionApi.md#export_account_transactions_pdf) | **GET** /account/export-pdf | Export the transaction list of an account as PDF
[**export_transactions_pdf**](TransactionApi.md#export_transactions_pdf) | **GET** /api/transaction/export-pdf | Export an account&#39;s transactions as PDF
[**get_recalculated_balances**](TransactionApi.md#get_recalculated_balances) | **GET** /api/transaction/get-recalculated-balances | Poll for balance recalculation status
[**get_refund_candidates**](TransactionApi.md#get_refund_candidates) | **GET** /api/transaction/refund-candidates | Rank earlier expense postings that a refund may return
[**get_selectable_accounts**](TransactionApi.md#get_selectable_accounts) | **GET** /api/transaction/selectable-accounts | Accounts selectable in one transaction-modal slot
[**get_transaction**](TransactionApi.md#get_transaction) | **GET** /api/transaction/get | Get a single transaction by id or apikey with enriched data
[**list_transaction_files**](TransactionApi.md#list_transaction_files) | **GET** /api/transaction/list-files | List files for a transaction
[**list_transactions**](TransactionApi.md#list_transactions) | **GET** /api/transaction/list | List transactions (cursor pagination); account_id optional (workspace-wide when omitted)
[**mutate_transactions**](TransactionApi.md#mutate_transactions) | **POST** /api/transaction/mutate | Unified transaction mutation endpoint
[**set_balance_invalid**](TransactionApi.md#set_balance_invalid) | **POST** /api/transaction/set-balance-invalid | Trigger balance recalculation for specified accounts
[**set_transaction_needs_review**](TransactionApi.md#set_transaction_needs_review) | **POST** /api/transaction/set-needs-review | Set or clear the needs_review mark of a transaction
[**update_transaction**](TransactionApi.md#update_transaction) | **POST** /api/transaction/update | Update an existing transaction
[**upload_transaction_files**](TransactionApi.md#upload_transaction_files) | **POST** /api/transaction/upload-files | Upload files to a transaction
[**verify_transaction_ledger**](TransactionApi.md#verify_transaction_ledger) | **GET** /api/transaction/verify | Check ledger invariants (read-only)


# **add_transaction_commission**
> CommissionCreatedResponse add_transaction_commission(add_commission_request, x_orbuculum_change_set=x_orbuculum_change_set)

Add commission to a transaction

Adds commission to an existing transaction with specified commission type and value

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.add_commission_request import AddCommissionRequest
from orbuculum_client.models.commission_created_response import CommissionCreatedResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    add_commission_request = orbuculum_client.AddCommissionRequest() # AddCommissionRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Add commission to a transaction
        api_response = api_instance.add_transaction_commission(add_commission_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of TransactionApi->add_transaction_commission:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->add_transaction_commission: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **add_commission_request** | [**AddCommissionRequest**](AddCommissionRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**CommissionCreatedResponse**](CommissionCreatedResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Commission added successfully |  -  |
**400** | Malformed JSON body. |  -  |
**422** | Validation failure: malformed commission payload, invalid side, missing required fields, or non-positive amounts. Also returned when a new commission&#39;s parent is a row synchronized from another workspace. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**404** | Transaction not found |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **check_chained_transactions**
> check_chained_transactions(check_chained_transactions_request)

Check chained transactions affected by mass action

Check chained transactions for mass action pre-flight

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.check_chained_transactions_request import CheckChainedTransactionsRequest
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    check_chained_transactions_request = orbuculum_client.CheckChainedTransactionsRequest() # CheckChainedTransactionsRequest | 

    try:
        # Check chained transactions affected by mass action
        api_instance.check_chained_transactions(check_chained_transactions_request)
    except Exception as e:
        print("Exception when calling TransactionApi->check_chained_transactions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **check_chained_transactions_request** | [**CheckChainedTransactionsRequest**](CheckChainedTransactionsRequest.md)|  | 

### Return type

void (empty response body)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Chained transactions check result |  -  |
**400** | Bad request |  -  |
**403** | No access to this workspace: not a member, or a client connection token whose scope excludes it |  -  |
**422** | Batch limit exceeded |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_transaction**
> CreateTransaction200Response create_transaction(create_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set)

Create a new transaction

Creates a new transaction in the system. Auto-calculation feature: at least one amount (sender_amount or receiver_amount) must be provided. If only one is provided, the other will be calculated automatically using the exchange rate for the transaction date — or copied as-is when both accounts use the same currency. The `project_id` field is optional — if omitted (or null/empty), the workspace's default label is used.

Same-currency rule: when the sender and receiver accounts use the same currency the two amounts must be equal — no forex can exist. If only one amount is sent the other is a copy (no rate). Different amounts return 422 `Validation failed` with a `details[]` item `{field: "receiver_amount", message}`. With `commission_appliance: 0` the compared sender amount is `sender_amount` minus the included commission. For an intermediary transfer the rule applies to each leg whose two accounts share a currency (`details[].field` `intermediary_amount` for leg 1, `receiver_amount` for leg 2).

Single-amount semantic (cross-currency): for a transaction whose sender and receiver accounts are in different currencies, provide EXACTLY ONE of `sender_amount` or `receiver_amount`. The backend derives the other side from the transaction-date exchange rate and forex is 0. Providing BOTH amounts makes the backend treat them as factum and compute forex from the implied rate (receiver_amount / sender_amount vs the official rate), so sending two EQUAL amounts on a cross-currency pair fabricates phantom forex.

Example — record a 57 EUR cost paid from an EUR account into a USD account: send {"sender_account_id": <EUR account>, "receiver_account_id": <USD account>, "sender_amount": "57.00"} and OMIT receiver_amount. The backend computes receiver_amount at the date's EUR→USD rate and forex = 0. Do NOT send "receiver_amount": "57.00" alongside it — that implies a 1:1 rate and creates phantom forex.

Optional list diff: send `list_scope: {accountId, filter, window}` — the list scope that `/api/transaction/mutate` takes — to receive a top-level `list_diff` next to `data`: the window diff `{drops, upserts, balanceUpdates, summary}` that `/api/transaction/mutate` returns for the same change. The write itself does not change. `list_diff` is absent on a dry-run preview, on any error, and when the diff could not be built after the write committed; reload the list when it is absent. An invalid `list_scope` returns 422 `Validation failed` with `details[].field` `list_scope.accountId`, `list_scope.filter` or `list_scope.window`, and nothing is written. Without `list_scope` (or with `list_scope: null`) the response is unchanged. If the row is committed but its full body cannot be built, the answer is still 201 and `data` holds only `id` (intermediary: `leg1_id`, `leg2_id`, `leg1.id`, `leg2.id`) and, when there are any, `possible_duplicates` and `warnings`. Do not repeat the create.

A create without `apikey` is checked for a possible duplicate: an existing transaction you can view with the same sending and receiving account, the same `sender_amount` and `receiver_amount`, and a date within 1 day (an expected payment counts too). Amounts are compared as this API returns them: each is rounded to the precision of its account's currency. Such a create writes nothing and answers 409 with `duplicate_candidate` (the original's id and the matched fields), also on dry_run; repeat it with `allow_duplicate: true` to write it anyway, which the row records. Amounts derived independently on the two sides of a cross-currency transfer match only when they are equal at that precision.

A create with `apikey` is never refused as a possible duplicate: it is written, and `data.possible_duplicates` lists the existing transactions you can view that carry no external key of their own or through a linked row (the other leg, the parent of a commission), hold the same money account (type 2 or 5) on the same side with an equal amount on that side (compared at the precision of the account's currency), and are dated within 1 day (UTC; an expected payment counts too). The other side's account and amount are not compared. For an intermediary transfer both legs are examined. The nearest day comes first, then the lowest id. The list is also on a dry_run preview, and is absent when nothing matches; `allow_duplicate` does not affect it.

Reconciliation gap warning: when this income or expense posting is written outside a reconciliation change set and closes, fully or partly, the open difference of the first balance assertion after it on its account, the answer still succeeds and `data.warnings` carries one `closes_reconciliation_gap` item: look for the real cause of the difference first (a missing or wrong statement row, a transfer, a duplicate) and post a correcting income or expense only as the last resort. A dry_run returns the same warning. Inside a reconciliation change set I3 judges such a posting instead, as before. `warnings` is absent when there are none.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.create_transaction200_response import CreateTransaction200Response
from orbuculum_client.models.create_transaction_request import CreateTransactionRequest
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    create_transaction_request = orbuculum_client.CreateTransactionRequest() # CreateTransactionRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Create a new transaction
        api_response = api_instance.create_transaction(create_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of TransactionApi->create_transaction:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->create_transaction: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_transaction_request** | [**CreateTransactionRequest**](CreateTransactionRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**CreateTransaction200Response**](CreateTransaction200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Transaction created |  -  |
**200** | Dry-run preview (returned when request body has dry_run&#x3D;true). No DB writes performed. |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**404** | Account not found |  -  |
**405** | Method not allowed |  -  |
**409** | Conflict - duplicate apikey, or a keyless create refused as a possible duplicate (the body carries duplicate_candidate; repeat with allow_duplicate: true to write it); on a real create and on dry_run |  -  |
**422** | Unprocessable entity - DTO validation failed OR workspace lacks a default label (when project_id is omitted). At least one account-eligibility violation — a forbidden account direction (floor), an account_limitation row, or a sub-tab slot mismatch. &#x60;details[]&#x60; carries one item per violation, each with &#x60;reason&#x60; and &#x60;context&#x60;; all violations of a request are returned together. A permission failure that is the ONLY violation still returns 403, not 422. Sender and receiver (or an intermediary leg&#39;s two accounts) use the same currency but the amounts differ — &#x60;details[]&#x60; items &#x60;{field, message}&#x60; without &#x60;reason&#x60;. Also returned, with nothing written, when the apikey contains &#39;connection:&#39; and the request carries a commission: such a key marks a row synchronized from another workspace, which takes no new commission. A zero or negative sender_amount / receiver_amount (outside a note) answers 422 on that field (\&quot;… must be greater than zero.\&quot;); both amounts absent answers 422 on both fields (\&quot;At least one amount (sender_amount or receiver_amount) must be provided.\&quot;). |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_transaction_batch**
> TransactionBatchCreateResponse create_transaction_batch(create_transaction_batch_request, x_orbuculum_change_set=x_orbuculum_change_set)

Create many transactions in one all-or-nothing call

Creates every row of `rows` in one database transaction and reports, per row, `created` (the new transaction's id) or `already_existed` (the original's id). Each row has the shape of CreateTransactionRequest; `workspace_id` comes from the envelope and `dry_run` is ignored.

Idempotency key per row: the row's `apikey` as sent, else a content key derived from the date of `dt` (UTC), the sending and receiving accounts and `sender_amount`. The n-th identical keyless row of one request gets its own key (an ordinal); a keyless row that matches an existing transaction you can view, or an earlier row of the same request (same accounts, same amounts at the precision of each account's currency, dates within 1 day), is not written and answers `duplicate_candidate` with the original's `id` (and `duplicate_candidate.row_index` when an earlier row of this request created it); send `allow_duplicate: true` on that row to write it. A row sent with `apikey` is never refused as a possible duplicate: it is written with status `created`, and its `possible_duplicates` lists the existing transactions you can view that carry no external key of their own or through a linked row (the other leg, the parent of a commission), hold the same money account (type 2 or 5) on the same side with an equal amount on that side (compared at the precision of the account's currency), and are dated within 1 day (UTC; an expected payment counts too). The other side's account and amount are not compared. `possible_duplicates[].row_index` names the earlier row of this request that created the match. The list is absent when nothing matches. A repeat of the whole batch creates nothing. A key already exists when a transaction holding it shares the row's sending account or its receiving account (for an intermediary row: the intermediary account). Imports use the same keys, so rows already imported answer `already_existed`.

A row without `apikey` must carry `dt` and a non-empty `sender_amount` (a `receiver_amount` alone is refused with 422). On any error nothing is written, and the error's `details` carries an item with `field` `row_index` naming the failing row. No row-count limit.

A `created` row whose income or expense posting closes, fully or partly, the open difference of a balance assertion outside a reconciliation change set carries `warnings` (the same items as `data.warnings` of /api/transaction/create) in its `results` entry; the row is written all the same.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.create_transaction_batch_request import CreateTransactionBatchRequest
from orbuculum_client.models.transaction_batch_create_response import TransactionBatchCreateResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    create_transaction_batch_request = orbuculum_client.CreateTransactionBatchRequest() # CreateTransactionBatchRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Create many transactions in one all-or-nothing call
        api_response = api_instance.create_transaction_batch(create_transaction_batch_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of TransactionApi->create_transaction_batch:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->create_transaction_batch: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_transaction_batch_request** | [**CreateTransactionBatchRequest**](CreateTransactionBatchRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**TransactionBatchCreateResponse**](TransactionBatchCreateResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Every row is created or already existed |  -  |
**400** | Bad request - body not JSON, rows missing or not a non-empty list, a row not an object, an invalid timezone or a missing exchange rate in a row |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - no access to the workspace, or a row&#39;s permission gate fails |  -  |
**404** | A row&#39;s account not found |  -  |
**405** | Method not allowed |  -  |
**409** | Conflict - nothing was written. Either a row&#39;s key was taken by a concurrent request whose row no longer exists, so there is no original to report and the whole batch can be sent again; or the change set named in X-Orbuculum-Change-Set does not accept writes |  -  |
**422** | Unprocessable entity - field validation of a row (&#x60;details[].field&#x60; &#x60;rows[&lt;i&gt;].&lt;field&gt;&#x60;), a keyless row without dt or sender_amount, or a label / eligibility violation of a row |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_transaction**
> TransactionDeletedResponse delete_transaction(delete_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set)

Delete an existing transaction

Permanently deletes a transaction from the system. This action cannot be undone. Note: This endpoint uses POST method instead of DELETE because it requires a JSON request body.

Optional list diff: send `list_scope: {accountId, filter, window}` — the list scope that `/api/transaction/mutate` takes — to receive a top-level `list_diff` next to `data`: the window diff `{drops, upserts, balanceUpdates, summary}` that `/api/transaction/mutate` returns for the same change. The write itself does not change. `list_diff` is absent on any error, and when the diff could not be built after the write committed; reload the list when it is absent. An invalid `list_scope` returns 422 `Validation failed` with `details[].field` `list_scope.accountId`, `list_scope.filter` or `list_scope.window`, and nothing is written. Without `list_scope` (or with `list_scope: null`) the response is unchanged.

Chained pairs: deleting either leg of a chained pair deletes both legs and their commissions atomically. The partner leg passes the same initial-balance (422) and permission (403) checks as the requested leg; if either leg fails a check, or any delete fails (500), nothing is deleted. The partner leg and its deleted commissions are listed in `removed_ids` (with `account_id`) and in `list_diff.drops` (with `list_scope`); `data.deleted_commissions` keeps describing the requested leg's own commissions.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.delete_transaction_request import DeleteTransactionRequest
from orbuculum_client.models.transaction_deleted_response import TransactionDeletedResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    delete_transaction_request = orbuculum_client.DeleteTransactionRequest() # DeleteTransactionRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Delete an existing transaction
        api_response = api_instance.delete_transaction(delete_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of TransactionApi->delete_transaction:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->delete_transaction: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_transaction_request** | [**DeleteTransactionRequest**](DeleteTransactionRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**TransactionDeletedResponse**](TransactionDeletedResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Transaction deleted successfully |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**404** | Transaction not found |  -  |
**405** | Method not allowed |  -  |
**422** | Unprocessable entity — initial-balance transactions are read-only and cannot be deleted; correct or remove the opening balance with POST /api/account/update (&#x60;initial_balance&#x60;; &#39;0&#39; removes it) |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_transaction_file**
> DeleteFileResponse delete_transaction_file(delete_file_request)

Delete a transaction file

Permanently deletes a file attachment from a transaction. This action cannot be undone.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.delete_file_request import DeleteFileRequest
from orbuculum_client.models.delete_file_response import DeleteFileResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    delete_file_request = orbuculum_client.DeleteFileRequest() # DeleteFileRequest | 

    try:
        # Delete a transaction file
        api_response = api_instance.delete_transaction_file(delete_file_request)
        print("The response of TransactionApi->delete_transaction_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->delete_transaction_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_file_request** | [**DeleteFileRequest**](DeleteFileRequest.md)|  | 

### Return type

[**DeleteFileResponse**](DeleteFileResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | File deleted successfully |  -  |
**400** | Bad request - missing required fields or invalid format |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - no manage access to transaction accounts |  -  |
**404** | File or transaction not found |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **download_transaction_file**
> bytearray download_transaction_file(workspace_id, transaction_id, file_id)

Download a transaction file

Downloads a single file's content as raw binary. Returns the file with appropriate Content-Type and security headers.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    workspace_id = 1 # int | Workspace ID
    transaction_id = 456 # int | Transaction ID
    file_id = 123 # int | File ID

    try:
        # Download a transaction file
        api_response = api_instance.download_transaction_file(workspace_id, transaction_id, file_id)
        print("The response of TransactionApi->download_transaction_file:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->download_transaction_file: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **transaction_id** | **int**| Transaction ID | 
 **file_id** | **int**| File ID | 

### Return type

**bytearray**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/octet-stream, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | File content returned as raw binary |  -  |
**400** | Bad request - missing required fields |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - no manage access to transaction accounts |  -  |
**404** | File or transaction not found |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **export_account_transactions_pdf**
> bytearray export_account_transactions_pdf(account_id=account_id, date_from=date_from, date_to=date_to, counterparty=counterparty, amount_from=amount_from, amount_to=amount_to, api=api, label_ids=label_ids, comment=comment, target_date=target_date, timezone=timezone, its_safari=its_safari, simplified=simplified, inverted=inverted, hide_future=hide_future, include_notes=include_notes)

Export the transaction list of an account as PDF

Web route with session authentication; a JWT is not accepted here. Callers with a bearer token use GET /api/transaction/export-pdf (operationId exportTransactionsPdf), which returns the same file.

### Example


```python
import orbuculum_client
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)


# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    account_id = 56 # int |  (optional)
    date_from = 'date_from_example' # str | Y-m-d H:i:s (optional)
    date_to = 'date_to_example' # str | Y-m-d H:i:s (optional)
    counterparty = [56] # List[int] |  (optional)
    amount_from = 'amount_from_example' # str |  (optional)
    amount_to = 'amount_to_example' # str |  (optional)
    api = 'api_example' # str |  (optional)
    label_ids = [56] # List[int] |  (optional)
    comment = 'comment_example' # str |  (optional)
    target_date = 'target_date_example' # str |  (optional)
    timezone = 'timezone_example' # str |  (optional)
    its_safari = False # bool |  (optional) (default to False)
    simplified = False # bool |  (optional) (default to False)
    inverted = False # bool |  (optional) (default to False)
    hide_future = False # bool |  (optional) (default to False)
    include_notes = False # bool | Include notes in the export. Default: notes are left out. (optional) (default to False)

    try:
        # Export the transaction list of an account as PDF
        api_response = api_instance.export_account_transactions_pdf(account_id=account_id, date_from=date_from, date_to=date_to, counterparty=counterparty, amount_from=amount_from, amount_to=amount_to, api=api, label_ids=label_ids, comment=comment, target_date=target_date, timezone=timezone, its_safari=its_safari, simplified=simplified, inverted=inverted, hide_future=hide_future, include_notes=include_notes)
        print("The response of TransactionApi->export_account_transactions_pdf:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->export_account_transactions_pdf: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **account_id** | **int**|  | [optional] 
 **date_from** | **str**| Y-m-d H:i:s | [optional] 
 **date_to** | **str**| Y-m-d H:i:s | [optional] 
 **counterparty** | [**List[int]**](int.md)|  | [optional] 
 **amount_from** | **str**|  | [optional] 
 **amount_to** | **str**|  | [optional] 
 **api** | **str**|  | [optional] 
 **label_ids** | [**List[int]**](int.md)|  | [optional] 
 **comment** | **str**|  | [optional] 
 **target_date** | **str**|  | [optional] 
 **timezone** | **str**|  | [optional] 
 **its_safari** | **bool**|  | [optional] [default to False]
 **simplified** | **bool**|  | [optional] [default to False]
 **inverted** | **bool**|  | [optional] [default to False]
 **hide_future** | **bool**|  | [optional] [default to False]
 **include_notes** | **bool**| Include notes in the export. Default: notes are left out. | [optional] [default to False]

### Return type

**bytearray**

### Authorization

No authorization required

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/pdf

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | PDF file |  -  |
**302** | No session: redirect to login |  -  |
**400** | A parameter has an invalid value |  -  |
**403** | No access to the account |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **export_transactions_pdf**
> bytearray export_transactions_pdf(workspace_id, account_id, date_from=date_from, date_to=date_to, x_timezone=x_timezone, counterparty=counterparty, amount_from=amount_from, amount_to=amount_to, comment=comment, label_ids=label_ids, api=api, simplified=simplified, inverted=inverted, hide_future=hide_future, include_notes=include_notes)

Export an account's transactions as PDF

Returns the same PDF as the web route GET /account/export-pdf for one account. Rows are selected with the filters and access rules of GET /api/transaction/list; notes are left out unless include_notes is true. One file holds at most 1000 past and 1000 future transactions; when more match, the answer is 422 and no file — narrow the period.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    workspace_id = 1 # int | Workspace ID
    account_id = 10 # int | The account whose transactions the file lists
    date_from = 'Thu Jan 01 00:00:00 UTC 2026' # date | First day (YYYY-MM-DD), as in GET /api/transaction/list: a whole day in the X-Timezone zone; without date_to the period is open at its end. (optional)
    date_to = 'Sat Jan 31 00:00:00 UTC 2026' # date | Last day (YYYY-MM-DD), inclusive, as in GET /api/transaction/list; without date_from the period is open at its start. (optional)
    x_timezone = 'Europe/Kyiv' # str | IANA timezone name: the zone of the date_from/date_to days, of the row dates and of the generation time printed in the file. Absent or invalid: UTC. (optional)
    counterparty = '101_205' # str | Counterparty account IDs separated by underscore, as in GET /api/transaction/list. (optional)
    amount_from = '100.00' # str | Min amount on this account's side, inclusive, as in GET /api/transaction/list. (optional)
    amount_to = '5000.00' # str | Max amount on this account's side, inclusive, as in GET /api/transaction/list. (optional)
    comment = 'Supplies' # str | Case-insensitive substring of the comment, as in GET /api/transaction/list. (optional)
    label_ids = '1_5' # str | Label IDs separated by underscore, as in GET /api/transaction/list. (optional)
    api = 'api_example' # str | API-source filter, as in GET /api/transaction/list. (optional)
    simplified = False # bool | The simplified layout, as the option of the same name of the web export. (optional) (default to False)
    inverted = False # bool | The inverted view of amounts and balances, as the option of the same name of the web export. (optional) (default to False)
    hide_future = False # bool | Leave out future-dated transactions; they then do not count against the row limit. (optional) (default to False)
    include_notes = False # bool | Include notes. Default: notes are left out. (optional) (default to False)

    try:
        # Export an account's transactions as PDF
        api_response = api_instance.export_transactions_pdf(workspace_id, account_id, date_from=date_from, date_to=date_to, x_timezone=x_timezone, counterparty=counterparty, amount_from=amount_from, amount_to=amount_to, comment=comment, label_ids=label_ids, api=api, simplified=simplified, inverted=inverted, hide_future=hide_future, include_notes=include_notes)
        print("The response of TransactionApi->export_transactions_pdf:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->export_transactions_pdf: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **account_id** | **int**| The account whose transactions the file lists | 
 **date_from** | **date**| First day (YYYY-MM-DD), as in GET /api/transaction/list: a whole day in the X-Timezone zone; without date_to the period is open at its end. | [optional] 
 **date_to** | **date**| Last day (YYYY-MM-DD), inclusive, as in GET /api/transaction/list; without date_from the period is open at its start. | [optional] 
 **x_timezone** | **str**| IANA timezone name: the zone of the date_from/date_to days, of the row dates and of the generation time printed in the file. Absent or invalid: UTC. | [optional] 
 **counterparty** | **str**| Counterparty account IDs separated by underscore, as in GET /api/transaction/list. | [optional] 
 **amount_from** | **str**| Min amount on this account&#39;s side, inclusive, as in GET /api/transaction/list. | [optional] 
 **amount_to** | **str**| Max amount on this account&#39;s side, inclusive, as in GET /api/transaction/list. | [optional] 
 **comment** | **str**| Case-insensitive substring of the comment, as in GET /api/transaction/list. | [optional] 
 **label_ids** | **str**| Label IDs separated by underscore, as in GET /api/transaction/list. | [optional] 
 **api** | **str**| API-source filter, as in GET /api/transaction/list. | [optional] 
 **simplified** | **bool**| The simplified layout, as the option of the same name of the web export. | [optional] [default to False]
 **inverted** | **bool**| The inverted view of amounts and balances, as the option of the same name of the web export. | [optional] [default to False]
 **hide_future** | **bool**| Leave out future-dated transactions; they then do not count against the row limit. | [optional] [default to False]
 **include_notes** | **bool**| Include notes. Default: notes are left out. | [optional] [default to False]

### Return type

**bytearray**

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/pdf, application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The PDF, with its file name in Content-Disposition |  -  |
**400** | Invalid parameter: a malformed date or amount, date_from after date_to, an unknown label or counterparty id, or a missing or malformed workspace_id, account_id or option. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden — no access to the workspace (a connection token scoped to other workspaces included), or the role has no permission on account_id. |  -  |
**404** | Workspace or account not found |  -  |
**422** | More transactions match than one file may hold; narrow the period with date_from and date_to. No file is returned. |  -  |
**500** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_recalculated_balances**
> GetRecalculatedBalancesResponse get_recalculated_balances(workspace_id, account_ids=account_ids)

Poll for balance recalculation status

Returns recalculation status for specified accounts (or all accounts). An account is_calculating=true when recalculation is pending or in progress.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.get_recalculated_balances_response import GetRecalculatedBalancesResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    workspace_id = 56 # int | 
    account_ids = [56] # List[int] |  (optional)

    try:
        # Poll for balance recalculation status
        api_response = api_instance.get_recalculated_balances(workspace_id, account_ids=account_ids)
        print("The response of TransactionApi->get_recalculated_balances:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->get_recalculated_balances: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**|  | 
 **account_ids** | [**List[int]**](int.md)|  | [optional] 

### Return type

[**GetRecalculatedBalancesResponse**](GetRecalculatedBalancesResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Recalculation status |  -  |
**400** | Validation error |  -  |
**422** | account_ids names an account that does not exist in this workspace. error and details name the ids. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**500** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_refund_candidates**
> RefundCandidatesResponse get_refund_candidates(workspace_id, amount, currency_id, dt, account_id, text=text, cost_account_id=cost_account_id, limit=limit)

Rank earlier expense postings that a refund may return

For a refund of `amount`, received on `account_id` on `dt`, returns the earlier expense postings (to a cost account) it may return, ranked by raw_score, best first, with each purchase's id and the amount not yet refunded.

Amounts compare in the currency of the purchase's expense (cost) account (`currency_id`), not in that of the money account `account_id`. `remaining_amount` = the purchase's amount minus the refunds already linked to it (refund_of_transaction_id). A candidate needs a remaining amount at least the refund, a date on or before `dt`, and must be visible to the caller under the same rules as GET /api/transaction/list. The score weighs the amount (equal to the remaining or the full amount), whether `account_id` paid the purchase, the words `text` shares with the purchase's comment, and how recent the purchase is. A partial refund (less than the remaining amount) received on the account that paid the purchase, less than 180 days after it, scores at least 0.6, so it qualifies without matching text. Candidates below a score of 0.6 are not returned, so an empty list means no purchase qualified.

The list is ordered by raw_score, highest first; ties go to the later date (closer to the refund), then to the higher transaction_id. score only admits a candidate (0.6 and above); raw_score weighs the same evidence without the 0.6 floor and grades the amount: the closer the refund is to the purchase's remaining amount, the higher. cost_account_id narrows the list to purchases booked to that cost account. limit caps the list (default 20, max 100); total_count is the number of candidates that matched before the cap, so a client knows when it got a slice.

text also orders the list. raw_score's text term is 0 for a purchase whose comment and counterparty (the name of its cost account's entity) share no word with text, and 0.5 + 0.5 x the share of the words of text found in them otherwise. Words compare case- and punctuation-insensitively; words shorter than 3 characters and words without a letter (pure numbers) are ignored; a word of 6 or more characters compares by its first 5, a word of 5 by its first 4. So a purchase that shares at least one word with text ranks above every purchase that shares none, paid by the same account, whose remaining amount is at most 10% above the refund and whose date is less than 180 days before it; with the rest of the evidence equal, the more words it shares, the higher it ranks. score, and so which candidates are returned, still compares text with the comment alone. Without text, the order and every raw_score are as described above.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.refund_candidates_response import RefundCandidatesResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    workspace_id = 1 # int | Workspace ID
    amount = '30.00' # str | The refund's amount, in the currency of the purchase's expense (cost) account (`currency_id`); greater than zero
    currency_id = 1 # int | Currency of the purchase's expense (cost) account, the account the purchase was booked to; not the currency of the money account that paid it and receives the refund (`account_id`). `amount` is given in this currency; any other currency finds nothing.
    dt = 'Thu Dec 10 00:00:00 UTC 2026' # date | The refund's date (Y-m-d); candidates are dated on or before it
    account_id = 10 # int | The money or debt account that receives the refund
    text = 'Office chair return' # str | Free text of the refund (e.g. its statement line), compared word by word with the purchase's comment, and for the order (raw_score) also with its counterparty, the name of the purchase's cost account's entity (optional)
    cost_account_id = 20 # int | The expense (cost) account the refunded money came from (the refund's sender). Given, only purchases booked to this cost account are returned; absent, purchases of any cost account. A positive integer. (optional)
    limit = 20 # int | The most candidates to return, from 1 to 100 (default 20); total_count in the response says how many matched before this cap. (optional)

    try:
        # Rank earlier expense postings that a refund may return
        api_response = api_instance.get_refund_candidates(workspace_id, amount, currency_id, dt, account_id, text=text, cost_account_id=cost_account_id, limit=limit)
        print("The response of TransactionApi->get_refund_candidates:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->get_refund_candidates: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **amount** | **str**| The refund&#39;s amount, in the currency of the purchase&#39;s expense (cost) account (&#x60;currency_id&#x60;); greater than zero | 
 **currency_id** | **int**| Currency of the purchase&#39;s expense (cost) account, the account the purchase was booked to; not the currency of the money account that paid it and receives the refund (&#x60;account_id&#x60;). &#x60;amount&#x60; is given in this currency; any other currency finds nothing. | 
 **dt** | **date**| The refund&#39;s date (Y-m-d); candidates are dated on or before it | 
 **account_id** | **int**| The money or debt account that receives the refund | 
 **text** | **str**| Free text of the refund (e.g. its statement line), compared word by word with the purchase&#39;s comment, and for the order (raw_score) also with its counterparty, the name of the purchase&#39;s cost account&#39;s entity | [optional] 
 **cost_account_id** | **int**| The expense (cost) account the refunded money came from (the refund&#39;s sender). Given, only purchases booked to this cost account are returned; absent, purchases of any cost account. A positive integer. | [optional] 
 **limit** | **int**| The most candidates to return, from 1 to 100 (default 20); total_count in the response says how many matched before this cap. | [optional] 

### Return type

[**RefundCandidatesResponse**](RefundCandidatesResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Ranked candidates (possibly empty) |  -  |
**400** | A required parameter is missing or invalid (details[] names each field) |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - no access to the workspace |  -  |
**404** | account_id does not exist in this workspace |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_selectable_accounts**
> SelectableAccountsResponse get_selectable_accounts(workspace_id, subtab, slot)

Accounts selectable in one transaction-modal slot

Returns the account ids the transaction modal may offer for one (sub-tab, slot) pair. `account_ids` are the accounts a fresh render shows; `hidden_account_ids` are accounts that match the slot but are hidden, supplied so an edit-mode client can un-hide the participants of the transaction being edited. Label-limitation and counterparty-pair filtering remain client-side.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.selectable_accounts_response import SelectableAccountsResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    workspace_id = 56 # int | 
    subtab = 'expenses' # str | 
    slot = 'slot_example' # str | 

    try:
        # Accounts selectable in one transaction-modal slot
        api_response = api_instance.get_selectable_accounts(workspace_id, subtab, slot)
        print("The response of TransactionApi->get_selectable_accounts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->get_selectable_accounts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**|  | 
 **subtab** | **str**|  | 
 **slot** | **str**|  | 

### Return type

[**SelectableAccountsResponse**](SelectableAccountsResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Selectable accounts for the slot |  -  |
**400** | Validation error |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**422** | Unknown subtab or slot, or undefined (subtab, slot) pair |  -  |
**500** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_transaction**
> TransactionGetSingleResponse get_transaction(workspace_id, id=id, apikey=apikey)

Get a single transaction by id or apikey with enriched data

Get a single transaction by `id` or `apikey`.

SINGLE mode only: returns ONE transaction wrapped in
`{status, data: Transaction}` (TransactionGetSingleResponse).

The legacy offset list mode of this endpoint was removed —
the canonical cursor listing now lives at GET /api/transaction/list.
(The wrapped envelope avoids silent payload loss in
Pydantic-based SDK clients.)

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.transaction_get_single_response import TransactionGetSingleResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    workspace_id = 1 # int | Workspace ID
    id = 1 # int | Transaction ID (id or apikey required) (optional)
    apikey = 'apikey_example' # str | Idempotency key of the transaction to look up (id or apikey required). Returns the single row holding the key: for a transaction through an intermediary account, its first leg. (optional)

    try:
        # Get a single transaction by id or apikey with enriched data
        api_response = api_instance.get_transaction(workspace_id, id=id, apikey=apikey)
        print("The response of TransactionApi->get_transaction:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->get_transaction: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **id** | **int**| Transaction ID (id or apikey required) | [optional] 
 **apikey** | **str**| Idempotency key of the transaction to look up (id or apikey required). Returns the single row holding the key: for a transaction through an intermediary account, its first leg. | [optional] 

### Return type

[**TransactionGetSingleResponse**](TransactionGetSingleResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Transaction details retrieved successfully (TransactionGetSingleResponse). |  -  |
**400** | Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - the transaction exists but the requesting role may not view it (strict 3-way permission gate). A non-existent id returns 404, never 403. |  -  |
**404** | Transaction not found - no transaction with the given id/apikey exists in this workspace. Returned for any non-existent id, including id&#x3D;0 and negative ids. |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_transaction_files**
> ListFilesResponse list_transaction_files(workspace_id, transaction_id)

List files for a transaction

Returns metadata (id, name, mime type) for all files attached to a transaction. Does not include file content.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.list_files_response import ListFilesResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    workspace_id = 1 # int | Workspace ID
    transaction_id = 456 # int | Transaction ID

    try:
        # List files for a transaction
        api_response = api_instance.list_transaction_files(workspace_id, transaction_id)
        print("The response of TransactionApi->list_transaction_files:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->list_transaction_files: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **transaction_id** | **int**| Transaction ID | 

### Return type

[**ListFilesResponse**](ListFilesResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | File list retrieved successfully |  -  |
**400** | Bad request - missing required fields |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - no manage access to transaction accounts |  -  |
**404** | Transaction not found |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_transactions**
> AccountTransactionsResponse list_transactions(workspace_id, account_id=account_id, direction=direction, limit=limit, cursor_dt=cursor_dt, cursor_id=cursor_id, date_from=date_from, date_to=date_to, x_timezone=x_timezone, counterparty=counterparty, amount_from=amount_from, amount_to=amount_to, comment=comment, label_ids=label_ids, api=api, notes=notes, apikey=apikey, with_total=with_total, needs_review=needs_review)

List transactions (cursor pagination); account_id optional (workspace-wide when omitted)

Canonical cursor-based transaction listing. When account_id is supplied, returns that account's ledger with an account-level summary; when omitted, returns every transaction the role is permitted to see across the workspace with summary: null. The now-based seam keeps future-dated rows off the first page by default (direction=down).

In per-account mode the first page (no cursor, either direction) also carries data.filter_projects: the projects the account's Project filter offers, independent of every filter parameter of this request. It is absent on cursor pages and in workspace-wide mode.

Initial balance: an account's initial balance is a transaction dated 1970-01-01 00:00:00 (row field isInitial: true). date_from excludes it like every other earlier row; its amount, with all earlier flows, is carried in summary.opening_balance (per-account mode, when date_from is sent) and in every row's balance_after. With no other filter narrowing the rows, summary.opening_balance + recent.received - recent.sent equals the balance_after of the window's last non-future row.

Filters combine with AND: every filter parameter sent narrows the rows further; within counterparty and within label_ids the ids are alternatives (a row matching any of them passes). Rows are ordered by (dt, id), descending for direction=down and ascending for direction=up. The first page (no cursor) is split at the seam (now + 59 s) whatever date_from and date_to say: direction=down holds no future-dated rows, direction=up only future-dated ones; a non-empty apikey lifts the split, except with notes=only.

Balances: an account balance counts every transaction dated at or before now and `done` plays no part, so a row with schedule_status overdue already counts in it and a row with pending does not yet.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.account_transactions_response import AccountTransactionsResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    workspace_id = 1 # int | Workspace ID
    account_id = 10 # int | Account ID to list transactions for. Omit for a workspace-wide listing (summary will be null). (optional)
    direction = down # str | Pagination direction: 'up' (newer) or 'down' (older). Default 'down' (past/current rows, latest first). (optional) (default to down)
    limit = 40 # int | Items per page (1-200, default 40) (optional)
    cursor_dt = '2026-03-30T14:00:00+03:00' # str | Cursor: datetime of last item. Pass back the offset-ISO `pagination.nextCursor.dt` value from a previous page (e.g. 2026-03-30T14:00:00+03:00). A naive 'YYYY-MM-DD HH:MM:SS' value is also accepted and interpreted as UTC. (optional)
    cursor_id = 460 # int | Cursor: ID of last item (optional)
    date_from = '2026-01-01' # str | Date filter start (YYYY-MM-DD). The day window is interpreted in the working timezone (X-Timezone header; UTC when absent/invalid). Rows dated before this bound, the initial-balance row (1970-01-01 00:00:00) included, are excluded; their net amount is reported in summary.opening_balance. (optional)
    date_to = '2026-12-31' # str | Date filter end (YYYY-MM-DD). The day window is interpreted in the working timezone (X-Timezone header; UTC when absent/invalid). Inclusive: the whole day counts, up to 23:59:59. (optional)
    x_timezone = 'Europe/Kyiv' # str | IANA timezone name (e.g. Europe/Kyiv) used to emit all datetime instants as explicit-offset ISO-8601 and to interpret the date_from/date_to day window. Absent or invalid → UTC (…Z). (optional)
    counterparty = '101_205_300' # str | Counterparty account IDs separated by underscore; a row matches when its sender or its receiver account is any of them. Pieces that read as 0 (non-numeric text) are dropped without an error. (optional)
    amount_from = '100.00' # str | Min amount filter, inclusive (amount >= amount_from). Per-account: the leg facing the account; workspace-wide: either leg. (optional)
    amount_to = '5000.00' # str | Max amount filter, inclusive (amount <= amount_to). Per-account: the leg facing the account; workspace-wide: either leg. (optional)
    comment = 'Supplies' # str | Case-insensitive substring match on the comment: a row passes when its comment contains this text. (optional)
    label_ids = '1_5_12' # str | Label IDs separated by underscore; a row matches when its label is any of them. Pieces that read as 0 (non-numeric text) are dropped without an error. (optional)
    api = 'only' # str | API-source filter. 'only' returns only API-created transactions (a key set and not imported); 'hide' returns the rest (no key, or imported); omit or any other value returns all. (optional)
    notes = all # str | Note filter. 'all' (default) returns notes and transactions; 'hide' excludes notes; 'only' returns notes only, and of the other filters only date_from and date_to then apply. (optional) (default to all)
    apikey = 'eb:12:345' # str | Exact idempotency key. Returns every row holding this key (a key is unique per account, so rows with no account in common may share it), future-dated rows included; for a transaction through an intermediary account, its first leg. With account_id, only rows touching that account are searched, so the first leg of such a transaction is not found under its receiver account; to check whether an earlier write landed, omit account_id. Without account_id, an empty chunk means no row with this key is visible to the caller: a restricted role gets an empty chunk even for a key that create refuses with 409. An empty value is ignored; a non-string value answers 400. (optional)
    with_total = False # bool | Opt-in totalCount. When true (1/true), pagination.totalCount is the exact count of the full filtered set (identical across pages of the same filter). Default false → totalCount is null (COUNT(*) is skipped to keep cursor paging cheap on large tables). (optional) (default to False)
    needs_review = true # bool | True (1) returns only transactions marked needs_review; false (0) only unmarked ones; omit for all. Ignored when notes=only (only the date range applies there). Any other value answers 400. (optional)

    try:
        # List transactions (cursor pagination); account_id optional (workspace-wide when omitted)
        api_response = api_instance.list_transactions(workspace_id, account_id=account_id, direction=direction, limit=limit, cursor_dt=cursor_dt, cursor_id=cursor_id, date_from=date_from, date_to=date_to, x_timezone=x_timezone, counterparty=counterparty, amount_from=amount_from, amount_to=amount_to, comment=comment, label_ids=label_ids, api=api, notes=notes, apikey=apikey, with_total=with_total, needs_review=needs_review)
        print("The response of TransactionApi->list_transactions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->list_transactions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **account_id** | **int**| Account ID to list transactions for. Omit for a workspace-wide listing (summary will be null). | [optional] 
 **direction** | **str**| Pagination direction: &#39;up&#39; (newer) or &#39;down&#39; (older). Default &#39;down&#39; (past/current rows, latest first). | [optional] [default to down]
 **limit** | **int**| Items per page (1-200, default 40) | [optional] 
 **cursor_dt** | **str**| Cursor: datetime of last item. Pass back the offset-ISO &#x60;pagination.nextCursor.dt&#x60; value from a previous page (e.g. 2026-03-30T14:00:00+03:00). A naive &#39;YYYY-MM-DD HH:MM:SS&#39; value is also accepted and interpreted as UTC. | [optional] 
 **cursor_id** | **int**| Cursor: ID of last item | [optional] 
 **date_from** | **str**| Date filter start (YYYY-MM-DD). The day window is interpreted in the working timezone (X-Timezone header; UTC when absent/invalid). Rows dated before this bound, the initial-balance row (1970-01-01 00:00:00) included, are excluded; their net amount is reported in summary.opening_balance. | [optional] 
 **date_to** | **str**| Date filter end (YYYY-MM-DD). The day window is interpreted in the working timezone (X-Timezone header; UTC when absent/invalid). Inclusive: the whole day counts, up to 23:59:59. | [optional] 
 **x_timezone** | **str**| IANA timezone name (e.g. Europe/Kyiv) used to emit all datetime instants as explicit-offset ISO-8601 and to interpret the date_from/date_to day window. Absent or invalid → UTC (…Z). | [optional] 
 **counterparty** | **str**| Counterparty account IDs separated by underscore; a row matches when its sender or its receiver account is any of them. Pieces that read as 0 (non-numeric text) are dropped without an error. | [optional] 
 **amount_from** | **str**| Min amount filter, inclusive (amount &gt;&#x3D; amount_from). Per-account: the leg facing the account; workspace-wide: either leg. | [optional] 
 **amount_to** | **str**| Max amount filter, inclusive (amount &lt;&#x3D; amount_to). Per-account: the leg facing the account; workspace-wide: either leg. | [optional] 
 **comment** | **str**| Case-insensitive substring match on the comment: a row passes when its comment contains this text. | [optional] 
 **label_ids** | **str**| Label IDs separated by underscore; a row matches when its label is any of them. Pieces that read as 0 (non-numeric text) are dropped without an error. | [optional] 
 **api** | **str**| API-source filter. &#39;only&#39; returns only API-created transactions (a key set and not imported); &#39;hide&#39; returns the rest (no key, or imported); omit or any other value returns all. | [optional] 
 **notes** | **str**| Note filter. &#39;all&#39; (default) returns notes and transactions; &#39;hide&#39; excludes notes; &#39;only&#39; returns notes only, and of the other filters only date_from and date_to then apply. | [optional] [default to all]
 **apikey** | **str**| Exact idempotency key. Returns every row holding this key (a key is unique per account, so rows with no account in common may share it), future-dated rows included; for a transaction through an intermediary account, its first leg. With account_id, only rows touching that account are searched, so the first leg of such a transaction is not found under its receiver account; to check whether an earlier write landed, omit account_id. Without account_id, an empty chunk means no row with this key is visible to the caller: a restricted role gets an empty chunk even for a key that create refuses with 409. An empty value is ignored; a non-string value answers 400. | [optional] 
 **with_total** | **bool**| Opt-in totalCount. When true (1/true), pagination.totalCount is the exact count of the full filtered set (identical across pages of the same filter). Default false → totalCount is null (COUNT(*) is skipped to keep cursor paging cheap on large tables). | [optional] [default to False]
 **needs_review** | **bool**| True (1) returns only transactions marked needs_review; false (0) only unmarked ones; omit for all. Ignored when notes&#x3D;only (only the date range applies there). Any other value answers 400. | [optional] 

### Return type

[**AccountTransactionsResponse**](AccountTransactionsResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Success |  -  |
**400** | Invalid parameters |  -  |
**422** | date_from is later than date_to, or label_ids / counterparty name an id that does not exist in this workspace. error and details name the field and the ids. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden — no access to workspace; or (per-account mode only) the role has no permission on account_id. Not raised in workspace-wide mode. |  -  |
**404** | Account not found (per-account mode only) |  -  |
**500** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **mutate_transactions**
> MutateTransactionsResponse mutate_transactions(mutate_transactions_request, x_orbuculum_change_set=x_orbuculum_change_set, x_timezone=x_timezone)

Unified transaction mutation endpoint

Single entry point for create/update/delete/duplicate/replace_account/set_date/mark_done/mark_undone/set_label. Validates the camelCase envelope, dispatches to the legacy transaction services, and returns a structured diff: drops (ids to remove), upserts (canonical rows with isOut), and inline cascade balanceUpdates. set_label re-labels the selected rows together with their chained (intermediary) partner leg and their commission rows; a group that fails the permission or account-limitation check is skipped as a whole. The optional `window` is response-shaping only — it never restricts what gets mutated. For id-based delete/duplicate, accountId may be omitted (account-less bulk mode): the response is flat — drops = all deleted ids, upserts carry no isOut, and balanceUpdates is omitted. An action `create` whose payload carries `apikey` also returns `possible_duplicates`, as `data.possible_duplicates` of /api/transaction/create, when there are any. An action `create` whose posting closes, fully or partly, the open difference of a balance assertion outside a reconciliation change set also returns `warnings`, as `data.warnings` of /api/transaction/create.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.mutate_transactions_request import MutateTransactionsRequest
from orbuculum_client.models.mutate_transactions_response import MutateTransactionsResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    mutate_transactions_request = orbuculum_client.MutateTransactionsRequest() # MutateTransactionsRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)
    x_timezone = 'Europe/Kyiv' # str | IANA timezone name (e.g. Europe/Kyiv). Upsert `dt` instants are emitted as explicit-offset ISO-8601 (matching the list endpoint) and the filter date_from/date_to day window is interpreted in this zone. Absent or invalid → UTC (…Z). (optional)

    try:
        # Unified transaction mutation endpoint
        api_response = api_instance.mutate_transactions(mutate_transactions_request, x_orbuculum_change_set=x_orbuculum_change_set, x_timezone=x_timezone)
        print("The response of TransactionApi->mutate_transactions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->mutate_transactions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **mutate_transactions_request** | [**MutateTransactionsRequest**](MutateTransactionsRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 
 **x_timezone** | **str**| IANA timezone name (e.g. Europe/Kyiv). Upsert &#x60;dt&#x60; instants are emitted as explicit-offset ISO-8601 (matching the list endpoint) and the filter date_from/date_to day window is interpreted in this zone. Absent or invalid → UTC (…Z). | [optional] 

### Return type

[**MutateTransactionsResponse**](MutateTransactionsResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Mutation diff envelope |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**405** | Method not allowed |  -  |
**409** | Conflict - duplicate apikey on create or update, or a keyless create refused as a possible duplicate (body carries duplicate_candidate) |  -  |
**422** | Unprocessable Entity - IB-row update, batch size exceeds limit (max 500), or other business-rule violation. At least one account-eligibility violation — a forbidden account direction (floor), an account_limitation row, or a sub-tab slot mismatch. &#x60;details[]&#x60; carries one item per violation, each with &#x60;reason&#x60; and &#x60;context&#x60;; all violations of a request are returned together. A permission failure that is the ONLY violation still returns 403, not 422. Sender and receiver (or an intermediary leg&#39;s two accounts) use the same currency but the amounts differ — &#x60;details[]&#x60; items &#x60;{field, message}&#x60; without &#x60;reason&#x60;. set_label: payload.projectId names no label in this workspace. An &#x60;update&#x60; payload is validated like POST /api/transaction/update — what that endpoint rejects answers &#x60;error: Validation failed&#x60; with &#x60;details[]&#x60; items &#x60;{field, message}&#x60; (among others a &#x60;dt&#x60; that is not ISO-8601, an amount whose absolute value is 10^18 or more, an array &#x60;comment&#x60;, a &#x60;leg1_*&#x60;/&#x60;leg2_*&#x60; slot that is not an object). |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_balance_invalid**
> SetBalanceInvalidResponse set_balance_invalid(set_balance_invalid_request)

Trigger balance recalculation for specified accounts

Marks account balances as invalid and triggers synchronous recalculation via stored procedure. Accepts up to 100 accounts per request.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.set_balance_invalid_request import SetBalanceInvalidRequest
from orbuculum_client.models.set_balance_invalid_response import SetBalanceInvalidResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    set_balance_invalid_request = orbuculum_client.SetBalanceInvalidRequest() # SetBalanceInvalidRequest | 

    try:
        # Trigger balance recalculation for specified accounts
        api_response = api_instance.set_balance_invalid(set_balance_invalid_request)
        print("The response of TransactionApi->set_balance_invalid:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->set_balance_invalid: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_balance_invalid_request** | [**SetBalanceInvalidRequest**](SetBalanceInvalidRequest.md)|  | 

### Return type

[**SetBalanceInvalidResponse**](SetBalanceInvalidResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Balances recalculated successfully |  -  |
**400** | Validation error |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**405** | Method not allowed |  -  |
**500** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_transaction_needs_review**
> SetTransactionNeedsReview200Response set_transaction_needs_review(set_transaction_needs_review_request, x_orbuculum_change_set=x_orbuculum_change_set)

Set or clear the needs_review mark of a transaction

True marks the transaction by hand (the mark survives closing its questions); false clears it (linked questions stay open). Requires edit permission on the transaction. With X-Orbuculum-Change-Set the mark is recorded in that change set, and undoing the set returns it to its value before the set; open questions are not changed by the undo. In a proposed set the mark is not stored. Without the header the mark is recorded in another change set, and an undo of a set that wrote this transaction is then refused with 409.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.set_transaction_needs_review200_response import SetTransactionNeedsReview200Response
from orbuculum_client.models.set_transaction_needs_review_request import SetTransactionNeedsReviewRequest
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    set_transaction_needs_review_request = orbuculum_client.SetTransactionNeedsReviewRequest() # SetTransactionNeedsReviewRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Set or clear the needs_review mark of a transaction
        api_response = api_instance.set_transaction_needs_review(set_transaction_needs_review_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of TransactionApi->set_transaction_needs_review:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->set_transaction_needs_review: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_transaction_needs_review_request** | [**SetTransactionNeedsReviewRequest**](SetTransactionNeedsReviewRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**SetTransactionNeedsReview200Response**](SetTransactionNeedsReview200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The mark as stored after the write |  -  |
**400** | Malformed JSON; transaction_id not a positive integer; needs_review missing or not a boolean; X-Orbuculum-Change-Set not a positive integer |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace, or no permission to edit the transaction |  -  |
**404** | Transaction or the change set named in X-Orbuculum-Change-Set not found |  -  |
**405** | Method not allowed |  -  |
**409** | The change set named in X-Orbuculum-Change-Set does not accept writes or is not open; the mark is unchanged |  -  |
**422** | Rejected by the ledger verifier: the request wrote into the open change set named in X-Orbuculum-Change-Set and an invariant failed over the transaction it marked or cleared (I7: a set opened outside the web interface may not change a transaction last written in it); the mark is unchanged. The body carries verification, as X-Orbuculum-Change-Set describes |  -  |
**500** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_transaction**
> UpdateTransaction200Response update_transaction(update_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set)

Update an existing transaction

Updates an existing transaction with new amount, description, or other details. Auto-calculation feature (XOR logic): if only one amount is updated, the other will be recalculated automatically using the exchange rate — or copied as-is when both accounts use the same currency. If both amounts are updated, no auto-calculation occurs. When the transaction is part of an intermediary pair (chained_id) OR when intermediary_account_id is provided, the update applies atomically to both legs in a single DB transaction.

Same-currency rule: when the sender and receiver accounts use the same currency the two amounts must be equal — no forex can exist. Updating only one amount copies it to the other side (no rate). Different amounts return 422 `Validation failed` with a `details[]` item `{field: "receiver_amount", message}`. With `commission_appliance: 0` the compared sender amount is `sender_amount` minus the included commission. For an intermediary pair the rule applies to each leg whose two accounts share a currency (`details[].field` `intermediary_amount` for leg 1, `receiver_amount` for leg 2). For an intermediary pair, a leg whose two accounts share a currency and that gets only one of its two amounts takes the other as a copy; a copy into `intermediary_amount` carries on into the neighbouring same-currency leg, and cross-currency legs keep the amounts as sent. An existing same-currency transaction whose stored amounts already differ can still be updated when the request leaves both amounts unchanged; any request that changes an amount, or that makes a pair same-currency, must result in equal amounts.

Single-amount semantic (cross-currency, XOR): updating EXACTLY ONE of `sender_amount` or `receiver_amount` makes the backend recompute the other side at the transaction-date exchange rate and reset forex to 0. Updating BOTH amounts stores them as factum and computes forex from the implied rate — two equal amounts on a cross-currency pair fabricate phantom forex.

Cleanup rule — to remove phantom forex from an existing cross-currency transaction, update ONLY `sender_amount` (the side anchored to the historical bank statement). The backend re-derives `receiver_amount` at the transaction-date rate and forex returns to 0 without moving the anchored sender side. Do NOT update only `receiver_amount` for cleanup: that re-derives and SHIFTS `sender_amount` off the historical statement (sender drift).

Optional list diff: send `list_scope: {accountId, filter, window}` — the list scope that `/api/transaction/mutate` takes — to receive a top-level `list_diff` next to `data`: the window diff `{drops, upserts, balanceUpdates, summary}` that `/api/transaction/mutate` returns for the same change. The write itself does not change. `list_diff` is absent on a dry-run preview, on any error, and when the diff could not be built after the write committed; reload the list when it is absent. An invalid `list_scope` returns 422 `Validation failed` with `details[].field` `list_scope.accountId`, `list_scope.filter` or `list_scope.window`, and nothing is written. Without `list_scope` (or with `list_scope: null`) the response is unchanged.

Rate fixed: when rate_fixed is keep_rate, keep_amount or refuse, a single-amount edit follows that mode instead of the exchange rate, and forex is not reset. Whenever the server recalculates an amount, data.recalculated names it, with the field, old and new values and the basis.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.update_transaction200_response import UpdateTransaction200Response
from orbuculum_client.models.update_transaction_request import UpdateTransactionRequest
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    update_transaction_request = orbuculum_client.UpdateTransactionRequest() # UpdateTransactionRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Update an existing transaction
        api_response = api_instance.update_transaction(update_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of TransactionApi->update_transaction:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->update_transaction: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_transaction_request** | [**UpdateTransactionRequest**](UpdateTransactionRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**UpdateTransaction200Response**](UpdateTransaction200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Transaction updated successfully (regular or intermediary atomic two-leg update) |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**404** | Not found — the transaction does not exist (&#x60;Transaction not found&#x60;), or a submitted account id does not exist in this workspace: &#x60;Sender account not found&#x60;, &#x60;Receiver account not found&#x60;, &#x60;Intermediary account not found&#x60; (chained rows), &#x60;Commission sender account not found&#x60;, &#x60;Commission receiver account not found&#x60;. |  -  |
**405** | Method not allowed |  -  |
**409** | Conflict — intermediary pair invariant broken (chained_id mismatch / account mismatch) |  -  |
**422** | Unprocessable entity — initial-balance transactions are read-only and cannot be modified; correct the opening balance with POST /api/account/update (&#x60;initial_balance&#x60;). At least one account-eligibility violation — a forbidden account direction (floor), an account_limitation row, or a sub-tab slot mismatch. &#x60;details[]&#x60; carries one item per violation, each with &#x60;reason&#x60; and &#x60;context&#x60;; all violations of a request are returned together. A permission failure that is the ONLY violation still returns 403, not 422. Sender and receiver (or an intermediary leg&#39;s two accounts) use the same currency but the amounts differ — &#x60;details[]&#x60; items &#x60;{field, message}&#x60; without &#x60;reason&#x60;. Also returned when a new commission&#39;s parent is a row synchronized from another workspace. Request-field validation answers &#x60;error: Validation failed&#x60; with &#x60;details[]&#x60; items &#x60;{field, message}&#x60; — among others an amount whose absolute value is 10^18 or more (&#x60;sender_amount&#x60;, &#x60;receiver_amount&#x60;, &#x60;intermediary_amount&#x60;, a commission slot&#39;s &#x60;sender_amount&#x60;/&#x60;receiver_amount&#x60;), and a field whose JSON type the request model cannot take (&#x60;&lt;Label&gt; has an invalid type.&#x60;), e.g. a &#x60;leg1_*&#x60;/&#x60;leg2_*&#x60; commission slot sent as a string (&#x60;&#39;&#39;&#x60; included), number or boolean, or an array for &#x60;intermediary_account_id&#x60;. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **upload_transaction_files**
> UploadFilesResponse upload_transaction_files(workspace_id, transaction_id, files)

Upload files to a transaction

Upload one or more files to a transaction. Files are sent as multipart/form-data. Maximum 20 files per request, 50MB per file, 50 files per transaction total.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.upload_files_response import UploadFilesResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    workspace_id = 56 # int | Workspace ID
    transaction_id = 56 # int | Transaction ID
    files = None # List[bytearray] | Files to upload (max 20)

    try:
        # Upload files to a transaction
        api_response = api_instance.upload_transaction_files(workspace_id, transaction_id, files)
        print("The response of TransactionApi->upload_transaction_files:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->upload_transaction_files: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **transaction_id** | **int**| Transaction ID | 
 **files** | **List[bytearray]**| Files to upload (max 20) | 

### Return type

[**UploadFilesResponse**](UploadFilesResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: multipart/form-data
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Files uploaded successfully |  -  |
**400** | Bad request - missing fields or no files |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - no manage access to transaction accounts |  -  |
**404** | Transaction not found |  -  |
**405** | Method not allowed |  -  |
**413** | File exceeds 50MB limit |  -  |
**422** | Validation error - file count or name/mime limits exceeded |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **verify_transaction_ledger**
> LedgerVerificationResponse verify_transaction_ledger(workspace_id, transaction_ids=transaction_ids, date_from=date_from, date_to=date_to, scope_account_ids=scope_account_ids, scope_transaction_ids=scope_transaction_ids, amount_tolerance=amount_tolerance, date_tolerance_days=date_tolerance_days)

Check ledger invariants (read-only)

Checks I2a (no exact duplicate by external id: apikey is DB-unique; import hash checked across imports), I2b (no fuzzy duplicate for rows without an external id), I4 (account-pair eligibility floor), I5 (declared scope), I8 (intermediary pair consistency; rule-mirror reference), I10 (structure changes in the window) over either a time window (date_from/date_to: created_at in window or an update/mass_update journal entry in it) or a list of transaction ids. Writes nothing. Requires a full-access role.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.ledger_verification_response import LedgerVerificationResponse
from orbuculum_client.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://orbuculum.app
# See configuration.py for a list of all supported configuration parameters.
configuration = orbuculum_client.Configuration(
    host = "https://orbuculum.app"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure Bearer authorization (JWT): bearerAuth
configuration = orbuculum_client.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with orbuculum_client.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = orbuculum_client.TransactionApi(api_client)
    workspace_id = 56 # int | 
    transaction_ids = [56] # List[int] | Id-list mode: the batch to check. Not combinable with date_from/date_to. (optional)
    date_from = '2013-10-20T19:20:30+01:00' # datetime | Window mode: window start, inclusive. ISO 8601 with or without an offset; read as UTC when there is no offset. (optional)
    date_to = '2013-10-20T19:20:30+01:00' # datetime | Window mode: window end, inclusive. (optional)
    scope_account_ids = [56] # List[int] | Declared scope accounts for I5. (optional)
    scope_transaction_ids = [56] # List[int] | Declared scope transaction ids for I5. (optional)
    amount_tolerance = '0' # str | I2b amount tolerance (non-negative decimal), applied to each amount in that amount's account currency. Default 0. (optional)
    date_tolerance_days = 0 # int | I2b date tolerance in calendar days. Default 0. (optional)

    try:
        # Check ledger invariants (read-only)
        api_response = api_instance.verify_transaction_ledger(workspace_id, transaction_ids=transaction_ids, date_from=date_from, date_to=date_to, scope_account_ids=scope_account_ids, scope_transaction_ids=scope_transaction_ids, amount_tolerance=amount_tolerance, date_tolerance_days=date_tolerance_days)
        print("The response of TransactionApi->verify_transaction_ledger:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling TransactionApi->verify_transaction_ledger: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**|  | 
 **transaction_ids** | [**List[int]**](int.md)| Id-list mode: the batch to check. Not combinable with date_from/date_to. | [optional] 
 **date_from** | **datetime**| Window mode: window start, inclusive. ISO 8601 with or without an offset; read as UTC when there is no offset. | [optional] 
 **date_to** | **datetime**| Window mode: window end, inclusive. | [optional] 
 **scope_account_ids** | [**List[int]**](int.md)| Declared scope accounts for I5. | [optional] 
 **scope_transaction_ids** | [**List[int]**](int.md)| Declared scope transaction ids for I5. | [optional] 
 **amount_tolerance** | **str**| I2b amount tolerance (non-negative decimal), applied to each amount in that amount&#39;s account currency. Default 0. | [optional] 
 **date_tolerance_days** | **int**| I2b date tolerance in calendar days. Default 0. | [optional] 

### Return type

[**LedgerVerificationResponse**](LedgerVerificationResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Verification result |  -  |
**400** | Validation error: mode, dates, id lists or tolerances |  -  |
**422** | date_from is later than date_to. Equal dates are a valid range; details name both fields. |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - no workspace access, or the role is not full-access |  -  |
**404** | Workspace not found, or transaction_ids not found in this workspace |  -  |
**500** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

