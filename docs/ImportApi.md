# orbuculum_client.ImportApi

All URIs are relative to *https://orbuculum.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**cancel_import**](ImportApi.md#cancel_import) | **POST** /api/import/cancel | Cancel import
[**create_import**](ImportApi.md#create_import) | **POST** /api/import/create | Execute import
[**delete_etherscan_key**](ImportApi.md#delete_etherscan_key) | **POST** /api/import/delete-etherscan-key | Delete the workspace&#39;s stored Etherscan API key
[**get_etherscan_key_status**](ImportApi.md#get_etherscan_key_status) | **GET** /api/import/get-etherscan-key-status | Whether the workspace has a stored Etherscan API key
[**get_import_form**](ImportApi.md#get_import_form) | **GET** /api/import/get-form | Get import form configuration
[**preview_import**](ImportApi.md#preview_import) | **POST** /api/import/preview | Preview import data
[**set_etherscan_key**](ImportApi.md#set_etherscan_key) | **POST** /api/import/set-etherscan-key | Store or replace the workspace&#39;s Etherscan API key
[**update_import_table**](ImportApi.md#update_import_table) | **POST** /api/import/update-table | Update import mapping table


# **cancel_import**
> CancelImport200Response cancel_import(cancel_import_request)

Cancel import

Cancels an import by deleting temporary import records

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.cancel_import200_response import CancelImport200Response
from orbuculum_client.models.cancel_import_request import CancelImportRequest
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
    api_instance = orbuculum_client.ImportApi(api_client)
    cancel_import_request = orbuculum_client.CancelImportRequest() # CancelImportRequest | 

    try:
        # Cancel import
        api_response = api_instance.cancel_import(cancel_import_request)
        print("The response of ImportApi->cancel_import:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ImportApi->cancel_import: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cancel_import_request** | [**CancelImportRequest**](CancelImportRequest.md)|  | 

### Return type

[**CancelImport200Response**](CancelImport200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Import cancelled successfully |  -  |
**400** | Bad request - missing required parameters |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_import**
> ImportCreateResponse create_import(create_import_request, x_orbuculum_change_set=x_orbuculum_change_set)

Execute import

Creates transactions from previewed import data. Requires import_key from the preview step.

A staged row with a source id is never refused as a possible duplicate: it is written, and `data.rows_with_possible_duplicates` lists every written row that matches existing transactions you can view that carry no external key of their own or through a linked row (the other leg, the parent of a commission), hold the same money account (type 2 or 5) on the same side with an equal amount on that side (compared at the precision of the account's currency), and are dated within 1 day (UTC; an expected payment counts too). The other side's account and amount are not compared. Rows of the same import are not matched. Each item names the staged row, the new transaction and its matches, the nearest day first, then the lowest id. The field is absent when no written row matches; `allow_duplicate` does not affect it.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.create_import_request import CreateImportRequest
from orbuculum_client.models.import_create_response import ImportCreateResponse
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
    api_instance = orbuculum_client.ImportApi(api_client)
    create_import_request = orbuculum_client.CreateImportRequest() # CreateImportRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Execute import
        api_response = api_instance.create_import(create_import_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of ImportApi->create_import:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ImportApi->create_import: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_import_request** | [**CreateImportRequest**](CreateImportRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**ImportCreateResponse**](ImportCreateResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Import executed successfully. inserted_count 0 with empty skipped_rows: every statement row is already in the book, and the statement&#39;s closing balance is asserted by a note (its rows&#39; balance, or the preview&#39;s closing_balance / closing_balance_at sent with assert_closing_balance: true), written now or already holding that balance on the account at that moment; or the preview&#39;s typed balance is only compared (data.closing_balance_comparison). |  -  |
**400** | Bad request - missing required parameters, or nothing to post and no closing balance to assert or compare (No transactions to import), including a repeat with assert_closing_balance: true when no earlier create of this import compared a typed balance; a typed balance an earlier create compared is asserted, not refused, whether or not that create posted rows, or data with a row id that is not a positive integer, a row that is not an object, or a column outside the accepted seven (the error names the key) |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_etherscan_key**
> EtherscanKeyStatusResponse delete_etherscan_key(delete_etherscan_key_request)

Delete the workspace's stored Etherscan API key

Removes the stored Etherscan API key. With no key stored it answers 200 as well. Requires the "Workspace settings management" permission.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.delete_etherscan_key_request import DeleteEtherscanKeyRequest
from orbuculum_client.models.etherscan_key_status_response import EtherscanKeyStatusResponse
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
    api_instance = orbuculum_client.ImportApi(api_client)
    delete_etherscan_key_request = orbuculum_client.DeleteEtherscanKeyRequest() # DeleteEtherscanKeyRequest | 

    try:
        # Delete the workspace's stored Etherscan API key
        api_response = api_instance.delete_etherscan_key(delete_etherscan_key_request)
        print("The response of ImportApi->delete_etherscan_key:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ImportApi->delete_etherscan_key: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_etherscan_key_request** | [**DeleteEtherscanKeyRequest**](DeleteEtherscanKeyRequest.md)|  | 

### Return type

[**EtherscanKeyStatusResponse**](EtherscanKeyStatusResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Whether a key is stored, and its last 4 characters |  -  |
**400** | workspace_id missing |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace, or the role lacks the Workspace settings management permission |  -  |
**404** | Workspace not found |  -  |
**405** | Method not allowed |  -  |
**500** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_etherscan_key_status**
> EtherscanKeyStatusResponse get_etherscan_key_status(workspace_id)

Whether the workspace has a stored Etherscan API key

Says whether an Etherscan API key is stored for the workspace and shows its last 4 characters; the key itself is never returned. Requires the "Workspace settings management" permission.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.etherscan_key_status_response import EtherscanKeyStatusResponse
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
    api_instance = orbuculum_client.ImportApi(api_client)
    workspace_id = 1 # int | Workspace ID

    try:
        # Whether the workspace has a stored Etherscan API key
        api_response = api_instance.get_etherscan_key_status(workspace_id)
        print("The response of ImportApi->get_etherscan_key_status:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ImportApi->get_etherscan_key_status: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 

### Return type

[**EtherscanKeyStatusResponse**](EtherscanKeyStatusResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Whether a key is stored, and its last 4 characters |  -  |
**400** | workspace_id missing |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace, or the role lacks the Workspace settings management permission |  -  |
**404** | Workspace not found |  -  |
**405** | Method not allowed |  -  |
**500** | Server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_import_form**
> GetImportForm200Response get_import_form(workspace_id, currency)

Get import form configuration

Returns list of available import sources for the given currency

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.get_import_form200_response import GetImportForm200Response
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
    api_instance = orbuculum_client.ImportApi(api_client)
    workspace_id = 1 # int | Workspace ID
    currency = 'USD' # str | Currency code (e.g. USD, USDC, TRX)

    try:
        # Get import form configuration
        api_response = api_instance.get_import_form(workspace_id, currency)
        print("The response of ImportApi->get_import_form:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ImportApi->get_import_form: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **currency** | **str**| Currency code (e.g. USD, USDC, TRX) | 

### Return type

[**GetImportForm200Response**](GetImportForm200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Import form configuration retrieved successfully |  -  |
**400** | Bad request - missing required parameters |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **preview_import**
> PreviewImport200Response preview_import(workspace_id, account_id, import_type, csv_separator=csv_separator, timezone=timezone, with_already_imported=with_already_imported, check_duplicated=check_duplicated, import_file=import_file, mapping=mapping, closing_balance=closing_balance, closing_balance_at=closing_balance_at)

Preview import data

File sources (import_type csv or excel) send the file as import_file in multipart/form-data; API sources (tronscan, etherscan) send JSON. Parses data and returns import_key, stats, and source_type.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.preview_import200_response import PreviewImport200Response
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
    api_instance = orbuculum_client.ImportApi(api_client)
    workspace_id = 56 # int | Workspace ID
    account_id = 56 # int | Target account ID
    import_type = 'import_type_example' # str | Import source: csv or excel, with the file in import_file; csv also requires csv_separator. tronscan and etherscan take no file (see the application/json body).
    csv_separator = 'csv_separator_example' # str | CSV delimiter: coma = comma (,), semicolon = semicolon (;). Required when import_type=csv: missing or any other value returns 400. Ignored for other import types. (optional)
    timezone = 'timezone_example' # str | User timezone (optional)
    with_already_imported = True # bool | Ignored since 0.213.0: every row is staged; rows already imported carry is_imported=true and match_level=key. (optional)
    check_duplicated = True # bool | Match rows to the book at levels exact, fuzzy (date window) and group, and return the reverse list. Then a near step leaves unselected (is_deleted true) every row still selected that nearly matches a posting — same side, date up to 3 days, amount up to two units of the account currency's last decimal — and names that posting in possible_duplicate_of; one posting serves at most one row, and exact and fuzzy results are never changed. (optional)
    import_file = None # bytearray | File to import (CSV, XLSX) (optional)
    mapping = 'mapping_example' # str | Optional, csv/excel only. JSON object. Field keys (when, counterparty, project, comment, counterparty amount, amount, deposits, withdrawals, balance) name a column header; the header row is the first row holding every mapped header, and rows above it are skipped. when is required, and either amount (signed: negative = withdrawal) or both deposits and withdrawals. Option keys: date_format (dd/mm/yyyy, dd.mm.yyyy or dd-mm-yyyy: dates read day-first only) and decimal_separator (. or ,: the other one is the thousands separator). Example: {\\\"when\\\":\\\"Date\\\",\\\"amount\\\":\\\"Amount\\\"}. Absent: the fixed 7-column template. (optional)
    closing_balance = 'closing_balance_example' # str | Optional statement closing balance; send with closing_balance_at. (optional)
    closing_balance_at = 'closing_balance_at_example' # str | Optional time of the closing balance, Y-m-d H:i:s or Y-m-d, in the request timezone; a date-only value means the end of that day in the request timezone, but never later than the moment of the preview. (optional)

    try:
        # Preview import data
        api_response = api_instance.preview_import(workspace_id, account_id, import_type, csv_separator=csv_separator, timezone=timezone, with_already_imported=with_already_imported, check_duplicated=check_duplicated, import_file=import_file, mapping=mapping, closing_balance=closing_balance, closing_balance_at=closing_balance_at)
        print("The response of ImportApi->preview_import:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ImportApi->preview_import: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **account_id** | **int**| Target account ID | 
 **import_type** | **str**| Import source: csv or excel, with the file in import_file; csv also requires csv_separator. tronscan and etherscan take no file (see the application/json body). | 
 **csv_separator** | **str**| CSV delimiter: coma &#x3D; comma (,), semicolon &#x3D; semicolon (;). Required when import_type&#x3D;csv: missing or any other value returns 400. Ignored for other import types. | [optional] 
 **timezone** | **str**| User timezone | [optional] 
 **with_already_imported** | **bool**| Ignored since 0.213.0: every row is staged; rows already imported carry is_imported&#x3D;true and match_level&#x3D;key. | [optional] 
 **check_duplicated** | **bool**| Match rows to the book at levels exact, fuzzy (date window) and group, and return the reverse list. Then a near step leaves unselected (is_deleted true) every row still selected that nearly matches a posting — same side, date up to 3 days, amount up to two units of the account currency&#39;s last decimal — and names that posting in possible_duplicate_of; one posting serves at most one row, and exact and fuzzy results are never changed. | [optional] 
 **import_file** | **bytearray**| File to import (CSV, XLSX) | [optional] 
 **mapping** | **str**| Optional, csv/excel only. JSON object. Field keys (when, counterparty, project, comment, counterparty amount, amount, deposits, withdrawals, balance) name a column header; the header row is the first row holding every mapped header, and rows above it are skipped. when is required, and either amount (signed: negative &#x3D; withdrawal) or both deposits and withdrawals. Option keys: date_format (dd/mm/yyyy, dd.mm.yyyy or dd-mm-yyyy: dates read day-first only) and decimal_separator (. or ,: the other one is the thousands separator). Example: {\\\&quot;when\\\&quot;:\\\&quot;Date\\\&quot;,\\\&quot;amount\\\&quot;:\\\&quot;Amount\\\&quot;}. Absent: the fixed 7-column template. | [optional] 
 **closing_balance** | **str**| Optional statement closing balance; send with closing_balance_at. | [optional] 
 **closing_balance_at** | **str**| Optional time of the closing balance, Y-m-d H:i:s or Y-m-d, in the request timezone; a date-only value means the end of that day in the request timezone, but never later than the moment of the preview. | [optional] 

### Return type

[**PreviewImport200Response**](PreviewImport200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: multipart/form-data, application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Import preview completed successfully |  -  |
**400** | Bad request - missing required parameters, invalid import source, csv_separator missing or not one of coma, semicolon for import_type&#x3D;csv, an invalid mapping (csv/excel), or closing_balance / closing_balance_at sent alone or malformed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **set_etherscan_key**
> EtherscanKeyStatusResponse set_etherscan_key(set_etherscan_key_request)

Store or replace the workspace's Etherscan API key

Stores the workspace's Etherscan API key, replacing an earlier one. /api/import/preview uses it for import_type=etherscan when the request carries no api_key. The key is stored encrypted and is never returned in full: a read shows only its last 4 characters. Send it from the user's own client rather than typing it into a conversation with an agent. Requires the "Workspace settings management" permission.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.etherscan_key_status_response import EtherscanKeyStatusResponse
from orbuculum_client.models.set_etherscan_key_request import SetEtherscanKeyRequest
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
    api_instance = orbuculum_client.ImportApi(api_client)
    set_etherscan_key_request = orbuculum_client.SetEtherscanKeyRequest() # SetEtherscanKeyRequest | 

    try:
        # Store or replace the workspace's Etherscan API key
        api_response = api_instance.set_etherscan_key(set_etherscan_key_request)
        print("The response of ImportApi->set_etherscan_key:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ImportApi->set_etherscan_key: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **set_etherscan_key_request** | [**SetEtherscanKeyRequest**](SetEtherscanKeyRequest.md)|  | 

### Return type

[**EtherscanKeyStatusResponse**](EtherscanKeyStatusResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Whether a key is stored, and its last 4 characters |  -  |
**400** | workspace_id missing, or malformed JSON |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace, or the role lacks the Workspace settings management permission |  -  |
**404** | Workspace not found |  -  |
**405** | Method not allowed |  -  |
**422** | Validation failed: api_key missing, empty or not a string; the stored key stays as it was |  -  |
**500** | Server error, or the server has no importSecretEncryptionKey configured; nothing is stored |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_import_table**
> UpdateImportTable200Response update_import_table(update_import_table_request)

Update import mapping table

Updates tmp import transactions and returns chunk data as JSON array

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.update_import_table200_response import UpdateImportTable200Response
from orbuculum_client.models.update_import_table_request import UpdateImportTableRequest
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
    api_instance = orbuculum_client.ImportApi(api_client)
    update_import_table_request = orbuculum_client.UpdateImportTableRequest() # UpdateImportTableRequest | 

    try:
        # Update import mapping table
        api_response = api_instance.update_import_table(update_import_table_request)
        print("The response of ImportApi->update_import_table:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ImportApi->update_import_table: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_import_table_request** | [**UpdateImportTableRequest**](UpdateImportTableRequest.md)|  | 

### Return type

[**UpdateImportTable200Response**](UpdateImportTable200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Import table updated successfully |  -  |
**400** | Bad request - missing required parameters, or data with a row id that is not a positive integer, a row that is not an object, or a column outside the accepted seven (the error names the key) |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

