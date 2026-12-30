# orbuculum_client.AccountApi

All URIs are relative to *https://orbuculum.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**activate_account**](AccountApi.md#activate_account) | **POST** /api/account/activate | Activate an existing account
[**confirm_account_balances**](AccountApi.md#confirm_account_balances) | **POST** /api/account/confirm-balances | Confirm the balances of several accounts
[**create_account**](AccountApi.md#create_account) | **POST** /api/account/create | Create a new account
[**delete_account**](AccountApi.md#delete_account) | **POST** /api/account/delete | Delete an existing account
[**get_account**](AccountApi.md#get_account) | **GET** /api/account/get | Get account details
[**get_account_balance**](AccountApi.md#get_account_balance) | **GET** /api/account/balance | Get account balance at a specific date
[**get_account_context**](AccountApi.md#get_account_context) | **GET** /api/account/context | Get account form context data
[**get_menu_config**](AccountApi.md#get_menu_config) | **GET** /api/account/get-menu-config | Get sidebar menu configuration
[**save_account_sorting**](AccountApi.md#save_account_sorting) | **POST** /api/account/save-sorting | Save account sorting preference
[**search_accounts**](AccountApi.md#search_accounts) | **GET** /api/account/search | Search accounts in workspace
[**update_account**](AccountApi.md#update_account) | **POST** /api/account/update | Update an existing account


# **activate_account**
> SuccessResponse activate_account(id, activate_account_request, x_orbuculum_change_set=x_orbuculum_change_set)

Activate an existing account

Activates a previously deactivated account, making it available for transactions

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.activate_account_request import ActivateAccountRequest
from orbuculum_client.models.success_response import SuccessResponse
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
    api_instance = orbuculum_client.AccountApi(api_client)
    id = 1 # int | Account ID to activate
    activate_account_request = orbuculum_client.ActivateAccountRequest() # ActivateAccountRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Activate an existing account
        api_response = api_instance.activate_account(id, activate_account_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of AccountApi->activate_account:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->activate_account: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **int**| Account ID to activate | 
 **activate_account_request** | [**ActivateAccountRequest**](ActivateAccountRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**SuccessResponse**](SuccessResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Account activated successfully |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace: not a member, or a client connection token whose scope excludes it |  -  |
**404** | Resource not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **confirm_account_balances**
> ConfirmBalancesResponse confirm_account_balances(confirm_balances_request, x_orbuculum_change_set=x_orbuculum_change_set)

Confirm the balances of several accounts

Takes 1 to 200 rows; each row's balance is the number the person saw, a decimal string in the account's currency. It is compared with the account's current balance, the balance of GET /api/account/get (an account with no transactions counts as 0), at the precision of the account's currency. Each row answers one status: confirmed (equal: the account is marked as confirmed now by the caller), balance_changed (different: nothing is written; balance carries the current balance), not_available (the account does not exist, is not visible to the role, or its balance is hidden for the role: one and the same answer in all three cases, nothing written) or forbidden (visible, but a system account or one the role may not manage, i.e. may not post a balance note on: nothing written). One row's outcome does not stop the others; the items answer in request order. A confirmation is a mark on the account (balance_confirmed_at, balance_confirmed_amount, balance_confirmed_by): it writes no transaction, note or adjustment, and changes no balance, no reconciled_up_to and no ts (the last used account does not move). A new confirmation replaces the previous one. A body of the wrong shape, 0 rows, more than 200 rows, a repeated account or a balance that is not a decimal string answer 422, and nothing is written. A body that is not JSON cannot carry workspace_id, so it answers 400.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.confirm_balances_request import ConfirmBalancesRequest
from orbuculum_client.models.confirm_balances_response import ConfirmBalancesResponse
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
    api_instance = orbuculum_client.AccountApi(api_client)
    confirm_balances_request = orbuculum_client.ConfirmBalancesRequest() # ConfirmBalancesRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Confirm the balances of several accounts
        api_response = api_instance.confirm_account_balances(confirm_balances_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of AccountApi->confirm_account_balances:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->confirm_account_balances: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **confirm_balances_request** | [**ConfirmBalancesRequest**](ConfirmBalancesRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**ConfirmBalancesResponse**](ConfirmBalancesResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One outcome per row, in request order |  -  |
**400** | Missing workspace_id or invalid X-Orbuculum-Change-Set header |  -  |
**401** | Unauthorized |  -  |
**403** | No access to the workspace |  -  |
**405** | Method not allowed |  -  |
**422** | Validation failed: a body of the wrong shape, 0 or more than 200 rows, a repeated account_id, or a balance that is not a decimal string; details name the row index. Nothing is written. |  -  |
**500** | Internal server error; nothing is written |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_account**
> AccountCreatedResponse create_account(create_account_request, x_orbuculum_change_set=x_orbuculum_change_set)

Create a new account

Creates a new account for a specific project and entity with optional currency and commission settings Name rule: name, entity_id (category) and currency_id are unique together, an empty name included; a duplicate answers 422, a concurrent request that loses the race answers 409.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.account_created_response import AccountCreatedResponse
from orbuculum_client.models.create_account_request import CreateAccountRequest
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
    api_instance = orbuculum_client.AccountApi(api_client)
    create_account_request = orbuculum_client.CreateAccountRequest() # CreateAccountRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Create a new account
        api_response = api_instance.create_account(create_account_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of AccountApi->create_account:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->create_account: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_account_request** | [**CreateAccountRequest**](CreateAccountRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**AccountCreatedResponse**](AccountCreatedResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Account created successfully |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**405** | Method not allowed |  -  |
**409** | Conflict — a concurrent request created an account with the same name and currency in this category (unique constraint violation). Single-request duplicates are reported as 422. |  -  |
**422** | Validation failed — an account with this name and currency already exists in this category (name may be empty), or system-row constraint: cannot create an account under a system entity; or the new-account type rule: details[].field &#x3D; entity_id when the entity is legacy-typed (PoL, cash-flow-only 5/8) and takes no new account, details[].field &#x3D; type when the posted type is legacy (0, 5, 6, 7, 8), not an integer, or not allowed under the entity&#39;s type. Also: kind not null and not one of debt, asset, or a non-null kind on an account whose (resulting) type is not 1 (details[].field &#x3D; kind). |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_account**
> AccountDeletedResponse delete_account(delete_account_request, x_orbuculum_change_set=x_orbuculum_change_set)

Delete an existing account

Deletes an existing account from the system. This action cannot be undone.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.account_deleted_response import AccountDeletedResponse
from orbuculum_client.models.delete_account_request import DeleteAccountRequest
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
    api_instance = orbuculum_client.AccountApi(api_client)
    delete_account_request = orbuculum_client.DeleteAccountRequest() # DeleteAccountRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Delete an existing account
        api_response = api_instance.delete_account(delete_account_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of AccountApi->delete_account:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->delete_account: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_account_request** | [**DeleteAccountRequest**](DeleteAccountRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**AccountDeletedResponse**](AccountDeletedResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Account deleted successfully |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace: not a member, or a client connection token whose scope excludes it |  -  |
**404** | Resource not found |  -  |
**422** | System-row constraint: cannot delete a system account or account in a system entity |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_account**
> GetAccountResponse get_account(workspace_id, id=id, entity_id=entity_id)

Get account details

Without `id`: data is the array of the accounts visible to the caller, archived (hidden) accounts excluded, narrowed to one category by `entity_id`; an empty array when none is visible. With `id`: data is that one account object, archived included. Each `balance` counts every transaction dated at or before now and `done` plays no part: an unconfirmed recurring occurrence whose date has passed (schedule_status overdue in the transaction feed) already counts, a pending one does not yet. Requires JWT authentication.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.get_account_response import GetAccountResponse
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
    api_instance = orbuculum_client.AccountApi(api_client)
    workspace_id = 1 # int | Workspace ID
    id = 1 # int | Account ID. Omit it to get the list of accounts (data is then an array, archived accounts excluded). (optional)
    entity_id = 1 # int | Entity ID (optional, to get all accounts for specific entity) (optional)

    try:
        # Get account details
        api_response = api_instance.get_account(workspace_id, id=id, entity_id=entity_id)
        print("The response of AccountApi->get_account:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->get_account: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **id** | **int**| Account ID. Omit it to get the list of accounts (data is then an array, archived accounts excluded). | [optional] 
 **entity_id** | **int**| Entity ID (optional, to get all accounts for specific entity) | [optional] 

### Return type

[**GetAccountResponse**](GetAccountResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Account details retrieved successfully |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**404** | Resource not found |  -  |
**422** | List mode — entity_id names no entity of this workspace (error and details name the id) |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_account_balance**
> GetAccountBalanceResponse get_account_balance(workspace_id, account_id=account_id, id=id, var_date=var_date, trx_id=trx_id)

Get account balance at a specific date

Returns the balance of an account at a given date/time. Optionally excludes a specific transaction from the calculation (used for 'balance before this transaction' in edit forms). The balance counts every transaction dated at or before `date` and `done` plays no part: an unconfirmed recurring occurrence whose date has passed (schedule_status overdue) already counts, a pending one does not yet; data.unconfirmed_amount shows the unconfirmed part.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.get_account_balance_response import GetAccountBalanceResponse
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
    api_instance = orbuculum_client.AccountApi(api_client)
    workspace_id = 1 # int | Workspace ID
    account_id = 10 # int | Account ID. Required unless id is sent; when both are sent they must be equal, otherwise 400. (optional)
    id = 10 # int | Alias of account_id. Send account_id or id; when both are sent they must be equal, otherwise 400. (optional)
    var_date = '2013-10-20T19:20:30+01:00' # datetime | Date/time for balance calculation (ISO 8601). Defaults to current time. (optional)
    trx_id = 100 # int | Transaction ID to exclude from balance calculation: the balance just before this transaction in (dt, id) order, the transaction itself excluded (optional)

    try:
        # Get account balance at a specific date
        api_response = api_instance.get_account_balance(workspace_id, account_id=account_id, id=id, var_date=var_date, trx_id=trx_id)
        print("The response of AccountApi->get_account_balance:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->get_account_balance: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **account_id** | **int**| Account ID. Required unless id is sent; when both are sent they must be equal, otherwise 400. | [optional] 
 **id** | **int**| Alias of account_id. Send account_id or id; when both are sent they must be equal, otherwise 400. | [optional] 
 **var_date** | **datetime**| Date/time for balance calculation (ISO 8601). Defaults to current time. | [optional] 
 **trx_id** | **int**| Transaction ID to exclude from balance calculation: the balance just before this transaction in (dt, id) order, the transaction itself excluded | [optional] 

### Return type

[**GetAccountBalanceResponse**](GetAccountBalanceResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Account balance retrieved successfully |  -  |
**400** | Invalid request parameters (account_id/id missing, conflicting or not an integer; invalid date) |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Account not found |  -  |
**500** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_account_context**
> AccountContextResponse get_account_context(workspace_id, entity_id=entity_id, id=id)

Get account form context data

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.account_context_response import AccountContextResponse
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
    api_instance = orbuculum_client.AccountApi(api_client)
    workspace_id = 1 # int | 
    entity_id = 5 # int |  (optional)
    id = 42 # int |  (optional)

    try:
        # Get account form context data
        api_response = api_instance.get_account_context(workspace_id, entity_id=entity_id, id=id)
        print("The response of AccountApi->get_account_context:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->get_account_context: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**|  | 
 **entity_id** | **int**|  | [optional] 
 **id** | **int**|  | [optional] 

### Return type

[**AccountContextResponse**](AccountContextResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Account context data |  -  |
**400** | Bad request |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden |  -  |
**404** | Not found |  -  |
**500** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_menu_config**
> GetMenuConfig200Response get_menu_config(workspace_id, hidden=hidden, account_id=account_id, label_ids=label_ids)

Get sidebar menu configuration

Returns category/entity/account tree for sidebar navigation with balances, permissions, and sorting preferences

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.get_menu_config200_response import GetMenuConfig200Response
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
    api_instance = orbuculum_client.AccountApi(api_client)
    workspace_id = 1 # int | Workspace ID
    hidden = False # bool | Show archived entities/accounts (true/false; 1/0 also accepted; default false) (optional) (default to False)
    account_id = 1 # int | Currently selected account ID (optional)
    label_ids = '1,2,3' # str | Filter by label IDs (comma-separated) (optional)

    try:
        # Get sidebar menu configuration
        api_response = api_instance.get_menu_config(workspace_id, hidden=hidden, account_id=account_id, label_ids=label_ids)
        print("The response of AccountApi->get_menu_config:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->get_menu_config: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **hidden** | **bool**| Show archived entities/accounts (true/false; 1/0 also accepted; default false) | [optional] [default to False]
 **account_id** | **int**| Currently selected account ID | [optional] 
 **label_ids** | **str**| Filter by label IDs (comma-separated) | [optional] 

### Return type

[**GetMenuConfig200Response**](GetMenuConfig200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Menu configuration retrieved successfully |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **save_account_sorting**
> SuccessResponse save_account_sorting(save_sorting_request)

Save account sorting preference

Persists the user's account sorting preference for a specific entity/category

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.save_sorting_request import SaveSortingRequest
from orbuculum_client.models.success_response import SuccessResponse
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
    api_instance = orbuculum_client.AccountApi(api_client)
    save_sorting_request = orbuculum_client.SaveSortingRequest() # SaveSortingRequest | 

    try:
        # Save account sorting preference
        api_response = api_instance.save_account_sorting(save_sorting_request)
        print("The response of AccountApi->save_account_sorting:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->save_account_sorting: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **save_sorting_request** | [**SaveSortingRequest**](SaveSortingRequest.md)|  | 

### Return type

[**SuccessResponse**](SuccessResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Sorting preference saved successfully |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace: not a member, or a client connection token whose scope excludes it |  -  |
**404** | Resource not found |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **search_accounts**
> SearchAccounts200Response search_accounts(workspace_id, q=q, type=type, entity_id=entity_id, limit=limit)

Search accounts in workspace

Searches accounts by name (ILIKE), type, and entity_id with permission-aware filtering. Returns matching accounts with currency details. Used by MCP, chatbots, and UI autocomplete. Returns at most `limit` rows (default 20, max 100) in no guaranteed order, with no paging (no offset or cursor); data.total counts the returned rows, not all matches.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.search_accounts200_response import SearchAccounts200Response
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
    api_instance = orbuculum_client.AccountApi(api_client)
    workspace_id = 1 # int | Workspace ID
    q = 'cash' # str | Search query string for account name (ILIKE). Empty or omitted = no name filter. (optional)
    type = 2 # int | Account type filter. Omit = no type filter. Use type=0 to filter P&L accounts (where type IS NULL in DB). (optional)
    entity_id = 5 # int | Entity ID filter. Omit = no entity filter. (optional)
    limit = 20 # int | Maximum number of results to return (default 20, max 100) (optional)

    try:
        # Search accounts in workspace
        api_response = api_instance.search_accounts(workspace_id, q=q, type=type, entity_id=entity_id, limit=limit)
        print("The response of AccountApi->search_accounts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->search_accounts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **q** | **str**| Search query string for account name (ILIKE). Empty or omitted &#x3D; no name filter. | [optional] 
 **type** | **int**| Account type filter. Omit &#x3D; no type filter. Use type&#x3D;0 to filter P&amp;L accounts (where type IS NULL in DB). | [optional] 
 **entity_id** | **int**| Entity ID filter. Omit &#x3D; no entity filter. | [optional] 
 **limit** | **int**| Maximum number of results to return (default 20, max 100) | [optional] 

### Return type

[**SearchAccounts200Response**](SearchAccounts200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Search results returned successfully |  -  |
**400** | Bad request - validation failed |  -  |
**422** | entity_id names no entity of this workspace (error and details name the id) |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_account**
> AccountUpdatedResponse update_account(update_account_request, x_orbuculum_change_set=x_orbuculum_change_set)

Update an existing account

Updates an existing account with new information such as name, currency, commission settings Name rule: name, entity_id (category) and currency_id are unique together, an empty name included; a duplicate answers 422, a concurrent request that loses the race answers 409.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.account_updated_response import AccountUpdatedResponse
from orbuculum_client.models.update_account_request import UpdateAccountRequest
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
    api_instance = orbuculum_client.AccountApi(api_client)
    update_account_request = orbuculum_client.UpdateAccountRequest() # UpdateAccountRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Update an existing account
        api_response = api_instance.update_account(update_account_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of AccountApi->update_account:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->update_account: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_account_request** | [**UpdateAccountRequest**](UpdateAccountRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**AccountUpdatedResponse**](AccountUpdatedResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Account updated successfully |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**404** | Account not found |  -  |
**405** | Method not allowed |  -  |
**409** | Conflict — currency change blocked by existing transactions, or a concurrent request created a conflicting name and currency in this category (unique constraint violation). Single-request duplicates are reported as 422. |  -  |
**422** | Validation failed — an account with this name and currency already exists in this category (name may be empty), or system-row constraint: cannot modify a system account or account in a system entity. Also: kind not null and not one of debt, asset, or a non-null kind on an account whose (resulting) type is not 1 (details[].field &#x3D; kind). |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

