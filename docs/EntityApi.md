# orbuculum_client.EntityApi

All URIs are relative to *https://orbuculum.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**activate_entity**](EntityApi.md#activate_entity) | **POST** /api/entity/activate | Activate entity
[**create_entity**](EntityApi.md#create_entity) | **POST** /api/entity/create | Create entity
[**delete_entity**](EntityApi.md#delete_entity) | **POST** /api/entity/delete | Delete entity
[**get_entities**](EntityApi.md#get_entities) | **GET** /api/entity/get | Get entities
[**get_entity_type_icons**](EntityApi.md#get_entity_type_icons) | **GET** /api/entity/type-icons | Get entity type icons
[**get_entity_types**](EntityApi.md#get_entity_types) | **GET** /api/entity/types | Get entity types catalog
[**update_entity**](EntityApi.md#update_entity) | **POST** /api/entity/update | Update entity


# **activate_entity**
> ActivateEntity200Response activate_entity(activate_entity_request, x_orbuculum_change_set=x_orbuculum_change_set)

Activate entity

Activates an archived entity. All accounts within this entity will also be activated.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.activate_entity200_response import ActivateEntity200Response
from orbuculum_client.models.activate_entity_request import ActivateEntityRequest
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
    api_instance = orbuculum_client.EntityApi(api_client)
    activate_entity_request = orbuculum_client.ActivateEntityRequest() # ActivateEntityRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. BE-341: a write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. BE-454: I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. BE-455: I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Activate entity
        api_response = api_instance.activate_entity(activate_entity_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of EntityApi->activate_entity:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntityApi->activate_entity: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **activate_entity_request** | [**ActivateEntityRequest**](ActivateEntityRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. BE-341: a write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. BE-454: I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. BE-455: I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**ActivateEntity200Response**](ActivateEntity200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Entity activated successfully |  -  |
**401** | Unauthorized - invalid or expired token |  -  |
**403** | Forbidden - no manage permission for this entity |  -  |
**404** | Entity not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_entity**
> CreateEntity201Response create_entity(create_entity_request, x_orbuculum_change_set=x_orbuculum_change_set)

Create entity

Creates a new entity with automatic permission setup. The creator and all users with full access will automatically get read, manage, and account creation permissions for this entity.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.create_entity201_response import CreateEntity201Response
from orbuculum_client.models.create_entity_request import CreateEntityRequest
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
    api_instance = orbuculum_client.EntityApi(api_client)
    create_entity_request = orbuculum_client.CreateEntityRequest() # CreateEntityRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. BE-341: a write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. BE-454: I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. BE-455: I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Create entity
        api_response = api_instance.create_entity(create_entity_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of EntityApi->create_entity:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntityApi->create_entity: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_entity_request** | [**CreateEntityRequest**](CreateEntityRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. BE-341: a write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. BE-454: I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. BE-455: I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**CreateEntity201Response**](CreateEntity201Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Entity created successfully |  -  |
**400** | Bad request - validation failed |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - no permission to create entities |  -  |
**409** | Conflict - entity name already exists |  -  |
**422** | Validation failed - invalid type (must be one of: null, 1, 2, 3, 5, 8, 9, 10) |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **delete_entity**
> DeleteEntity200Response delete_entity(delete_entity_request, x_orbuculum_change_set=x_orbuculum_change_set)

Delete entity

Deletes or archives an entity. If entity has dependent data (accounts, transactions), it will be archived instead of permanently deleted. All accounts in archived entity will also be archived.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.delete_entity200_response import DeleteEntity200Response
from orbuculum_client.models.delete_entity_request import DeleteEntityRequest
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
    api_instance = orbuculum_client.EntityApi(api_client)
    delete_entity_request = orbuculum_client.DeleteEntityRequest() # DeleteEntityRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. BE-341: a write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. BE-454: I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. BE-455: I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Delete entity
        api_response = api_instance.delete_entity(delete_entity_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of EntityApi->delete_entity:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntityApi->delete_entity: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **delete_entity_request** | [**DeleteEntityRequest**](DeleteEntityRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. BE-341: a write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. BE-454: I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. BE-455: I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**DeleteEntity200Response**](DeleteEntity200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Entity deleted or archived successfully |  -  |
**401** | Unauthorized - invalid or expired token |  -  |
**403** | Forbidden - no manage permission for this entity |  -  |
**404** | Entity not found |  -  |
**422** | System-row constraint: cannot delete a system entity (OMM-1939) |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_entities**
> GetEntities200Response get_entities(workspace_id, id=id)

Get entities

Retrieve list of all entities or specific entity by ID. Returns only entities the user has permission to access.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.get_entities200_response import GetEntities200Response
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
    api_instance = orbuculum_client.EntityApi(api_client)
    workspace_id = 1 # int | Workspace ID
    id = 1 # int | Entity ID (optional, returns all if not specified) (optional)

    try:
        # Get entities
        api_response = api_instance.get_entities(workspace_id, id=id)
        print("The response of EntityApi->get_entities:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntityApi->get_entities: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **id** | **int**| Entity ID (optional, returns all if not specified) | [optional] 

### Return type

[**GetEntities200Response**](GetEntities200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Entities retrieved successfully (array of entities or single entity object) |  -  |
**401** | Unauthorized - invalid or expired token |  -  |
**403** | Forbidden - insufficient permissions |  -  |
**404** | Entity not found or workspace not found |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_entity_type_icons**
> EntityTypeIconsResponse get_entity_type_icons(workspace_id, pdf=pdf)

Get entity type icons

Returns a mapping of entity type ID to SVG HTML icon. Used by frontend SPA to cache icons on init. Keys are integer type IDs as strings, values are SVG HTML.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.entity_type_icons_response import EntityTypeIconsResponse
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
    api_instance = orbuculum_client.EntityApi(api_client)
    workspace_id = 1 # int | Workspace ID (required for auth, not used in business logic)
    pdf = false # bool | If true, returns smaller PDF-optimized icons (width=8). Defaults to false (regular icons, width=21). (optional)

    try:
        # Get entity type icons
        api_response = api_instance.get_entity_type_icons(workspace_id, pdf=pdf)
        print("The response of EntityApi->get_entity_type_icons:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntityApi->get_entity_type_icons: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID (required for auth, not used in business logic) | 
 **pdf** | **bool**| If true, returns smaller PDF-optimized icons (width&#x3D;8). Defaults to false (regular icons, width&#x3D;21). | [optional] 

### Return type

[**EntityTypeIconsResponse**](EntityTypeIconsResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Entity type icons retrieved successfully |  -  |
**401** | Unauthorized - invalid or expired token |  -  |
**403** | No access to this workspace: not a member, or a client connection token whose scope excludes it (BE-405) |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_entity_types**
> EntityTypesResponse get_entity_types(workspace_id)

Get entity types catalog

Returns the catalog of entity types (id + localized name) as an array of objects in definition order. Includes TYPE_PoL with id=null. Static data — no DB access. Used by frontend SPA to populate type selectors.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.entity_types_response import EntityTypesResponse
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
    api_instance = orbuculum_client.EntityApi(api_client)
    workspace_id = 1 # int | Workspace ID (required for auth, not used in business logic — types are global constants)

    try:
        # Get entity types catalog
        api_response = api_instance.get_entity_types(workspace_id)
        print("The response of EntityApi->get_entity_types:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntityApi->get_entity_types: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID (required for auth, not used in business logic — types are global constants) | 

### Return type

[**EntityTypesResponse**](EntityTypesResponse.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Entity types retrieved successfully |  -  |
**401** | Unauthorized - invalid or expired token |  -  |
**403** | Forbidden - user does not have access to workspace |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **update_entity**
> UpdateEntity200Response update_entity(update_entity_request, x_orbuculum_change_set=x_orbuculum_change_set)

Update entity

Updates an existing entity. Requires manage permission. If entity type is changed, all accounts within this entity will also have their type updated.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.update_entity200_response import UpdateEntity200Response
from orbuculum_client.models.update_entity_request import UpdateEntityRequest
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
    api_instance = orbuculum_client.EntityApi(api_client)
    update_entity_request = orbuculum_client.UpdateEntityRequest() # UpdateEntityRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. BE-341: a write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. BE-454: I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. BE-455: I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Update entity
        api_response = api_instance.update_entity(update_entity_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of EntityApi->update_entity:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling EntityApi->update_entity: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **update_entity_request** | [**UpdateEntityRequest**](UpdateEntityRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. BE-341: a write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. BE-454: I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. BE-455: I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**UpdateEntity200Response**](UpdateEntity200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Entity updated successfully |  -  |
**401** | Unauthorized - invalid or expired token |  -  |
**403** | Forbidden - no manage permission for this entity |  -  |
**404** | Entity not found |  -  |
**422** | Validation failed - invalid type (must be one of: null, 1, 2, 3, 5, 8, 9, 10), or the target type accepts only the basic currency while some account of the entity is in another currency (details[0].field &#x3D; type; the message names those accounts) |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

