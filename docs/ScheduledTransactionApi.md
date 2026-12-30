# orbuculum_client.ScheduledTransactionApi

All URIs are relative to *https://orbuculum.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**create_scheduled_transaction**](ScheduledTransactionApi.md#create_scheduled_transaction) | **POST** /api/scheduled-transaction/create | Create a new scheduled transaction
[**delete_scheduled_transaction**](ScheduledTransactionApi.md#delete_scheduled_transaction) | **POST** /api/scheduled-transaction/delete | Delete a scheduled transaction
[**get_scheduled_transaction**](ScheduledTransactionApi.md#get_scheduled_transaction) | **GET** /api/scheduled-transaction/get | Get scheduled transaction(s)
[**get_scheduled_transaction_edited_occurrences**](ScheduledTransactionApi.md#get_scheduled_transaction_edited_occurrences) | **GET** /api/scheduled-transaction/edited-occurrences | List the hand-edited occurrences a series update would keep
[**get_scheduled_transaction_occurrences**](ScheduledTransactionApi.md#get_scheduled_transaction_occurrences) | **GET** /api/scheduled-transaction/occurrences | List when each recent occurrence of a series was planned and when it happened
[**update_scheduled_transaction**](ScheduledTransactionApi.md#update_scheduled_transaction) | **POST** /api/scheduled-transaction/update | Update a scheduled transaction


# **create_scheduled_transaction**
> CreateScheduledTransaction200Response create_scheduled_transaction(create_scheduled_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set, x_timezone=x_timezone)

Create a new scheduled transaction

Creates a new scheduled/recurring transaction with specified schedule type and parameters. With dry_run=true it runs every check of a real create and returns the computed schedule without writing anything. A scheduled transaction is a rule, not a transaction: the rows it generates are ordinary transactions marked is_recurrent: true, and only those rows count in balances, each from its own date.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.create_scheduled_transaction200_response import CreateScheduledTransaction200Response
from orbuculum_client.models.create_scheduled_transaction_request import CreateScheduledTransactionRequest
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
    api_instance = orbuculum_client.ScheduledTransactionApi(api_client)
    create_scheduled_transaction_request = orbuculum_client.CreateScheduledTransactionRequest() # CreateScheduledTransactionRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)
    x_timezone = 'Europe/Kyiv' # str | IANA timezone name (e.g. Europe/Kyiv) used to emit the response `dt` as explicit-offset ISO-8601. Absent or invalid → UTC (…Z). (optional)

    try:
        # Create a new scheduled transaction
        api_response = api_instance.create_scheduled_transaction(create_scheduled_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set, x_timezone=x_timezone)
        print("The response of ScheduledTransactionApi->create_scheduled_transaction:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScheduledTransactionApi->create_scheduled_transaction: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_scheduled_transaction_request** | [**CreateScheduledTransactionRequest**](CreateScheduledTransactionRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 
 **x_timezone** | **str**| IANA timezone name (e.g. Europe/Kyiv) used to emit the response &#x60;dt&#x60; as explicit-offset ISO-8601. Absent or invalid → UTC (…Z). | [optional] 

### Return type

[**CreateScheduledTransaction200Response**](CreateScheduledTransaction200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Scheduled transaction created; or, when dry_run&#x3D;true, a preview of the schedule it would create (nothing written). data.id exists only on a create; data.preview/dates/count only on a preview. |  -  |
**400** | Bad request - validation failed (including a non-boolean dry_run) |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient 3-way label permission (PLP must grant can_manage&#x3D;true on (role, sender, label) AND (role, receiver, label)) |  -  |
**404** | A submitted account does not exist in this workspace — &#x60;error&#x60; names which one: \&quot;Sender account not found\&quot;, \&quot;Receiver account not found\&quot;, \&quot;Intermediary account not found\&quot;, \&quot;Commission sending account not found\&quot;, \&quot;Receiver commission sending account not found\&quot; or \&quot;Receiver commission receiving account not found\&quot;. Checked before eligibility and permission, also on dry_run; nothing is saved. |  -  |
**405** | Method not allowed |  -  |
**422** | Validation failed. At least one account-eligibility violation — a forbidden account direction (floor), an account_limitation row, or a sub-tab slot mismatch. &#x60;details[]&#x60; carries one item per violation, each with &#x60;reason&#x60; and &#x60;context&#x60;; all violations of a request are returned together. A permission failure that is the ONLY violation still returns 403, not 422. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_scheduled_transaction**
> DeleteScheduledTransaction200Response delete_scheduled_transaction(delete_scheduled_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set)

Delete a scheduled transaction

Deletes a scheduled transaction with support for three delete types: ENTIRE (1), SINGLE (2), THIS_AND_FUTURE (3)

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.delete_scheduled_transaction200_response import DeleteScheduledTransaction200Response
from orbuculum_client.models.delete_scheduled_transaction_request import DeleteScheduledTransactionRequest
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
    api_instance = orbuculum_client.ScheduledTransactionApi(api_client)
    delete_scheduled_transaction_request = orbuculum_client.DeleteScheduledTransactionRequest() # DeleteScheduledTransactionRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Delete a scheduled transaction
        api_response = api_instance.delete_scheduled_transaction(delete_scheduled_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of ScheduledTransactionApi->delete_scheduled_transaction:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScheduledTransactionApi->delete_scheduled_transaction: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_scheduled_transaction_request** | [**DeleteScheduledTransactionRequest**](DeleteScheduledTransactionRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**DeleteScheduledTransaction200Response**](DeleteScheduledTransaction200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Scheduled transaction deleted successfully |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient 3-way label permission (PLP must grant can_manage&#x3D;true on (role, sender, label) AND (role, receiver, label)) |  -  |
**404** | Scheduled transaction not found |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_scheduled_transaction**
> MatchingListKeywordPatterns200Response get_scheduled_transaction(workspace_id, id=id, account_id=account_id, enabled=enabled, x_timezone=x_timezone)

Get scheduled transaction(s)

Retrieves a single scheduled transaction by ID, or a list filtered by account and/or enabled status

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.matching_list_keyword_patterns200_response import MatchingListKeywordPatterns200Response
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
    api_instance = orbuculum_client.ScheduledTransactionApi(api_client)
    workspace_id = 1 # int | Workspace ID
    id = 42 # int | Scheduled transaction ID (returns single record if provided) (optional)
    account_id = 1 # int | Filter by account ID (sender or receiver) (optional)
    enabled = 'true' # str | Filter by enabled status (true/false) (optional)
    x_timezone = 'Europe/Kyiv' # str | IANA timezone name (e.g. Europe/Kyiv) used to emit each schedule's `dt` as explicit-offset ISO-8601. Absent or invalid → UTC (…Z). (optional)

    try:
        # Get scheduled transaction(s)
        api_response = api_instance.get_scheduled_transaction(workspace_id, id=id, account_id=account_id, enabled=enabled, x_timezone=x_timezone)
        print("The response of ScheduledTransactionApi->get_scheduled_transaction:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScheduledTransactionApi->get_scheduled_transaction: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **id** | **int**| Scheduled transaction ID (returns single record if provided) | [optional] 
 **account_id** | **int**| Filter by account ID (sender or receiver) | [optional] 
 **enabled** | **str**| Filter by enabled status (true/false) | [optional] 
 **x_timezone** | **str**| IANA timezone name (e.g. Europe/Kyiv) used to emit each schedule&#39;s &#x60;dt&#x60; as explicit-offset ISO-8601. Absent or invalid → UTC (…Z). | [optional] 

### Return type

[**MatchingListKeywordPatterns200Response**](MatchingListKeywordPatterns200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Scheduled transaction(s) retrieved successfully |  -  |
**400** | Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient 3-way label permission (PLP must grant view-or-manage on (role, sender, label) AND (role, receiver, label)) |  -  |
**404** | Scheduled transaction not found |  -  |
**422** | List mode — account_id names no account of this workspace (error and details name the id) |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_scheduled_transaction_edited_occurrences**
> ScheduledTransactionEditedOccurrencesResponse get_scheduled_transaction_edited_occurrences(workspace_id, id, edit_type, trx_id=trx_id)

List the hand-edited occurrences a series update would keep

Read-only. The occurrences that POST /api/scheduled-transaction/update with the same edit_type (and trx_id) and override=false keeps because they were edited or moved one by one; override=true overwrites them. edit_type 1 covers the whole series, 3 the occurrences from the local day of trx_id on, in the series' stored timezone. One id per occurrence (its main row); count 0 means there is nothing to ask.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.scheduled_transaction_edited_occurrences_response import ScheduledTransactionEditedOccurrencesResponse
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
    api_instance = orbuculum_client.ScheduledTransactionApi(api_client)
    workspace_id = 1 # int | Workspace ID
    id = 42 # int | Scheduled transaction (series) ID
    edit_type = 1 # int | Scope of the planned update: 1=ALL, 3=THIS_AND_FUTURE
    trx_id = 101 # int | The occurrence being edited; required when edit_type=3 (optional)

    try:
        # List the hand-edited occurrences a series update would keep
        api_response = api_instance.get_scheduled_transaction_edited_occurrences(workspace_id, id, edit_type, trx_id=trx_id)
        print("The response of ScheduledTransactionApi->get_scheduled_transaction_edited_occurrences:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScheduledTransactionApi->get_scheduled_transaction_edited_occurrences: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **id** | **int**| Scheduled transaction (series) ID | 
 **edit_type** | **int**| Scope of the planned update: 1&#x3D;ALL, 3&#x3D;THIS_AND_FUTURE | 
 **trx_id** | **int**| The occurrence being edited; required when edit_type&#x3D;3 | [optional] 

### Return type

[**ScheduledTransactionEditedOccurrencesResponse**](ScheduledTransactionEditedOccurrencesResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Hand-edited occurrences in the scope of the planned update |  -  |
**400** | Bad request - missing or invalid id, edit_type or trx_id |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient 3-way label permission (PLP must grant view-or-manage on (role, sender, label) AND (role, receiver, label)) |  -  |
**404** | Scheduled transaction not found |  -  |
**422** | trx_id is not an occurrence of this schedule |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_scheduled_transaction_occurrences**
> ScheduledTransactionOccurrencesResponse get_scheduled_transaction_occurrences(workspace_id, scheduled_transaction_id=scheduled_transaction_id, limit=limit, x_timezone=x_timezone)

List when each recent occurrence of a series was planned and when it happened

Read-only. For each scheduled transaction (series) the role may see, or for the one named by scheduled_transaction_id, its latest occurrences planned at or before now, newest planned first, at most limit per series: the planned moment, the transaction's date now, done, the moment a person or a client confirmed it, and whether it was written already confirmed by the series. The answer states facts and computes no lateness: a client takes date when the person moved the date, and confirmed_at when the occurrence was only ticked. Occurrences whose planned moment is unknown (rows written before API 0.249.0 whose date may have been moved) are not listed. Rights are those of GET /api/scheduled-transaction/get: without scheduled_transaction_id the series the role may not see are left out; with it, such a series answers 403.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.scheduled_transaction_occurrences_response import ScheduledTransactionOccurrencesResponse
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
    api_instance = orbuculum_client.ScheduledTransactionApi(api_client)
    workspace_id = 1 # int | Workspace ID
    scheduled_transaction_id = 42 # int | Scheduled transaction (series) ID; without it, every series the role may see (optional)
    limit = 6 # int | How many latest occurrences per series (1 to 24) (optional) (default to 6)
    x_timezone = 'Europe/Kyiv' # str | IANA timezone name (e.g. Europe/Kyiv) used to emit planned_date and date as explicit-offset ISO-8601. Absent or invalid → UTC (…Z). (optional)

    try:
        # List when each recent occurrence of a series was planned and when it happened
        api_response = api_instance.get_scheduled_transaction_occurrences(workspace_id, scheduled_transaction_id=scheduled_transaction_id, limit=limit, x_timezone=x_timezone)
        print("The response of ScheduledTransactionApi->get_scheduled_transaction_occurrences:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScheduledTransactionApi->get_scheduled_transaction_occurrences: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **scheduled_transaction_id** | **int**| Scheduled transaction (series) ID; without it, every series the role may see | [optional] 
 **limit** | **int**| How many latest occurrences per series (1 to 24) | [optional] [default to 6]
 **x_timezone** | **str**| IANA timezone name (e.g. Europe/Kyiv) used to emit planned_date and date as explicit-offset ISO-8601. Absent or invalid → UTC (…Z). | [optional] 

### Return type

[**ScheduledTransactionOccurrencesResponse**](ScheduledTransactionOccurrencesResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The latest occurrences of each series |  -  |
**400** | Bad request - missing workspace_id, scheduled_transaction_id not a positive integer, or limit not an integer from 1 to 24 |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - not a member of the workspace, or insufficient 3-way label permission on the named series (PLP must grant view-or-manage on (role, sender, label) AND (role, receiver, label)) |  -  |
**404** | Scheduled transaction not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_scheduled_transaction**
> UpdateScheduledTransaction200Response update_scheduled_transaction(update_scheduled_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set, x_timezone=x_timezone)

Update a scheduled transaction

Updates a scheduled transaction with support for three edit types: ALL (1), SINGLE (2), THIS_AND_FUTURE (3). THIS_AND_FUTURE splits the series. With trx_id the split point is that occurrence's date (the series' first occurrence behaves as ALL), and fields you omit keep the schedule's current values, as with ALL. Without trx_id the split point is dt, which must fall on a day after the series start, and the new series is built from the request fields alone. Occurrences dated before the split point are never changed.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.update_scheduled_transaction200_response import UpdateScheduledTransaction200Response
from orbuculum_client.models.update_scheduled_transaction_request import UpdateScheduledTransactionRequest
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
    api_instance = orbuculum_client.ScheduledTransactionApi(api_client)
    update_scheduled_transaction_request = orbuculum_client.UpdateScheduledTransactionRequest() # UpdateScheduledTransactionRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)
    x_timezone = 'Europe/Kyiv' # str | IANA timezone name (e.g. Europe/Kyiv) used to emit the response `dt` as explicit-offset ISO-8601. Absent or invalid → UTC (…Z). (optional)

    try:
        # Update a scheduled transaction
        api_response = api_instance.update_scheduled_transaction(update_scheduled_transaction_request, x_orbuculum_change_set=x_orbuculum_change_set, x_timezone=x_timezone)
        print("The response of ScheduledTransactionApi->update_scheduled_transaction:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ScheduledTransactionApi->update_scheduled_transaction: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_scheduled_transaction_request** | [**UpdateScheduledTransactionRequest**](UpdateScheduledTransactionRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 
 **x_timezone** | **str**| IANA timezone name (e.g. Europe/Kyiv) used to emit the response &#x60;dt&#x60; as explicit-offset ISO-8601. Absent or invalid → UTC (…Z). | [optional] 

### Return type

[**UpdateScheduledTransaction200Response**](UpdateScheduledTransaction200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Scheduled transaction updated successfully |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient 3-way label permission (PLP must grant can_manage&#x3D;true on (role, sender, label) AND (role, receiver, label)) |  -  |
**404** | Scheduled transaction not found; or a submitted account does not exist in this workspace — &#x60;error&#x60; names which one, as on create. Only the account fields the request carries are checked. |  -  |
**405** | Method not allowed |  -  |
**422** | Validation failed. At least one account-eligibility violation — a forbidden account direction (floor), an account_limitation row, or a sub-tab slot mismatch. &#x60;details[]&#x60; carries one item per violation, each with &#x60;reason&#x60; and &#x60;context&#x60;; all violations of a request are returned together. A permission failure that is the ONLY violation still returns 403, not 422. Also returned for edit_type&#x3D;3 when trx_id is not an occurrence of this schedule, or when trx_id is absent and dt is absent or not on a day after the series start. |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

