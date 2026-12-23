# orbuculum_client.OpenQuestionApi

All URIs are relative to *https://orbuculum.app*

Method | HTTP request | Description
------------- | ------------- | -------------
[**close_open_question**](OpenQuestionApi.md#close_open_question) | **POST** /api/open-question/close | Close an open question with a note
[**create_open_question**](OpenQuestionApi.md#create_open_question) | **POST** /api/open-question/create | Create an open question
[**list_open_questions**](OpenQuestionApi.md#list_open_questions) | **GET** /api/open-question/list | List open questions


# **close_open_question**
> CloseOpenQuestion200Response close_open_question(close_open_question_request, x_orbuculum_change_set=x_orbuculum_change_set)

Close an open question with a note

Sets the question to `closed` with the note. For each linked transaction, needs_review is cleared when no other open question links it and the mark was not set by hand; closing never sets the mark. Needs edit permission on every linked transaction; otherwise the question stays open. With X-Orbuculum-Change-Set every mark this request clears is recorded in that change set, and undoing the set returns each mark to its value before the set; the question stays closed, because it is not recorded in a change set. In a proposed set nothing is stored and the question stays open. Without the header the cleared marks are recorded in another change set, and an undo of a set that wrote one of these transactions is then refused with 409.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.close_open_question200_response import CloseOpenQuestion200Response
from orbuculum_client.models.close_open_question_request import CloseOpenQuestionRequest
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
    api_instance = orbuculum_client.OpenQuestionApi(api_client)
    close_open_question_request = orbuculum_client.CloseOpenQuestionRequest() # CloseOpenQuestionRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Close an open question with a note
        api_response = api_instance.close_open_question(close_open_question_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of OpenQuestionApi->close_open_question:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OpenQuestionApi->close_open_question: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **close_open_question_request** | [**CloseOpenQuestionRequest**](CloseOpenQuestionRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**CloseOpenQuestion200Response**](CloseOpenQuestion200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | The closed question |  -  |
**400** | Malformed JSON; id not a positive integer; note missing, not a string or blank; X-Orbuculum-Change-Set not a positive integer |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace, or no permission to edit a linked transaction; the question stays open |  -  |
**404** | Question or the change set named in X-Orbuculum-Change-Set not found; the question stays open |  -  |
**405** | Method not allowed |  -  |
**409** | Question is already closed, or the change set named in X-Orbuculum-Change-Set does not accept writes or is not open; the question stays as it is |  -  |
**422** | Rejected by the ledger verifier: the request wrote into the open change set named in X-Orbuculum-Change-Set and an invariant failed over the transactions it unmarked (I7: a set opened outside the web interface may not change a transaction last written in it); the question stays open. The body carries verification, as X-Orbuculum-Change-Set describes |  -  |
**500** | Internal server error; the question stays open |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **create_open_question**
> CreateOpenQuestion201Response create_open_question(create_open_question_request, x_orbuculum_change_set=x_orbuculum_change_set)

Create an open question

Creates a question with status `open`, optionally linked to transactions. Every linked transaction gets needs_review = true; a transaction already marked by hand keeps that. Linking needs edit permission on every linked transaction; otherwise nothing is written. With X-Orbuculum-Change-Set every mark this request sets is recorded in that change set, and undoing the set returns each mark to its value before the set. The question itself is not recorded in a change set: an undo leaves it as it is, open or closed, so an open question may then link a transaction whose mark is cleared, and a link to a transaction the undo removes drops out of transaction_ids; GET /api/open-question/list keeps answering. In a proposed set nothing is stored, the question included. Without the header the marks are recorded in another change set, and an undo of a set that wrote one of these transactions is then refused with 409.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.create_open_question201_response import CreateOpenQuestion201Response
from orbuculum_client.models.create_open_question_request import CreateOpenQuestionRequest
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
    api_instance = orbuculum_client.OpenQuestionApi(api_client)
    create_open_question_request = orbuculum_client.CreateOpenQuestionRequest() # CreateOpenQuestionRequest | 
    x_orbuculum_change_set = 56 # int | Id of an explicit change set opened with POST /api/change-set/open. The request's writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode=propose, every write of the request is rolled back and the response is 200 with data = the ChangeSet (items with before/after) instead of the endpoint's usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with `verification` (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as `data.verification`. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit's verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). (optional)

    try:
        # Create an open question
        api_response = api_instance.create_open_question(create_open_question_request, x_orbuculum_change_set=x_orbuculum_change_set)
        print("The response of OpenQuestionApi->create_open_question:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OpenQuestionApi->create_open_question: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **create_open_question_request** | [**CreateOpenQuestionRequest**](CreateOpenQuestionRequest.md)|  | 
 **x_orbuculum_change_set** | **int**| Id of an explicit change set opened with POST /api/change-set/open. The request&#39;s writes of transactions, accounts, counterparties and labels are recorded into that set. If the set was opened with mode&#x3D;propose, every write of the request is rolled back and the response is 200 with data &#x3D; the ChangeSet (items with before/after) instead of the endpoint&#39;s usual body; requests to a proposed set are each evaluated against the committed book, so send dependent operations in one request (e.g. one /api/transaction/mutate call). Without this header the server records the writes into an implicit set. A write into an open set is checked by the ledger verifier (the rules of GET /api/transaction/verify, default tolerances, no scope) over the transactions it wrote, before anything is saved; if an invariant fails, nothing of the request is saved and the answer is 422 with &#x60;verification&#x60; (verdict and invariants with their offenders). The 200 answer of a write into a proposed set, of a commit the verifier judged and of an undo carries the verdict as &#x60;data.verification&#x60;. I6 (an active human rule in scope of a posting is executed, or the set declares an open question at open) and I7 (an agent set does not change a row a human last wrote); GET /api/change-set/verify returns the commit&#39;s verdict without committing. I3 (in a reconciliation set, one that contains or references an assertion note or an import session, an income or expense posting not sourced by an import is refused). | [optional] 

### Return type

[**CreateOpenQuestion201Response**](CreateOpenQuestion201Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | The created question |  -  |
**400** | Malformed JSON; text missing, not a string or blank; transaction_ids not a list of positive integers; X-Orbuculum-Change-Set not a positive integer |  -  |
**401** | Unauthorized |  -  |
**403** | No access to this workspace, or no permission to edit a linked transaction; nothing is written |  -  |
**404** | A linked transaction or the change set named in X-Orbuculum-Change-Set was not found; nothing is written |  -  |
**405** | Method not allowed |  -  |
**409** | The change set named in X-Orbuculum-Change-Set does not accept writes or is not open; nothing is written |  -  |
**422** | Rejected by the ledger verifier: the request wrote into the open change set named in X-Orbuculum-Change-Set and an invariant failed over the transactions it marked (I7: a set opened outside the web interface may not change a transaction last written in it); nothing is written. The body carries verification, as X-Orbuculum-Change-Set describes |  -  |
**500** | Internal server error; nothing is written |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **list_open_questions**
> ListOpenQuestions200Response list_open_questions(workspace_id, status=status, transaction_id=transaction_id, page=page, per_page=per_page)

List open questions

Questions of the workspace, newest first (created_at, then id, descending), paginated. A question linked to a transaction the caller's role cannot view is not listed; unlinked questions are listed to every workspace member. A transaction_id that matches no transaction, or one the role cannot view, gives an empty list.

### Example

* Bearer (JWT) Authentication (bearerAuth):

```python
import orbuculum_client
from orbuculum_client.models.list_open_questions200_response import ListOpenQuestions200Response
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
    api_instance = orbuculum_client.OpenQuestionApi(api_client)
    workspace_id = 7 # int | Workspace ID
    status = 'open' # str | Only questions with this status; omit or empty for all (optional)
    transaction_id = 101 # int | Only questions linked to this transaction (optional)
    page = 1 # int | Page number, from 1; a smaller value is read as 1 (optional) (default to 1)
    per_page = 20 # int | Items per page; clamped to 1..100 (optional) (default to 20)

    try:
        # List open questions
        api_response = api_instance.list_open_questions(workspace_id, status=status, transaction_id=transaction_id, page=page, per_page=per_page)
        print("The response of OpenQuestionApi->list_open_questions:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling OpenQuestionApi->list_open_questions: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **workspace_id** | **int**| Workspace ID | 
 **status** | **str**| Only questions with this status; omit or empty for all | [optional] 
 **transaction_id** | **int**| Only questions linked to this transaction | [optional] 
 **page** | **int**| Page number, from 1; a smaller value is read as 1 | [optional] [default to 1]
 **per_page** | **int**| Items per page; clamped to 1..100 | [optional] [default to 20]

### Return type

[**ListOpenQuestions200Response**](ListOpenQuestions200Response.md)

### Authorization

[bearerAuth](../README.md#bearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | One page of questions |  -  |
**400** | workspace_id missing, status not open/closed, or transaction_id not a positive integer |  -  |
**401** | Unauthorized |  -  |
**403** | Forbidden - no access to this workspace |  -  |
**405** | Method not allowed |  -  |
**500** | Internal server error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

